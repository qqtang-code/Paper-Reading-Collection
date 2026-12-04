# MiniMax-M4 · 论文精读

**MiniMax-M4: Scaling Model Intelligence Under Compute Constraints**(MiniMax · 技术报告 · 78 页 · 2026-12)

> 2.74T 总参数、66B 激活、1M context 的原生多模态 MoE。MSA2 用 **128:1 shared-KV MQA** 让一次 KV 读取支撑更多矩阵计算，以 **16-token blocks** 同时实现细粒度检索与 **4 KiB SSD 页对齐**，再用两层 lookahead 提前产生真实块选择；MFlashKV 把完整历史放到 SSD、只在 Attention 前预取选中工作集，AFD 与 Fast MegaEngine 分别覆盖并发 decode 与小 batch 低延迟。FP8 decode kernel 相对 MSA 为 **8.00×**(不含 indexer/TopK);Ascend 950DT 报告 **1,589 tps/chip @ 100 tps/user**。
>
> A natively multimodal MoE with 2.74T total / 66B active parameters and a 1M-token context. MSA2 combines 128:1 shared-KV MQA, 16-token blocks and a two-layer lookahead so sparse selection becomes both reuse-heavy matrix compute and schedulable 4 KiB KV pages; MFlashKV keeps full history on SSD and prefetches only the selected working set, while AFD and Fast MegaEngine target concurrent throughput and small-batch latency respectively.

- **中文精读页**:`index.html`(31 图 + 3 表,全部 300 DPI 原文提取、按讲解顺序内嵌)
- **英文速读版**:[`en.html`](en.html) — 核心论证摘要 + 全部图表原图注 + 英文导读
- **图片**:`figs/` — 300 DPI 高清提取,中英文页共用;`crops.json` 记录每张图的页码与裁剪框,已通过 `verify_crops.py` 几何审计(34/34 PASS、0 warning)
- **分类**:高效推理与部署 · 机制 = **Attention 结构 × KV 布局 × 存储/调度协同**(决策者 = MSA2 indexer 的块级 TopK + 推理侧各 serving regime 的系统设计)
- **标签**:MSA2 · Shared-KV MQA · 16-token block-sparse attention · indexer lookahead · MFlashKV · Attention-FFN disaggregation · power-aware scheduling · Fast MegaEngine · DSpark
- [在线阅读(中文)](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/minimax-m4/) · [Read in English](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/minimax-m4/en.html)

## 论文速览

| 组件 | 配置 | 系统含义 |
|---|---|---|
| Backbone | 68 层,hidden size 7,168;前 4 层 dense FFN;所有 Attention 层均为 MSA2 | MoE:384 routed experts、top-4、+1 shared expert,FFN intermediate 5,120 |
| Main Branch | 128 Q heads : 1 KV head;key 256 维(64 维 RoPE),value 192 维(旋转自由) | 每 token/layer 共享 KV footprint 相对 MSA 降 4×;避免 BF16/FP8 下逆旋转舍入误差 |
| 稀疏集合 | block size 16,top-k 128 → 每 query 2,048 token | 1M context 下 65,536 个候选块,名义访问约 0.2%;16×256 B = 4 KiB 对齐 SSD 页 |
| Index Branch | 16 index heads,head dim 128;每 4 个 index keys 学习式压缩为 1 个 | indexer 计算与 key 缓存均降 4×;推理评分只用 matmul + max,无 exp |
| Lookahead | m=2,前两层不用 lookahead;用第 n−2 层 MoE 前的残差选第 n 层的块 | 给 indexer 计算、CP/EP 通信、SSD 预取和独立 indexer rank 一个可调度窗口 |
| 量化 | 1M mid-training 起 QAT;FP8 attention、FP4 indexer、routed experts FP4 | 训练 forward、RL rollout 与部署共享同一量化方案;backward 复现 forward 舍入 |

## 关键结论与数字

