# STAR — 用剩余长度预测驱动 Decode 阶段重调度

**STAR: Decode-Phase Rescheduling for LLM Inference**（Zhibin Wang、Zetao Hong、Xue Li 等 · 南京大学 × 阿里巴巴 · HPDC 2026）

> 面向长输出推理的 PD 分离服务：复用目标 LLM 最后一层、最后 token 的隐状态，以 8.4M 参数 MLP 持续预测剩余生成长度；再把当前与未来 token 负载放进同一方差目标，在 decode 实例之间迁移请求。真实小集群中，预测版本把平均执行时间方差降至 **0.780 ms²**（Oracle 0.741），运行轨迹 OOM 从 vLLM 的 **199.2 s** 降至 **0 s**；论文报告最高 **2.63× goodput**、P99 TPOT 最多降低 **75.1%**。
>
> STAR targets long-output PD-disaggregated serving. An 8.4M-parameter MLP reads the target LLM's final-layer, last-token hidden state and continuously predicts remaining generation length. A future-aware scheduler then migrates requests across decode instances. Predictive STAR reaches **0.780 ms²** average execution-time variance (Oracle **0.741**) and eliminates OOM in the reported small-cluster trace, versus **199.2 s** for vLLM; headline results are up to **2.63× goodput** and **75.1% lower P99 TPOT**.

