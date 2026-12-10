# AInfer-PD — 通信安全的原位 Prefill–Decode 复用

**AInfer-PD: Communication-Safe In-Place Prefill–Decode Multiplexing for Distributed MoE Rollouts**（Guowei Wang、Chaokun Yang、Zhenxuan Pan 等 · Ant Group · arXiv:2609.00993v3）

> 面向 agentic RL rollout 的分布式 MoE 引擎：多轮依赖轨迹会不断把 continuation prefill 混入正在进行的 decode。AInfer-PD 在不分离模型实例、权重和 KV 状态的前提下，用 **rank 对齐的 segment turnstile** 消除 P/D 交叉集合通信环，再以**相位私有的 DeepEP 协议/传输状态**让 normal-P 与 low-latency-D 两条路径并发。单节点固定 workload 完成时间较同引擎降 **7.1–22.5%**、较 SGLang 降 **24.8–32.9%**；两节点为 **18.0–35.3% / 18.3–31.8%**。
>
> AInfer-PD targets distributed MoE rollout engines for agentic RL, where dependent multi-turn trajectories repeatedly inject continuation prefills alongside active decode. Without separating model instances, weights, or KV state, it removes the crossed P/D collective-order cycle with a **rank-aligned segment turnstile** and lets DeepEP's normal-P and low-latency-D paths coexist through **phase-owned mutable communication state**. Fixed-workload completion falls **7.1–22.5%** versus the same engine and **24.8–32.9%** versus SGLang on one node; two-node reductions are **18.0–35.3% / 18.3–31.8%**.