- **Attention 不等于只看 FLOPs**。报告在 §3.1 明确:选更少 token 不代表更快——KV reuse、MMA tile 利用率、mask/padding 开销与 SFU exp 比例才是实际瓶颈。MSA2 因此同时调 Q/KV head ratio(128:1)、head dim(256)、shared-KV 与 block size(16)四个旋钮。
- **kernel 效率(Figure 6,相对 MSA)**:BF16 forward **3.98×**、backward **1.54×**、FP8 prefill **4.48×**、FP8 decode **8.00×**;计时明确**只含 Attention kernel**,不含 indexer 与 TopK,也不是整层或整模型加速比。
- **训练侧同样重叠**:MagiSparse 让 index-K exchange 与 Main projection 并行、main-KV exchange 与 indexer 打分并行;KL backward prefetch 把 recompute+KL 移去与 MoE dispatch-backward 重叠(Figure 9/10)。
- **推理是四种 regime,不是一个引擎**:国产超节点上独立 indexer 设备约 −10% 延迟(<2% 吞吐代价)、TP GEMM 融合约 −8% 端到端延迟、speculative online softmax 让 kernel 约 +10%;MFlashKV 把完整历史交给 SSD 并只在 attention 前等待未完成的预取;AFD 用 EP16 固定 FFN 组宽度聚合多个 Attention rank 的 micro-batch;Fast MegaEngine 用 8-way TP + 136-kernel persistent chain + 专用 indexer rank 服务小 batch。
- **功耗墙是流水线状态而非单 kernel 属性**:高功耗 projection 会拖累后续 MSA2/MoE 的可用频率;用等时长低耗 placeholder 替代 projection 后,未改动的后继算子约快 10%,多层 prefill latency 降低近 6%——收益超过"直接删掉这个算子"本身。
- **能力评测的边界**:Table 2 用 Max effort、temperature 1.0/top-p 0.95,来源混合内部评测、第三方平台与官方榜单,harness 与重复次数不统一;Figure 28 显示 low→max 在 Code++/OSWorld/Frontier Finance 上分别 +18.3/+10.6/+7.4 分,对应约 1.5×/1.9×/5.7× 输出 token——**不是跨模型等 token、等延迟或等成本比较**。
- **RL 数字不等于线上 serving 数字**:Forge 报告的 P/D hot-switch rollout throughput +51%/+13%、EPLB decode +18%、staleness P90/P99 −37%/−68%,均针对**闭环、全局可控的 RL rollout**,不能直接当公开 API 的吞吐或延迟。

## 图表清单

`figs/` 共 34 张 PNG = 论文全部 **31 Figure + 3 Table**,按讲解顺序内嵌,无单独图库章节。重点图:

- **主线**:Figure 3(架构总览)、Figure 6(kernel TFLOP/s 对比)、Figure 9/10(MSA2 计算通信重叠)、Figure 11(MFlashKV 时间线)、Figure 12(AFD 解析成本模型,**非实测**)、Figure 13(persistent kernel chain)、Figure 27(DSpark EAL,**非端到端加速**)。
- **外围证据**:Figure 1(能力 + Ascend 950DT serving)、Figure 2/14–26(post-training 与 RL 系统)、Figure 4(视觉路径)、Figure 5/7/8(优化器与训练调度)、Figure 28(effort–token trade-off)、Table 2(30 项 benchmark)、Figure 29–31(真实任务案例)、Table 3(Newton–Schulz 系数)。

## 分类与相邻工作

放在**高效推理与部署**的"全栈协同"一档:和同分类的 DeepSeek-V4.1-Flash(架构+缓存+精度)最接近,但 M4 把注意力机制、KV 布局与存储调度当作**同一个设计问题**;和 CoWindow/DoSA/Prism 等注意力类工作相比,M4 的贡献不只在选择规则,还在让选择结果可被 SSD 与设备分工消化。未披露、值得补测的清单见精读页 §8.4。

## 在线阅读

- 中文精读:<https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/minimax-m4/>
- Read in English:<https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/minimax-m4/en.html>

返回[分类目录](../README.md) · [总索引](../../README.md)