- **中文精读**：[index.html](index.html) · [在线](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/star/)
- **English quick-read**：[en.html](en.html) · [online](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/star/en.html)
- **分类**：高效推理与部署 · 系统栈 · **decode-to-decode 动态重调度**
- **标签**：LLM-native 长度预测 · PD 分离 · KV Cache 迁移 · NIXL · 负载均衡 · Goodput
- **图表**：`figs/` 共 **18 张 PNG** = 论文 **13 图 + 4 表 + 1 算法** 全部，300 DPI 从原文提取，中英页共用
- **原文**：[arXiv:2510.13668v2](https://arxiv.org/abs/2510.13668v2) · [DOI: 10.1145/3806645.3807813](https://doi.org/10.1145/3806645.3807813)
- **版本**：v1 2025-10-15；v2 2026-05-04；HPDC 2026，14 页

## 论文速览

PD 分离消除了 prefill 与 decode 的直接干扰，但常见系统在 prefill 后只做一次 decode 分配。ShareGPT 上 29.2% 请求少于 1K 输出 tokens，而 17.3% 超过 30K；短请求退出、长请求继续积累 KV Cache 后，round-robin 与当前负载均衡都会随时间漂移，造成 TPOT 尾延迟与 OOM。

STAR 的第一项贡献是 **LLM-native 连续预测**：不让辅助模型重读上下文，也不修改 prompt，而是把目标 LLM 最后一层、最后 token 的隐状态 \(h\) 输入四层 ReLU MLP，输出**剩余**长度。DeepSeek-R1-Distill-Qwen-7B 上 \(3584\to2048\to512\to64\to1\)，约 8.42M 参数；对最终生成 30–32K tokens 的请求，MAE 从 prompt-only 的 18,256 降至生成 8,000 tokens 后的 2,929。

第二项贡献是 **未来负载引导的 decode 重调度**：以 batched-token 数同时近似迭代时间与 KV 显存，最小化当前与各未来时刻的跨实例 token-load 方差。Algorithm 1 先分类 overloaded / underloaded 实例，再以「剩余工作能否摊销迁移成本」「目标端近期显存是否安全」过滤候选，最后执行方差下降最大的可行迁移。worker 预聚合把每轮复杂度从 \(O(n+|O||U|R_{\max}^2H)\) 降至 \(O(n+|O||U|R_{\max}H)\)。

## 关键结论与数字

- **预测对照**：LLM-native 为 8.4M 参数、约 1 小时训练、平均 MAE **3,873.2**；TetriInfer 为 125M、约 1 天、MAE 7,658.1。论文总结为 MAE **−49.42%**、参数 **−93.28%**、开销 **−96.26%**。
- **预测开销**：RTX 4090D 上 batch-10 预测 1.40 ms，50% KV 占用时 decode 迭代 18.23 ms；每步预测开销 7.68%，每 20 步一次降至 **0.38%**，报告误差低于 1%。
- **大集群 ShareGPT，0.20 req/s**：throughput 0.107 → 0.145 → **0.159 req/s**；goodput 0.102 → 0.142 → **0.157 req/s**；P99 TPOT 39.57 → 31.72 → **26.49 ms**。三段依次为 vLLM / 无预测重调度 / 有预测重调度。
- **小集群 ShareGPT，0.17 req/s**：P99 TPOT 96.3 → 28.3 → **24.3 ms**。
- **2,000 秒负载轨迹**：平均执行时间方差 vLLM **8.624**、无预测 **1.851**、有预测 **0.780**、Oracle **0.741 ms²**。
- **OOM 与迁移次数**：vLLM = 199.2 s / 0 次；无预测 = 8.9 s / 69 次；有预测 = **0 s / 65 次**；Oracle = **0 s / 51 次**。预测不是增加迁移，而是让迁移更早、更准。
- **预测粒度**：Full / 6-bin / 4-bin / 2-bin / No pred. 的 goodput 为 0.157 / 0.155 / 0.148 / 0.142 / 0.142；6-bin 保住大部分收益，2-bin 失去 goodput 增益。
- **预测间隔**：1 / 20 / 100 次迭代的 goodput 为 0.148 / **0.157** / 0.145；过频会增加计算与无效迁移，过疏会让决策过期。

## 图表清单

`figs/` 内 18 张 PNG 对应论文全部 **13 Figure + 4 Table + 1 Algorithm**，按讲解顺序内嵌，无单独图库章节。

- **问题与系统闭环**：Figure 1（121 vs 1,938 tokens 的输出差异）、Figure 2（ShareGPT 输出长尾分布）、Figure 3（round-robin / current-load 的 3 实例 TPOT 漂移）、Figure 4（prompt 与辅助模型预测）、Figure 5（STAR 系统总览）。
- **预测器**：Figure 6（最后层最后 token 隐状态 → MLP）、Figure 7（30–32K 输出请求在不同生成阶段的 MAE）、Table 1（参数量、训练时间、MAE 与预测延迟对照）。
- **重调度**：Figure 8（batched tokens 与执行时间 / KV 占用）、Figure 9（三阶段调度流程）、Algorithm 1（34 行 Decode Rescheduling 伪码）。
- **实验**：Table 2（ShareGPT / Alpaca 负载统计）、Figure 10（goodput / throughput / P99 TPOT 九面板）、Figure 11（2,000 秒执行时间方差）、Figure 12（KV 水位、OOM 时段与迁移事件）、Figure 13（8–256 总实例模拟）。
- **消融**：Table 3（Full / 6-bin / 4-bin / 2-bin 精度敏感性）、Table 4（1 / 20 / 100 次迭代的预测间隔权衡）。

## 证据边界与复现注意

- 真实系统为 **4×RTX 4090D（1P/3D）** 与 **8×H800（2P/6D）**；8–256 总实例为事件驱动模拟，且模拟器使用**真实剩余长度作为 Oracle 预测**，并未注入学习到的 MLP 误差。
- Algorithm 1 的 underloaded 判定确实使用当前负载与 \((1+\theta)\bar w\)，overloaded 使用加权未来负载；精读页保留原式并标出这一非对称复现疑点。
- 第 4.2 节最终首层宽度为 **2048**，第 4.4 节却称 hidden dimensions 搜索范围为 **256–1024**；全文未见 STAR 代码或 artifact 链接，最终配置仍需作者实现确认。
- 未见跨模型 / 跨数据分布预测泛化、被迁移请求的分项暂停与传输尾延迟、多次重复运行置信区间；精读页第 8 节给出完整待补测清单。

## 分类与相邻工作

本篇归入 **高效推理与部署**，排在 Revisiting Pipeline Parallelism 之后、MiniMax-M4 之前。PP Serving 调的是流水线 stage / microbatch 的时间形状与 bubble；STAR 调的是 PD 分离架构内**各 decode 实例未来还要生成多少工作**。两者分别作用于流水线调度与 decode 请求重分配，机制互补。

返回[分类目录](../README.md) · [总索引](../../README.md)