- **中文精读**：[index.html](index.html) · [在线](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/ainfer-pd/)
- **English quick-read**：[en.html](en.html) · [online](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/ainfer-pd/en.html)
- **分类**：高效推理与部署 · 系统栈 · **分布式 MoE 通信与原位 P/D 调度**
- **标签**：Agentic RL · Distributed MoE · In-place P/D · Collective Ordering · DeepEP · NCCL · CUDA Graph
- **图表**：`figs/` 共 **16 张 PNG** = 论文 **10 图 + 6 表**（正文 8 图 4 表 + 附录 S1/S2 共 2 图 2 表）全部，300 DPI 从原文提取，中英页共用
- **原文**：[arXiv:2609.00993v3](https://arxiv.org/abs/2609.00993)
- **版本**：v3 2026-11-17；技术报告，13 页

## 论文速览

agentic RL 的 rollout 不是单轮请求：模型解码动作、等待工具/环境、追加观测、再 prefill 更长的上下文。不同轨迹的工具时延与输出长度不同，因此 continuation prefill 会在其他轨迹仍在 decode 时反复出现。实例级 P/D 分离要复制权重并迁移 KV；原位复用共享 GPU、权重与 KV，却会遇到论文识别出的两个分布式约束：

1. **跨 rank 集合通信顺序**。P 常走模型级 TP AllReduce，D 常走 DP-attention ReduceScatter/AllGather；两个通信组相交。不同 rank 以相反顺序 enqueue 时，每个集合都等待被另一相位占住的 rank，形成全局进度环。单独建立 P/D communicator 不能消除这个环。
2. **可变通信状态的所有权**。DeepEP 的 normal path 面向大 P batch，low-latency path 面向小 D batch，但二者共享 buffer、counter、workspace、stream、event 等可变状态，原本是二选一模式。并发使用必须明确每个相位独占哪些状态。

AInfer-PD 的回答是两件机制：**rank-aligned segment turnstile** 在 backend 暴露的安全边界处统一所有 rank 的 D/P enqueue 顺序，并把冲突 P collective 放到 D graph-launch stream 上实现一致的设备顺序；**phase-owned DeepEP state** 保留一个进程级 runtime，但让 P/D 各占自己的协议对象与 QP 区间。normal dispatch 在 notification 与 data movement 之间被拆开，P 的数据提交同时等待 receive count 与 turnstile permit。

## 关键结论与数字

- **RQ1 trace 形状**：1,265 个请求来自 128 个会话，最多 10 个因果依赖 turn；1,137 个 continuation 在上一轮生成后释放。prompt increment p50/p90/p99 = 292/2,008/3,062 token；decode 输出 88/391/1,057；context 4,716/8,828/12,507；client wait 中位 3.10 s、p99 15.30 s。
- **RQ2 单节点端到端**：H1–H4 相对 AInfer 降 7.1/8.7/21.5/22.5%，相对 SGLang 降 24.8–32.9%；p99 请求完成降 21.3–37.9% 和 39.3–44.0%；p99 TTFT 在 −6.3% 到 +1.2% 内。
- **RQ3 协调消融**：trace-wait 下 Global-Enqueue 的 mean D wait 127.3 ms、makespan 181.39 s；Fine-grained 17.5 ms、165.83 s（**−8.6%**）。no-wait 下 114.1 → 18.0 ms、168.88 → 135.49 s（**−19.8%**）；p99 TTFT 6.88 → 7.34 s，体现 trade-off。
- **RQ4 DeepEP 共存**：DeepEP+FP8 的 EP8/ADP8 达 9.18–14.74 req/s，高于 AInfer 26.6–50.4%、高于 SGLang 36.0–62.8%；EP8/ADP2 交叉配置 9.47–15.74 req/s。资源 footprint 为每 rank 140.2 + 325.0 = 465.2 MiB，单/双相位相同。
- **RQ5 压力敏感性**：P1–P4 下 AInfer-PD 8.82–9.09 req/s，较 AInfer/SGLang 增 22.0–34.6% / 15.2–34.7%；p99 TTFT 至多 +4.9%/+5.9%。decode-only control 下启用 P/D 路径反而降 6.7%。
- **RQ6 两节点与 live RL**：16×H20-3E 上 E2E 降 18.0–35.3%（vs AInfer）和 18.3–31.8%（vs SGLang），但 p99 TTFT 升 13.2–37.9%。两次独立 live-RL 运行 steps 0–31 总时间 17.14 → 14.12 h（**17.6%**），论文明确标注为 operational 而非 paired evidence。

## 图表清单

`figs/` 内 16 张 PNG 对应论文全部 **10 Figure + 6 Table**，按讲解顺序内嵌，无单独图库章节。

- **问题与设计**：Figure 1（分离 / 原位 / AInfer-PD 三形态）、Figure 2（交叉 collective 顺序环与对齐修复）、Figure 3（执行与通信路径总览）、Figure 4（segment turnstile 协议）。
- **系统**：Table 1（DeepEP 共享 / P-owned / D-owned 状态所有权）、Table 2（H1–H4、Crossed、Two-node 评测 profile）。
- **实验**：Figure 5（trace CCDF）、Figure 6（H1–H4 端到端）、Table 3（Global-Complete / Global-Enqueue / Fine-grained 消融）、Figure 7（精度与 MTP 下的 backend 交互）、Figure 8（client-wait 敏感性）、Table 4（两节点 16×H20-3E）。
- **附录**：Table S2（交叉顺序 controls 与协议验证）、Figure S1（segment span 1–4 vs auto）、Table S1（P1–P4 / trace wait 分布）、Figure S2（live-RL 32 步墙钟时间）。

## 证据边界与复现注意

- 排序结果覆盖论文注册的 P full-TP AllReduce 与 D DP-attention collective 这一对冲突；扩展到新的 collective pair 需要重新识别参与者、安全边界、设备顺序边与 no-work 行为。
- 协议假设健康 rank/transport、matched participation 与公平 CUDA/NCCL 进度；controller 检测协议违规，不处理一般系统故障。
- 评测为 1–2 节点 H20-3E、BF16/FP8、两个 MoE backend、MTP on/off；RQ3 诊断用 H200，不计入性能结果。更大的规模与其他硬件仍开放。
- 冲突 collective 本身 overlap 为 0 ms；并发的是其他 P 计算（诊断窗口 6.3–6.5%）。主实验是匿名内部 trace 回放；live-RL 为两次独立运行，轨迹可能发散。
- 论文未披露 AInfer-PD/AInfer 代码仓库；DeepEP 仅作为上游 artifact 出现在参考文献中。

## 分类与相邻工作

本篇归入 **高效推理与部署**，排在 MiniMax-M4 之后。它与 Revisiting Pipeline Parallelism 同属通信/调度方向，但对象不同：PP Serving 优化跨 stage 的 pipeline bubble 与 microbatch 迁移；AInfer-PD 解决同一 worker 内 P/D 并发时分布式 MoE 通信的顺序与状态所有权。它与 STAR 也互补：STAR 预测剩余长度并在 decode 实例间迁移请求；AInfer-PD 不预测长度，而是让长 prefill 分段推进，为 decode 留出通信/调度通道。与 KITE/SST 的差别更根本：KITE 在扩容层分离 prefill/decode 成本，AInfer-PD 明确选择在同一模型/KV 副本内共存。

返回[分类目录](../README.md) · [总索引](../../README.md)
