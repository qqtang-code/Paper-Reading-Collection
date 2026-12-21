# 📚 Paper Reading Collection · 论文精读合集

我的论文中文精读页合集。每篇论文一个**图文配合**的单文件 HTML 精读页:图表以 **300 DPI 高清 PNG** 内嵌或链接至论文对应页,配中文逐点解读,支持深色模式、点击看原图、KaTeX 公式渲染、打印友好。

论文 <b>22</b> 篇 · 图表 <b>239</b> 图 + <b>147</b> 表 · 3 个分类 · 中 / EN

> 🌐 **Bilingual · 中英双语**:每篇论文均提供**中文精读版 + 英文版**——十二篇论文(Declarative Attention、DeepSeek-V4.1-Flash、CoWindow Attention、HySparse2、KSA V2、Prism Attention、KITE/SST、DoSA、LongHarness Bench、Revisiting Pipeline Parallelism、MSA2、MFlashKV)为**完整英译**(`en.html`),其余十篇为**英文速读版**(完整论证摘要 + 逐图表索引 + 英文导读)。门户页右上角一键切换 中/EN,首次访问跟随浏览器语言,切换后偏好会被记住。
>
> This collection ships a **full Chinese deep-read plus an English edition for every paper** — complete English editions for the twelve papers (Declarative Attention, DeepSeek-V4.1-Flash, CoWindow Attention, HySparse2, KSA V2, Prism Attention, KITE/SST, DoSA, LongHarness Bench, Revisiting Pipeline Parallelism, MSA2, MFlashKV), and English quick-read editions (full digest of the argument + a guide to every exhibit) for the other ten. Toggle 中/EN from the portal topbar; the site follows your browser language on first visit and remembers your choice.

> 由 [paper-reading-html](https://github.com/qqtang-code/paper-reading-html) skill 制作 · 在线门户:[**qqtang-code.github.io/Paper-Reading-Collection**](https://qqtang-code.github.io/Paper-Reading-Collection/)

## 分类原则

分类只用一个轴:**这项工作在「哪一层」把钱省下来**,三层不重叠。

| 分类 | 一句话定义 | 判定问题 |
|------|-----------|---------|
| [🎯 attention-kv-cache](attention-kv-cache/) | **注意力层内部的可见键集合**——一层里哪些 key 被看到、以什么方式被决定 | 「谁来决定每个 head/层看到哪些 key?」 |
| [⚡ efficient-inference](efficient-inference/) | **模型权重与系统栈**——精度、内核、调度、部署形态 | 「同样的模型,怎么在更小的机器上更快跑起来?」 |
| [📏 benchmarks](benchmarks/) | **度量而非优化**——怎么测出模型真实的能力边界 | 「我们怎么知道它真的读懂了长上下文?」 |

第一类是这个合集里最厚的一叠(10 篇),它们按同一条谱系排列:**可见集合由谁决定**——从零学习的结构,一路走到「不需要信号」。

**结构/位置(①)** → **复用同模型已有的选择(②)** → **层内内容打分(③)** → **层内学习的轻量路由(④)** → **模型自己在思维链里声明(⑤)** → **不由信号决定(⑥)**

这条谱系越往后,决定权越靠近模型自身或越被刻意放弃:① 完全不需要选择,②③④ 用越来越贵的方式做选择(跨层复用 → 金字塔 Top-K → 层内路由器),⑤ 把选择权交给模型的自然语言输出,⑥ 则是把「选择信号到底值多少」当作被检验的对象。

**⑦ DoSA(screening cost,而非 visible set)是这一叠里的例外**:它不改变「谁被看到」,而是问「**筛选这件事本身要花多少算力**」。当其余九篇都在重新设计可见集合时,DoSA 保持 DSA 的路由规则与最终 Top-K 逐位不变,只用一个可证明不丢 winner 的分数上界,把全头打分变成条件计算——这是同一条「省在注意力层内」的轴上,第一次把刀口对准**选择器自身**的工作量。

**⑧ KSA V2 复用的是模型自己算出来的 Summary**(同一套 Summary 既当压缩记忆、又当块级路由索引);**⑨ Prism Attention 则是「复用同模型已有的选择」这一档的修正版**:共享的不再是一个已完成的判决,而是一个更宽的候选池(ρκ),下游每层在池内重新打分、保留自己的否决权——「决定权」仍不完全在每层,但「复议权」回到了每层手里。

**⑩ MSA2 将选块提前两层。** 目标层自己的索引器读取较早的隐状态，算出本层注意力实际使用的块编号。[⑲ MFlashKV](efficient-inference/mflashkv/) 利用这段时间把缺失块从 SSD 读回显存。两篇可以配合 [⑰ MiniMax-M4 总报告](efficient-inference/minimax-m4/) 阅读。

## 论文总览

| # | 论文 | 分类 | 主题标签 | 语言 | 精读时间 | 图表 | 原文 |
|---|------|------|----------|------|----------|------|------|
| 1 | **CoWindow Attention** — Full Causal Coverage Is a Collective Property | [注意力与 KV Cache](attention-kv-cache/) | 稀疏注意力 · 结构化窗口 · GQA · 张量并行 | [中](attention-kv-cache/cowindow-attention/) · [EN 完整版](attention-kv-cache/cowindow-attention/en.html) | 2026-10 | 4 图 10 表 + 2 算法 | [arXiv:2609.32704](https://arxiv.org/abs/2609.32704) |
| 2 | **HySparse2** — Hybrid Sparse Attention with Two-Level KV Sharing | [注意力与 KV Cache](attention-kv-cache/) | 混合稀疏注意力 · 两级 KV 共享 · Agentic · MoE · 长上下文 | [中](attention-kv-cache/hysparse2/) · [EN 完整版](attention-kv-cache/hysparse2/en.html) | 2026-09 | 5 图 5 表 | [arXiv:2609.26368](https://arxiv.org/abs/2609.26368) |
| 3 | **PISA** — Block Sparse Attention with Log-Linear Complexity | [注意力与 KV Cache](attention-kv-cache/) | 块稀疏注意力 · 金字塔 Top-K · LogSumExp · O(N log N) | [中](attention-kv-cache/pisa/) · [EN 速读](attention-kv-cache/pisa/en.html) | 2026-09 | 3 图 7 表 | [arXiv:2609.31093](https://arxiv.org/abs/2609.31093) |
| 4 | **Elastic Attention** — Test-time Adaptive Sparsity Ratios for Efficient Transformers | [注意力与 KV Cache](attention-kv-cache/) | 混合注意力 · 测试时自适应 · Attention Router · 长上下文 | [中](attention-kv-cache/elastic-attention/) · [EN 速读](attention-kv-cache/elastic-attention/en.html) | 2026-09 | 17 图 14 表 | [OpenReview](https://openreview.net/forum?id=rLO2NTUHSW) · [代码](https://github.com/LCM-Lab/Elastic-Attention) |
| 5 | **Declarative Attention** — Language Models Can Control Their Own Attention | [注意力与 KV Cache](attention-kv-cache/) | 声明式稀疏注意力 · KV Cache · 长上下文 · CoT · vLLM | [中](attention-kv-cache/declarative-attention/) · [EN 完整版](attention-kv-cache/declarative-attention/en.html) | 2026-09 | 10 图 10 表 | [arXiv:2609.02737](https://arxiv.org/abs/2609.02737) |
| 6 | **Random Attention** — Rethinking KV Cache Eviction for Efficient Reasoning | [注意力与 KV Cache](attention-kv-cache/) | KV Cache 驱逐 · 推理模型 · 长思维链 · vLLM | [中](attention-kv-cache/random-attention/) · [EN 速读](attention-kv-cache/random-attention/en.html) | 2026-09 | 5 图 11 表 | [arXiv:2609.03430](https://arxiv.org/abs/2609.03430) |
| 7 | **DoSA** — Dots Sparse Attention | [注意力与 KV Cache](attention-kv-cache/) | DSA Indexer · Top-K 选择 · 上界证书 · 无损剪枝 · GPU Kernel | [中](attention-kv-cache/dosa/) · [EN 完整版](attention-kv-cache/dosa/en.html) | 2026-09 | 12 图 | [arXiv:2610.13990](https://arxiv.org/abs/2610.13990) |
| 8 | **KSA V2** — Kwai Summary Attention V2 Technical Report | [注意力与 KV Cache](attention-kv-cache/) | Summary Token 混合架构 · KV Cache 压缩 · 块稀疏路由 · Retrofit | [中](attention-kv-cache/ksa-v2/) · [EN 完整版](attention-kv-cache/ksa-v2/en.html) | 2026-10 | 13 图 11 表 + 1 自绘 | [arXiv:2610.18654](https://arxiv.org/abs/2610.18654) |
| 9 | **Prism Attention** — Proposal-Refined Index Sharing Mechanism for Efficient LLMs Inference | [注意力与 KV Cache](attention-kv-cache/) | Token 级稀疏注意力 · 跨层索引复用 · 候选池 + 池内精修 · INT2 打分 · 长上下文解码 | [中](attention-kv-cache/prism-attention/) · [EN 完整版](attention-kv-cache/prism-attention/en.html) | 2026-10 | 14 图 11 表 + 1 算法 + 1 自绘 | [arXiv:2610.22985](https://arxiv.org/abs/2610.22985) |
| 10 | **MiniMax Sparse Attention 2 (MSA2)** — Hardware-Efficient Long-Context Modeling at Frontier Scale | [注意力与 KV Cache](attention-kv-cache/) | 块稀疏注意力 · Shared-KV MQA · 两层前瞻 · MagiSparse | [中](attention-kv-cache/msa2/) · [EN 完整版](attention-kv-cache/msa2/en.html) | 2026-12 | 29 图 13 表 | [MiniMax PDF](https://github.com/MiniMax-AI/MSA/blob/main/docs/MiniMax_Sparse_Attention_v2.pdf) |
| 11 | **DeepSeek-V4.1-Flash** — 552B 多模态 MoE 高效推理技术报告 | [高效推理](efficient-inference/) | KV Cache 压缩 · MoE · 多模态 · 长上下文 · FP4 | [中](efficient-inference/deepseek-v41-flash/) · [EN 完整版](efficient-inference/deepseek-v41-flash/en.html) | 2026-09 | 12 图 5 表 | [项目页](https://github.com/qqtang-code/DeepSeek-V4.1-Flash-Project-Page) |
| 12 | **ReSET** — Accurate Latency-Critical NVFP4 Reasoning via Step-Aware Temperature Scaling | [高效推理](efficient-inference/) | 量化 · NVFP4 · 低精度推理 · 温度缩放 | [中](efficient-inference/reset/) · [EN 速读](efficient-inference/reset/en.html) | 2026-08 | 8 图 16 表 | [arXiv:2606.13233](https://arxiv.org/abs/2606.13233) |
| 13 | **FreeToken** — 边缘原生的 MoE 服务系统(Bandwidth-Adaptive Execution) | [高效推理](efficient-inference/) | MoE · 边缘部署 · 服务系统 · 带宽自适应 | [中](efficient-inference/freetoken/) · [EN 速读](efficient-inference/freetoken/en.html) | 2026-09 | 5 图 1 表 | [arXiv:2608.16157](https://arxiv.org/abs/2608.16157) |
| 14 | **KITE / SST** — KV-Invariant Transformer Expansion for Efficient Agentic LLM Scaling | [高效推理](efficient-inference/) | 架构扩展 · KV 复用 · Prefill/Decode 成本分离 · MoE · Agentic | [中](efficient-inference/kite/) · [EN 完整版](efficient-inference/kite/en.html) | 2026-09 | 6 图 7 表 | [arXiv:2609.27294](https://arxiv.org/abs/2609.27294) |
| 15 | **Revisiting Pipeline Parallelism** — LLM 在线服务的动态分块与跨 stage 延迟调度(OSDI 2026) | [高效推理](efficient-inference/) | 流水线并行 · 动态 Chunked Prefill · 延迟预测模型 · Delay Scheduling · 在线服务 | [中](efficient-inference/pp-serving/) · [EN 完整版](efficient-inference/pp-serving/en.html) | 2026-10 | 14 图 1 表 + 1 算法 | [OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/hwang) |
| 16 | **STAR** — Decode-Phase Rescheduling for LLM Inference | [高效推理](efficient-inference/) | Decode 重调度 · LLM-native 长度预测 · PD 分离 · KV Cache 迁移 · 负载均衡 | [中](efficient-inference/star/) · [EN 速读](efficient-inference/star/en.html) | v2 2026-05 | 13 图 4 表 + 1 算法 | [arXiv:2510.13668v2](https://arxiv.org/abs/2510.13668v2) · [HPDC 2026](https://doi.org/10.1145/3806645.3807813) |
| 17 | **MiniMax-M4** — Scaling Model Intelligence Under Compute Constraints | [高效推理](efficient-inference/) | MSA2 · Shared-KV MQA · MFlashKV · AFD · Fast MegaEngine · DSpark | [中](efficient-inference/minimax-m4/) · [EN 速读](efficient-inference/minimax-m4/en.html) | 2026-12 | 31 图 3 表 | MiniMax 技术报告 |
| 18 | **AInfer-PD** — Communication-Safe In-Place Prefill–Decode Multiplexing for Distributed MoE Rollouts | [高效推理](efficient-inference/) | Agentic RL · Distributed MoE · In-place P/D · Collective Ordering · DeepEP | [中](efficient-inference/ainfer-pd/) · [EN 速读](efficient-inference/ainfer-pd/en.html) | 2026-11 | 10 图 6 表 | [arXiv:2609.00993](https://arxiv.org/abs/2609.00993) |
| 19 | **MFlashKV** — LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving | [高效推理](efficient-inference/) | KV 卸载 · HBM 与 SSD · 预取 · GPU 异步 I/O | [中](efficient-inference/mflashkv/) · [EN 完整版](efficient-inference/mflashkv/en.html) | 2026-12 | 18 图 6 表 | [MiniMax PDF](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf) |
| 20 | **PD Next** — Reconciling Prefill and Decode for High-Goodput Sparse-Attention MoE Serving | [高效推理](efficient-inference/) | MoE · 统一 KV 池 · 前瞻抢占 | [中](efficient-inference/pd-next/) · [EN 速读](efficient-inference/pd-next/en.html) | 2026-12 | 21 图 9 表（原文链接） | [arXiv:2612.26609](https://arxiv.org/abs/2612.26609v1) |
| 21 | **MMLongEmbed** — 长上下文场景下的多模态嵌入模型基准 | [评测基准](benchmarks/) | 多模态 · 嵌入模型 · 长上下文 · Benchmark | [中](benchmarks/mmlongembed/) · [EN 速读](benchmarks/mmlongembed/en.html) | 2026-08 | 6 图 16 表 | [GitHub](https://github.com/AmamiSora1228/MMLongEmbed) |
| 22 | **LongHarness Bench** — Stress-Testing Language Model Harnesses for Long-Context Reasoning | [评测基准](benchmarks/) | Agent Harness · 长上下文推理 · 准确率–成本权衡 | [中](benchmarks/longharness/) · [EN 完整版](benchmarks/longharness/en.html) | 2026-09 | 4 图 6 表 | [arXiv:2609.38137](https://arxiv.org/abs/2609.38137) |


## 机制对照表

下表按「省什么、谁来决定、要不要训练」对照 22 篇论文。

| # | 论文 | 省的是什么 | 机制 / 决策者 | 需要训练吗 | 代表数字 |
|---|------|-----------|--------------|-----------|---------|
| 1 | CoWindow Attention | 跨 head 重复的长程 query-key 连接 | 位置与全局 KV-head 索引(零学习、零额外开销) | 从头训练(0.6B→14B scaling law) | 8K 覆盖消融 21.32 → 89.73;128K 前向 7.4× / 反向 8.6×;14B 训 32K 时 FLOPs −28.5% |
| 2 | HySparse2 | 长上下文 prefill 里重复的 KV 构建与跨层重复存储 | 复用同模型全注意力层已有的选择与隐状态(两级 KV 共享) | 从头预训练 + 后训练(80B-A3B,1M 上下文) | 1M 上下文 prefill FLOPs 降 2.92× / 5.02×;KV cache 2.69 GB;MRCR-v2 +11.30、RULER-v2 +19.81 |
| 3 | PISA | 「挑哪些块」本身的开销(块稀疏的选择仍是 O(N²/C)) | 键金字塔上的 LogSumExp 打分 + 逐层 Top-K(每 query O(log N)) | 从头训练(4K 预训练 + 16K 继续预训练) | 256K 选块延迟比 BSA 快 9.95×;Recall@8 90.95% 对 85.91%;RULER 平均 62.80 对 54.99 |
| 4 | Elastic Attention | 混合注意力里被写死的 FA/SA 稀疏比 | 学习到的轻量路由器(0.27M 参数) | 只训路由器,骨干冻结(8×A800,12 小时) | LongBench-E 平均分全部第一;加速 1.51×–3.28×;路由延迟 0.196 ms |
| 5 | Declarative Attention | 解码时实际读取的 KV cache 量 | 模型自己在思维链里声明 | 零训练、零样本 | 注意力读取 −52.0% / −31.1%;精度 −1.27pp / −2.75pp;墙钟 0.71× / 0.77× |
| 6 | Random Attention | 被驱逐的那部分 KV 条目本身 | 不由任何信号决定:prompt 锚定 + 头内均匀随机 | 零训练(免调参) | 60 格中 31 格显著领先;vLLM 吞吐 +32–43% |
| 7 | DoSA | indexer 里"给每个 key 打全部头分数"的那部分计算 | **分数的上界证书**:正头投影到已算过的头上、负头按激活多数聚合成一行(每键、可证不丢 winner) | 零训练(纯推理期内核) | Indexer 最高 2.74× / 1.69×(vs SGLang / LiteTopK);TTFT 1.86× / 1.94×;剪枝率 97.2%–97.5% |
| 8 | KSA V2 | 远端历史的 Summary KV 体积 + Full 层读全部 KV 的算力 | **复用模型自己已有的 Summary**:存储时池化成层私有 Meta 条目(压缩),同一批 Summary 又当块级路由查询(索引) | Retrofit 继续预训练(1.9B 6.7B+3.4B;4B 6.7B+15.9B+4.2B token) | 128K 常驻缓存 −40.4%;prefill 1.51×、decode 1.27×;RULER 均值 72.39(vs 父模型 72.61) |
| 9 | Prism Attention | 跨层共享索引时,复用层被迫采信锚层的判决(层间索引漂移的精度损失) | **复用锚层的候选池,而不是锚层的 top-κ**:提案层交 ρκ 个候选(INT2 打分),精修层在池内用自己这一层的 query 重新打分、自选 top-κ(每层保留否决权) | 零训练(沿用 IndexCache 的离线层分配校准 + 推理期 Triton 内核) | 128K/BSZ=16 端到端 3.36×(15.03 → 4.47 ms);推理均分 71.43 / 73.83 对全注意力 71.95 / 74.33;精修 ≈0.011 ms 且 8K→128K 不变;GLM-5.2 上 10F11R57S 把 RULER-128K 从 93.05 拉回 95.15 |
| 10 | MiniMax Sparse Attention 2 (MSA2) | 逐层 KV 缓存、索引扫描与稀疏注意力的计算开销 | 128 个查询头共享 KV。16 个索引头取最大分数，提前两层选块 | 需要。训练中分阶段引入前瞻和 4× 索引键压缩 | 每层每 token 的 KV 为 M3 的 1/4。相对 MSA，FP8 预填充 / 解码注意力内核 TFLOP/s 为 4.48× / 8.00× |
| 11 | DeepSeek-V4.1-Flash | 全栈:激活参数、KV cache 体积、量化位宽 | 架构 + 缓存 + 精度协同(Causal Encoder-Decoder / CSA2 / FP4) | 预训练技术报告(45T 多模态 token) | 全局 KV cache 每 token 890 字节;DeepSWE v1.1 74.2;Codeforces 3471 |
| 12 | ReSET | NVFP4 量化带来的精度损失 | 按解码步骤调整 softmax 温度 + 小 M 解码内核 | 零权重改动(免训练) | AIME-120 +2.6(Qwen3-32B 77.5,超 BF16 的 75.8);内核 1.57–2.49× |
| 13 | FreeToken | 单机显存与内存带宽瓶颈 | 带宽自适应执行 | 系统实现,非训练方法 | 8GB 笔记本跑 35B;台式机跑 284B;单卡工作站跑 753B GLM-5.2 |
| 14 | KITE / SST | 训练算力与 prefill 计算(扩容不延长 KV 生产路径) | **扩容只加在不产生 KV 的一侧**:Prefiller 产 KV、Decoder 读 KV(结构约束,不冻结权重) | 需要(源 167.98B + 续训 222.55B token,累计算力对齐基线) | 67B SST prefill 活跃参数 1.12B(47B 基线 1.48B);训练损失 1.5900 最低;75:25 成本代理 −6.7% / −31.6% |
| 15 | Revisiting Pipeline Parallelism | 跨 stage 空转(pipeline bubble) | **动态 chunk 大小 + 按负载把请求在 microbatch 间迁移**:greedy 用 SLO 余量反馈,ALP 用在线延迟预测定上下界,delay scheduling 把 decode 请求从最重迁到最轻的 stage | 不需要(纯调度;ALP 只做在线 RLS 拟合) | P99 迭代时延 65.34 → 30.94 ms(2.11×);decode-heavy SLO scale 上 goodput +1.4×;SLO 达成率 TP 1.9% / PP_2048 1.6% / PP_static 92.5% / DCP_pred+DS 94.6% |
| 16 | STAR | decode 实例间随生成演化的计算与 KV 显存失衡 | **目标 LLM 隐状态 → 8.4M MLP 连续预测剩余长度 → 未来 token-load 方差最小化 → decode-to-decode 迁移**；迁移成本与目标显存双重过滤 | 目标 LLM 不训练，只训练长度预测器（100K 样本、单 H800 约 1 小时） | 平均 MAE −49.42%；最高 2.63× goodput；P99 TPOT 最多 −75.1%；小集群轨迹 OOM 199.2 s → 0 s |
| 17 | MiniMax-M4 | 长上下文 KV HBM、Attention kernel 低效与不同 batch regime 的固定 serving 开销 | MSA2 shared-KV MQA + 16-token blocks + 两层 lookahead；MFlashKV SSD 预取、AFD 与 persistent megakernel 按负载分工 | 需要（从头稀疏预训练 + 1M QAT + RL） | 2.74T 总参数 / 66B 激活；128×16=2,048 token；FP8 decode kernel 8.00×（不含 indexer/TopK）；1,589 tps/chip @ 100 tps/user |
| 18 | AInfer-PD | agentic rollout 中 decode 被整段 prefill 卡住的时间，以及共享 DeepEP 状态时 D 被迫走 normal path 的通信开销 | **rank 对齐的 segment turnstile** 在安全通信边界统一冲突 P/D collective 的跨 rank 顺序；**相位私有 DeepEP 协议/传输状态**让 normal-P 与 low-latency-D 在一个运行时并发 | 不需要（纯通信协调与状态所有权改造；模型与内核不变） | 单节点 makespan 7.1–22.5%（vs 同引擎）/ 24.8–32.9%（vs SGLang）；两节点 18.0–35.3% / 18.3–31.8%；D wait 127.3→17.5 ms；live RL 17.14→14.12 h |
| 19 | MFlashKV | 长会话的 KV 常驻显存与等待 SSD 读取的时间 | 模型提前选块。每张 GPU 跨层、跨请求共享 LRU 缓存，缺失块由 GPU 异步读回 | 需要。训练前瞻索引器和 Softmax Pool | 相对 Janus，输出吞吐 1.5–1.8×，TPOT 中位数降低 48–52%。TPOT 中位数 ≤25 ms 时实测最高 53.8K tokens/s |
| 20 | PD Next | 重复专家权重与分散 KV 容量 | P/D 独立注意力、跨卡 KV 共享和专家抢占 | 无需重训 | GLM-5.3 严格档 AgentX 输出为缓存感知 1P1D 的 1.73× |
| 21 | MMLongEmbed | —(度量,不优化) | 基准构建:4 任务 / 8 数据集 / 8,460 查询 / 11 模型 | 需要(训练与评测协议) | 现役模型靠表面特征匹配"作弊";细粒度保持随长度衰退 |
| 22 | LongHarness Bench | —(度量,不优化) | 基准构建:4 任务 × 5 模型 × 5 配置,同时测准确率与成本 | 不需要(评测既有模型–harness 组合) | 最佳仅 68%;同等准确率成本差 12.4×;多推理既不必要也不充分 |

点击论文名直达精读页:**[① CoWindow Attention](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/cowindow-attention/)** · **[② HySparse2](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/hysparse2/)** · **[③ PISA](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/pisa/)** · **[④ Elastic Attention](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/elastic-attention/)** · **[⑤ Declarative Attention](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/declarative-attention/Declarative-Attention论文精读_HTML.html)** · **[⑥ Random Attention](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/random-attention/)** · **[⑦ DoSA](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/dosa/)** · **[⑧ KSA V2](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/ksa-v2/)** · **[⑨ Prism Attention](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/prism-attention/)** · **[⑩ MiniMax Sparse Attention 2 (MSA2)](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/msa2/)** · **[⑪ DeepSeek-V4.1-Flash](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/deepseek-v41-flash/)** · **[⑫ ReSET](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/reset/)** · **[⑬ FreeToken](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/freetoken/)** · **[⑭ KITE / SST](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/kite/)** · **[⑮ Revisiting Pipeline Parallelism](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/pp-serving/)** · **[⑯ STAR](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/star/)** · **[⑰ MiniMax-M4](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/minimax-m4/)** · **[⑱ AInfer-PD](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/ainfer-pd/)** · **[⑲ MFlashKV](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/mflashkv/)** · **[⑳ PD Next](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/pd-next/)** · **[㉑ MMLongEmbed](https://qqtang-code.github.io/Paper-Reading-Collection/benchmarks/mmlongembed/)** · **[㉒ LongHarness Bench](https://qqtang-code.github.io/Paper-Reading-Collection/benchmarks/longharness/)**

## 目录结构

```
Paper-Reading-Collection/
├── README.md                    ← 本文件(总索引)
├── index.html                   ← 在线门户页(GitHub Pages 首页,中英双语切换)
├── attention-kv-cache/          ← 分类一:注意力与 KV Cache(10 篇)
│   ├── cowindow-attention/      ← arXiv:2609.32704(4 图 10 表 + 2 算法)
│   ├── hysparse2/               ← arXiv:2609.26368(5 图 5 表)
│   ├── pisa/                    ← arXiv:2609.31093(3 图 7 表 + 1 算法)
│   ├── elastic-attention/       ← OpenReview rLO2NTUHSW(17 图 14 表)
│   ├── declarative-attention/   ← arXiv:2609.02737(10 图 10 表)
│   ├── random-attention/        ← arXiv:2609.03430(5 图 11 表)
│   ├── dosa/                    ← arXiv:2610.13990(12 图)
│   ├── ksa-v2/                  ← arXiv:2610.18654(13 图 11 表 + 1 自绘)
│   ├── prism-attention/         ← arXiv:2610.22985(14 图 11 表 + 1 算法 + 1 自绘)
│   └── msa2/                    ← MiniMax Sparse Attention 2(29 图 13 表)★ 最新
├── efficient-inference/         ← 分类二:高效推理与部署(10 篇)
│   ├── deepseek-v41-flash/      ← DeepSeek-V4.1-Flash 技术报告(12 图 5 表)
│   ├── reset/                   ← arXiv:2606.13233(8 图 16 表)
│   ├── freetoken/               ← arXiv:2608.16157(5 图 1 表)
│   ├── kite/                    ← arXiv:2609.27294 KITE/SST(6 图 7 表)
│   ├── pp-serving/              ← OSDI 2026 Revisiting Pipeline Parallelism(14 图 1 表 + 1 算法)
│   ├── star/                    ← HPDC 2026 STAR(13 图 4 表 + 1 算法)
│   ├── minimax-m4/              ← MiniMax-M4 技术报告(31 图 3 表)
│   ├── ainfer-pd/               ← arXiv:2609.00993 AInfer-PD(10 图 6 表)
│   ├── mflashkv/                ← MFlashKV(18 图 6 表)
│   └── pd-next/                 ← PD Next(21 图 9 表 1 算法原文导读)★ 最新
└── benchmarks/                  ← 分类三:评测基准(2 篇)
    ├── mmlongembed/             ← 多模态长上下文嵌入基准(6 图 16 表)
    └── longharness/             ← arXiv:2609.38137 LongHarness Bench(4 图 6 表)

每个论文目录:中文精读页(index.html 或 <论文名>精读_HTML.html)
            + en.html(英文版:CoWA / HySparse2 / DA / DoSA / KSA V2 / Prism / MSA2 / DeepSeek-V4.1-Flash / KITE / PP Serving / MFlashKV / LongHarness 为完整英译,其余为英文速读)
            + figs/(原图或原创示意图,中英文页共用)
```

> 说明:`efficient-inference/` 下仍留有 `declarative-attention/`、`random-attention/`、`elastic-attention/` 三个**旧链接重定向存根**(不是精读页),用于保住分类调整前的旧 URL,请勿当作重复内容。

## 分类与各篇速览

### 🎯 attention-kv-cache/ · 注意力与 KV Cache

十篇论文讨论每层能看到哪些键。从位置规则、选择复用、内容打分到模型指令与随机驱逐，选择依据各异。DoSA 关注筛选成本，MSA2 进一步研究何时选块。

**① CoWindow Attention(2026-10 · HKUST(GZ) × BAAI · arXiv:2609.32704)**
把「每个 head 都要重复看到完整因果历史」换成「**一组 KV head 合起来看到完整因果历史**」:所有 KV head 共享近邻窗与前缀 sink 窗,剩余长程距离均分成互补区间、每个 head 认领一段。不带路由器也不带索引器,训练前向/反向、prefill 与自回归解码共用一条位置定义的规则,并按全局 KV-head 编号分配以对齐张量并行。8K 关联召回上 100% 覆盖拿到 **89.73%**(满注意力 89.97%;同窗宽、只覆盖 12.5% 的重复窗版本仅 21.32%),说明收益来自「互补」而非「窗口更大」;128K、8×H100、TP=8 的算子级基准里前向快 **7.4×**、反向 **8.6×**、解码 **3.0×**,解码算子峰值显存低 **7.6×**;0.6B→14B 上困惑度与满注意力持平,14B 训 32K 时总训练 FLOPs 降 **28.5%**。→ [精读页](attention-kv-cache/cowindow-attention/) · [原文](https://arxiv.org/abs/2609.32704)

**② HySparse2(2026-09 · 小米 LLM-Core · arXiv:2609.26368)**
长程多轮的 agentic 推理让上下文被"输入"主导:模型自己产出的 action 很短,工具返回的观测却很长。HySparse2 把跨层 KV 共享做成两级——外层 **KV Bridging** 让 cross-decoder 的全注意力层用 self-decoder 全注意力层的**输入隐状态**经各自投影构造 K/V,内层 **KV Reuse** 让同一 block 内的稀疏层复用全注意力层的 KV cache 与选择索引;再把选择粒度从 64-token 块换成单 token,并**删掉稀疏层里独立的 SWA 分支**(改为把最近 128 token 强制塞进稀疏选择)。于是 cross-decoder 的每一份 KV cache 都能由 self-decoder 隐状态导出,**prefill 建完 cache 就能退出,不必跑 cross-decoder 的 24 层**。80B-A3B 上 1M 上下文的 prefill FLOPs 相对 HySparse/Hybrid SWA 降 **2.92× / 5.02×**,KV cache **2.69 GB**(对 6.72 / 12.09 GB),后训练检索 MRCR-v2 **+11.30**、RULER-v2 **+19.81** 个百分点。→ [精读页](attention-kv-cache/hysparse2/) · [原文](https://arxiv.org/abs/2609.26368)

**③ PISA(2026-09 · 上海交通大学 / 上海创智学院 / ByteDance Seed · arXiv:2609.31093)**
块稀疏注意力省下了注意力计算,却没省下"挑哪些块"的开销:传统做法要为每个 query 对全部 $N/C$ 个键块打分,选择阶段仍是 $O(N^2/C)$。PISA 把键按 $C\to2\to2\to\cdots$ 均值池化成 $O(\log N)$ 层的金字塔,选择时从最粗层往下逐层 Top-K——每层只给上一层幸存块的孩子打分,保留 Top-$K$ 再展开;块分数用子块摘要上的 LogSumExp(并给出 Jensen 不等式夹逼论证),而非均值平均。每个 query 的选路开销因此降到 $O(\log N)$,整段序列 $O(N\log N)$,解码 $O(\log N)$。256K 选块延迟比 BSA 快 **9.95×**,Recall@8 **90.95%** 对 BSA 的 85.91%,RULER 平均 **62.80** 对 54.99;16K 以内 BSA 更快,交叉点在 16K–32K 之间。→ [精读页](attention-kv-cache/pisa/) · [原文](https://arxiv.org/abs/2609.31093)

**④ Elastic Attention(2026-09 · 苏州大学 LCM Lab × 百度,ICML 2026 投稿)**
混合注意力(FA + SA)的 FA/SA 比例从静态超参数变成**输入自适应**:每层挂一个 **0.27M 参数**的轻量 Attention Router(Gumbel-Softmax + STE 训练),推理时按输入把每个 KV 头分配到 FA 或 SA——摘要/代码任务稀疏到 ~0.82、问答任务守住 0.63–0.68。**8×A800 训练 12 小时、骨干完全冻结**,Qwen3-4B/8B 与 Llama-3.1-8B 在 LongBench-E 平均分全部第一,RULER 外推 256K 优势最大;融合 kernel 让同层不同模式的头一次前向算完,加速 **1.51×–3.28×**,路由器延迟仅 **0.196 ms** 且与序列长度无关。→ [精读页](attention-kv-cache/elastic-attention/) · [原文](https://openreview.net/forum?id=rLO2NTUHSW) · [代码](https://github.com/LCM-Lab/Elastic-Attention)

**⑤ Declarative Attention(2026-09 · KAIST AI × Google DeepMind)**
让模型在思维链里用 `<global>` / `<focus>` / `<local>` 标签**声明自己要看哪里**,推理引擎像解析工具调用一样解析声明并跳过大部分 KV cache 读取——零训练、零样本。15 项长上下文任务上注意力读取降 **52.0% / 31.1%**(Gemma-4-31B / Qwen-3.6-27B),精度仅降 1.27pp / 2.75pp;roofline 估算解码墙钟降至 **0.71× / 0.77×**。→ [精读页](attention-kv-cache/declarative-attention/) · [原文](https://arxiv.org/abs/2609.02737)

**⑥ Random Attention(2026-09 · Salesforce AI Research + UIUC)**
KV cache 驱逐不需要打分:保住 prompt + 每个 KV 头内均匀随机驱逐、不打任何分,4 模型 × 6 推理任务追平最强基线(**60 格中 31 格显著领先**、仅 1 格落后),vLLM 部署吞吐再快 **32–43%**。机制账:prompt 是 cache 的脆弱部分;推理轨迹靠"文本复述 + 跨头复制"两层冗余自我保护——选择信号真正剩下的用武之地,是"只说一次、从不复述"的稀有事实。→ [精读页](attention-kv-cache/random-attention/) · [原文](https://arxiv.org/abs/2609.03430)

**⑦ DoSA(2026-09 · arXiv:2610.13990)**
稀疏注意力只访问少数 key,但「找出这些 key」仍要对每个 key 打全部头的分。DoSA 的核心观察是:**Top-K 选择只需要排除候选的充分证据,不需要它的完整分数**——构造一个严格不低于真实分数的上界 $U_i$、配一个由种子集合给出的阈值下界 $\tau$,两者一旦分离就**认证式拒绝**,选出的 token 与全量打分逐位一致(**无损**)。难点在打分函数带 ReLU 且头权重有正有负:正头投影到已算过的头上、负头按激活多数聚合成一行。零训练纯推理内核:**Indexer 最高 2.74× / 1.69×**(vs SGLang / LiteTopK),1M 上下文 TTFT **1.86× / 1.94×**,剪枝率 **97.2%–97.5%**。→ [精读页](attention-kv-cache/dosa/) · [原文](https://arxiv.org/abs/2610.13990)

**⑧ KSA V2(2026-10 · 快手 OneRec Team · arXiv:2610.18654)**
KSA 这类 Summary token 混合架构里,每个 chunk 后面的 Summary 每层都被算出来、又被逐层精修,却只被当作"低分辨率记忆"读。KSA V2 的观察是:**同一套 Summary 可以同时演两个角色**。作为**记忆**,它可以在**存储时**被再压一次——把每 $k_m$ 个连续 Summary KV 池化成一个层私有的 Meta 条目,远端历史压缩率从 $k_s=8$ 提到 $k_s k_m=\mathbf{1024}$,而**层间流动的 Summary 表示完全不动**——于是"压多狠"与"传多粗"这两个原本焊死在同一个参数($k_s$)上的旋钮被拆开(C-KSA)。作为**索引**,它又当路由查询给每个 $b$-token 文本块打分,让原来读全部因果 KV 的 Full 层只读 sink + 被选中的块 + 局部窗口(S-KSA)。两者都不增 token、不改布局,可直接 retrofit 进已训好的模型。1.9B/128K 下常驻缓存 **6.31 GiB**(Hybrid KSA 10.59、Full 24.00,降 **40.4% / 73.7%**),prefill **44,971 tok/s**(**1.51×** / **2.16×**),decode **198.85 tok/s**(**1.27×**),而六长度 RULER 均值仅从 72.61 掉到 **72.39**。明确退化项:块选择在聚合型任务上失分,频繁词抽取从 45.00 掉到 **26.67**。→ [精读页](attention-kv-cache/ksa-v2/) · [原文](https://arxiv.org/abs/2610.18654)

**⑨ Prism Attention(2026-10 · 苏州大学 × 百度 · NeurIPS 2026 · arXiv:2610.22985)**
token 级稀疏注意力省下的是「读多少 KV」,但决定读哪些 KV 的索引本身要扫全上下文;跨层共享索引省掉了这笔开销,代价却是把「本层真正的 top-κ」换成「锚层的 top-κ」。Prism 只改一件事:**锚层(Proposal)交出的不是判决,而是一个放大 $\rho$ 倍的候选池($\rho\kappa$)**,下游精修层在池内用**自己这一层的** query 重新打分、自选 top-κ——决定权回到每层手里,而精修成本正比于 $\rho\kappa$ 而非上下文长度:**每层约 0.011 ms,8K→128K 几乎不变**。提案层只占 1/4(Proposal:Refined = 1:3,Qwen3-4B 的 36 层里 9 层),其全上下文打分用 INT2 分组非对称量化的键缓存、并在 GQA 组内做 max 归约,每 KV head 每步只读一次;1:3 的分区沿用 IndexCache 的离线贪心校准,不训练权重。128K/BSZ=16 端到端每步解码 **3.36×**(15.03 → 4.47 ms);推理均分 **71.43 / 73.83**(全注意力 71.95 / 74.33),LongBench 均分 **54.98 / 54.97**(55.07 / 54.58);78 层 GLM-5.2 上把 Full 层砍到一半、用 10F11R57S 把 RULER-128K 从 93.05 拉回 **95.15**,LongBenchV2 66.06 还反超原生默认的 65.91。代价同样清楚:16K/BSZ=1 只有 **0.86×**(比稠密还慢),相对 IndexCache 时延反慢约 0.7%,收益在精度。→ [精读页](attention-kv-cache/prism-attention/) · [原文](https://arxiv.org/abs/2610.22985)

**⑩ MiniMax Sparse Attention 2 (MSA2)（2026-12 · MiniMax）**
同一块 KV 从显存读一次，能支撑多少计算？MSA2 让 128 个查询头共享一份 256 维 KV，把块长从 128 缩到 16 个 token。16 个索引头用最大值归约打分，Softmax Pool 把每 4 个索引键压成 1 个。目标层索引器提前两层读取 MoE 前的残差，选出最多 **128 × 16 = 2,048 个 token**。每层每 token 的 KV 缓存为 MiniMax-M3 的 **1/4**。图 13 测得 FP8 预填充和解码的稀疏注意力内核有效 TFLOP/s 分别为 MSA 的 **4.48× 和 8.00×**。端到端服务表现另见 [MFlashKV](efficient-inference/mflashkv/)。→ [精读页](attention-kv-cache/msa2/) · [EN 完整版](attention-kv-cache/msa2/en.html) · [原文](https://github.com/MiniMax-AI/MSA/blob/main/docs/MiniMax_Sparse_Attention_v2.pdf)

### ⚡ efficient-inference/ · 高效推理与部署

十篇论文涉及模型架构、量化与内核、部署、扩容、流水线调度、解码重调度、全栈协同、原位 P/D 通信、KV 卸载与跨卡共享。

**⑪ DeepSeek-V4.1-Flash(2026-09 · DeepSeek 技术报告)**
552B 多模态 MoE:Causal Encoder-Decoder 让 prefill 只激活 8B(decode 16B);CSA2 跨层 KV 复用 + FP4(MXFP4)量化把全局 KV Cache 压到**每 token 890 字节**(V4-Flash 的 1/4、V1 的 1/437),SWA Bounded Replay 再把持久缓存压到上代的 1/8;配 196B 条件记忆 Engram 与 45T 多模态 token 预训练,性能反超更大的 V4-Flash——DeepSWE v1.1 **74.2**、Terminal-Bench 2.1 **90.6**、Codeforces **3471**。→ [精读页](efficient-inference/deepseek-v41-flash/) · [项目页](https://github.com/qqtang-code/DeepSeek-V4.1-Flash-Project-Page)

**⑫ ReSET(2026-08)**
NVFP4 低精度推理在延迟敏感(交互式)场景下的精度救星:**步骤感知温度缩放**(Step-Aware Temperature Scaling)按解码步骤动态调整 softmax 温度,配合 CUDA-core 小 M 解码内核,在不牺牲延迟的前提下恢复量化精度。→ [精读页](efficient-inference/reset/) · [原文](https://arxiv.org/abs/2606.13233)

**⑬ FreeToken(2026-09)**
把个人电脑变成统一的弹性推理平台:带宽自适应执行(Bandwidth-Adaptive Execution)让 **8GB 显存笔记本跑 35B 模型**、游戏台式机跑 284B、单张工作站 GPU 跑 **753B GLM-5.2**,且快到能支撑真实 agent 负载。→ [精读页](efficient-inference/freetoken/) · [原文](https://arxiv.org/abs/2608.16157)

**⑭ KITE / SST(2026-09 · StepFun)**
扩容时把容量全加在"只读 KV"的一侧:先训 33.8B 小模型,再用中间 checkpoint 扩出一座读 KV 的 Decoder 塔联合续训——**推理时 bulk prefill 只跑原来的 Prefiller 塔(1.12B 活跃参数,比 47B 基线的 1.48B 还少)**,新增容量只在 decode 与末位预测上场(decode 2.15B)。SST 把源塔扩成 67B MoE,在累计理论训练算力对齐 47B/63B 经典 Transformer 的条件下训练 EMA-200 损失最低(**1.5900** vs 1.6006/1.5921),七项下游任务(OpenBookQA 75.00、MMLU 60.54、GSM8K 58.38、MATH 34.36、HumanEval 37.80、MBPP 51.40、BBH 52.74)全部第一;75:25 的 prefill:decode 成本代理比 47B 低 **6.7%**、比 63B 低 **31.6%**,与 63B 在 13.4:86.6、与 47B 在 **65.5:34.5** 打平——prefill 占比越高越划算,正好落在 OpenRouter 实测的 67.4–76.7% 未缓存输入账单区间内。全文只押一条约束:**未来 KV 的产生不得依赖 Decoder 的历史状态**。→ [精读页](efficient-inference/kite/) · [原文](https://arxiv.org/abs/2609.27294)

**⑮ Revisiting Pipeline Parallelism(2026-10 · Korea University · OSDI 2026)**
把在单机多卡上被 TP 挤到角落的流水线并行重新拿回来做在线服务:先证明**静态调好 chunk 的 PP 已在 goodput 上反超 TP**(通信量小、PCIe 4.0 上尤其划算),再把在线场景里被放大的 pipeline bubble 拆成三类——**P-P**(两条 2048 / 128 的 prompt 前后脚进入 prefill,一次气泡约 **627 ms**)、**P-D**(prefill 与 decode 落在不同 microbatch)、**D-D**(decode-only 迭代里 microbatch 请求数失衡;线性层是 step function,batch 128→129 就有约 **31%** 的时延跳变)。两条抓手分别对应:**DCP_pred** 用「离线线性层项 + 在线注意力项(RLS 拟合)」的 ALP 延迟模型,按 $TPOT_{SLO}$ 定上界、$TTFT_{SLO}$ 定下界,取最小可行 chunk(Table 1 把 MAPE 从 15.85% 压到 **3.26%**);**delay scheduling** 在 decode-only 迭代里把请求从最重的 microbatch 迁到最轻的,并对齐到 128/256/384 的硬件友好边界。AzureConv 上 TPOT/E2E 分别压 **35% / 31%**,P99 迭代时延 65.34 → **30.94 ms(2.11×)**;decode-heavy 的 SLO scale 上 delay scheduling 单独贡献 goodput **+1.4×**;AzureConv 真实 trace 上 SLO 达成率 TP **1.9%** / PP_2048 **1.6%** / PP_static **92.5%** / DCP_pred+DS **94.6%**。代价:被挂起请求的 P99 TPOT 差 15%,SLO 收到 0.6 以下 DS 就失效。→ [精读页](efficient-inference/pp-serving/) · [原文](https://www.usenix.org/system/files/osdi26-hwang.pdf)

**⑯ STAR(v2 2026-05 · 南京大学 × 阿里巴巴 · HPDC 2026)**
长输出推理会让 prefill 后的初次 decode 分配迅速过期:短请求退出,长请求继续累积 KV Cache,最终形成 TPOT 尾延迟与 OOM 热点。STAR 复用目标 LLM 最后一层、最后 token 的隐状态,用 **8.4M 参数 MLP** 持续预测剩余长度,再以当前与未来 token-load 方差引导 decode-to-decode 迁移;候选必须同时通过迁移成本与目标端显存过滤。平均 MAE 降低 **49.42%**,大集群 ShareGPT 0.20 req/s 时 goodput 0.102 → 0.142 → **0.157**,P99 TPOT 39.57 → 31.72 → **26.49 ms**;小集群 2,000 秒轨迹中,有预测 STAR 的方差为 **0.780 ms²**(Oracle 0.741),OOM 从 vLLM 的 **199.2 s** 降至 **0 s**,迁移 65 次而非 Oracle 的 51 次。8–256 总实例结果来自使用 Oracle 剩余长度的模拟,精读页另核对 underload 非对称公式、2048 隐藏维超出所述搜索范围等复现疑点。→ [精读页](efficient-inference/star/) · [EN 速读](efficient-inference/star/en.html) · [原文](https://arxiv.org/abs/2510.13668v2)

**⑰ MiniMax-M4(2026-12 · MiniMax 技术报告)**
2.74T 总参数、66B 激活、1M context 的原生多模态 MoE。MSA2 以 **128:1 shared-KV MQA** 让一次 KV 读取支撑更多矩阵计算，以 **16-token blocks** 同时实现细粒度检索和 **4 KiB SSD 页对齐**，并用两层 lookahead 提前产生真实块选择；MFlashKV 因而能把完整历史放在 SSD，只在 Attention 前预取选中工作集。推理栈按负载分工：AFD 面向非 supernode 并发 decode，Fast MegaEngine 面向小 batch 低延迟，功耗感知调优处理持续 prefill 的共享降频。相对 MSA，FP8 decode kernel 有效 TFLOP/s 为 **8.00×**（明确不含 indexer/TopK）；Ascend 950DT 上报告 **1,589 tps/chip @ 100 tps/user**。精读页另给出 1M KV 账本与质量消融、SSD 尾延迟和统一 serving 复现的证据边界。→ [精读页](efficient-inference/minimax-m4/) · [EN 速读](efficient-inference/minimax-m4/en.html)

**⑱ AInfer-PD(v3 2026-11 · Ant Group · arXiv:2609.00993)**
agentic RL rollout 里，多轮依赖轨迹会不断把 continuation prefill 混入正在进行的 decode；实例级 P/D 分离要复制权重并迁移 KV，原位复用又会在分布式 MoE 中撞上两个约束——P 的 full-TP AllReduce 与 D 的 DP-attention collective 相交，不同 rank 反向 enqueue 会闭合成等待环；DeepEP 的 normal/low-latency 两条路径共享可变协议状态，原本只能二选一。AInfer-PD 用 **rank-aligned segment turnstile** 在安全通信边界统一所有 rank 的 D/P enqueue 顺序、把冲突 P collective 放到 D graph-launch stream 上，再用**相位私有 DeepEP 状态**（含不相交 QP 区间）让 normal-P 与 low-latency-D 在一个运行时并发。单节点固定 workload 完成时间较同引擎降 **7.1–22.5%**、较 SGLang 降 **24.8–32.9%**；两节点 **18.0–35.3% / 18.3–31.8%**；同引擎消融中 D 平均等待 **127.3→17.5 ms**、makespan 再降 **8.6%**。代价同样清楚：两节点 p99 TTFT 升 **13.2–37.9%**，decode-only 启用 P/D 路径反而降 6.7%，live RL 的 17.6% 是运营证据而非配对实验。→ [精读页](efficient-inference/ainfer-pd/) · [EN 速读](efficient-inference/ainfer-pd/en.html)

**⑲ MFlashKV（2026-12 · MiniMax）**
稀疏注意力每步只读少量 KV，下一步却可能需要此前冷门的块。MFlashKV 把完整历史保留在 SSD，把压缩后的索引留在显存。[MSA2](attention-kv-cache/msa2/) 提前两层给出注意力实际使用的块编号，GPU 检查跨层、跨请求的共享 LRU 缓存，每个缺失块恰好读取 **1 个 4 KiB 页**。在 MiniMax-M4 多轮会话实验中，输出吞吐达到 Janus 的 **1.5–1.8×**，每个输出 token 的耗时中位数降低 **48–52%**。在中位数不超过 25 ms 的约束下，MFlashKV 实测最高 **53.8K tokens/s**，全 HBM 方案为 **38.8K tokens/s**。→ [精读页](efficient-inference/mflashkv/) · [EN 完整版](efficient-inference/mflashkv/en.html) · [原文](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)

**⑳ PD Next（2026-12 · Rank Computing）**
让预填充和解码共享同一份路由专家，把专家卡的剩余显存分配给跨轮 KV。GLM-5.3 在 AgentX 严格档下的达标输出吞吐为缓存感知 1P1D 的 1.73 倍。短上下文时，更多解码注意力卡反而占优。

### 📏 benchmarks/ · 评测基准

度量模型真实能力的研究。

**㉑ MMLongEmbed(2026-08)**
首个专门评测**多模态嵌入模型(MEM)长上下文能力**的基准:4 个检索任务、8 个数据集、8,460 个查询、11 个模型。核心发现:现役模型依赖表面特征匹配"作弊",细粒度信息保持随上下文长度显著衰退——"窗口大"不等于"读得懂"。→ [精读页](benchmarks/mmlongembed/) · [原文](https://github.com/AmamiSora1228/MMLongEmbed)

**㉒ LongHarness Bench(2026-09 · arXiv:2609.38137)**
第一个把 **harness 本身**当评测对象的基准:**4 个信息密集任务 × 5 模型 × 5 配置**,同时测准确率与成本。最好的配置只到 **68%**;同等准确率成本可差 **12.4 倍**;「多推理」既不必要也不充分(RLM 92% 要 $7.23,mini-swe-agent 100% 只要 $0.583)。→ [精读页](benchmarks/longharness/) · [原文](https://arxiv.org/abs/2609.38137)

## 如何阅读

- **在线**:打开 [GitHub Pages 门户](https://qqtang-code.github.io/Paper-Reading-Collection/),或直接访问上表任一精读页链接;
- **本地**:`git clone` 后用浏览器打开任意论文目录下的 `index.html`(图片为相对路径 `figs/`,无需联网;公式渲染一般需联网加载 KaTeX CDN,唯 KSA V2 与 Prism Attention 把 KaTeX 随页面打包,可完全离线);
- **语言切换**:门户页与每个精读页顶栏都有 **中/EN** 按钮——中文页点击 `EN` 跳转同目录 `en.html`,英文页点击 `中文` 跳回中文精读页;首次访问跟随浏览器语言,偏好保存在浏览器本地(localStorage `pr-lang`)。

每个精读页的章节结构大致为:**速览 → 背景 → 方法 → 系统实现 → 实验 → 规模化 → 讨论/点评 → 术语速查**,图表内嵌在对应讲解段落里,而非单独的图库。英文速读版结构对应:**Overview → Background → Observations/Challenges → Method → Kernel/System → Results → Commentary → Glossary**,包含全部图表与原文图注。

## 如何新增一篇精读

1. 用 [paper-reading-html](https://github.com/qqtang-code/paper-reading-html) skill 生成精读页(`index.html` + `figs/`),并按 skill 的溯源规范补齐:速览章「读数约定」、上游方法的行内引用、点评章「技术来源一览」与「未披露、值得补测」清单、图注原文页码(`scripts/add_pagerefs.py` 从 `crops.json` 批量注入);
2. 按上面的分类原则放入对应分类目录(没有合适的分类就新建一个),并在该目录 `README.md` 里登记,同时写明它在「决策者」谱系上的位置;
3. 在本 README 的**总览表**、**机制对照表**、**目录结构树**与**分类速览**四处登记,并同步门户页 `index.html`;编号 = 分类顺序,新论文插入所属分类的正确位置并顺延后续编号;
4. push 到 `main`,GitHub Pages 自动更新。

## 说明

- 各精读页此前以独立仓库发布(`ReSET-Project-Page`、`MMLongEmbed-PaperReading-Page`、`FreeToken-Project-Page`、`Declarative-Attention-Project-Page`、`DeepSeek-V4.1-Flash-Project-Page`、`Elastic-Attention-Project-Page`、`CoWindow-Attention-Project-Page`),现已整合至本仓库;旧仓库与其 Pages 链接暂时保留,后续可归档。
- 分类调整历史:注意力层的工作(Declarative / Random / Elastic Attention)已从 `efficient-inference/` 移至 `attention-kv-cache/`,旧链接留有自动重定向页面。最新一次规整把分类依据统一为「**省在哪一层**」,注意力类内部改用「**可见键集合由谁决定**」这条谱系排序,**编号改为按分类顺序**(注意力与 KV Cache ①–⑩、高效推理与部署 ⑪–⑳、评测基准 ㉑–㉒),并新增「机制对照表」;此后 KITE/SST 作为第 4 篇高效推理工作插入,Prism Attention 作为注意力类的第 9 篇插入 ⑨ 位,Revisiting Pipeline Parallelism 作为第 5 篇高效推理工作插入 ⑭ 位,MiniMax-M4 作为第 6 篇高效推理工作加入,STAR 作为第 2 篇调度方向 / 第 7 篇高效推理工作插入 ⑮ 位,其后各篇编号整体顺延;AInfer-PD 作为第 8 篇高效推理工作追加为 ⑰,评测基准两篇顺延为 ⑱–⑲。加入 MSA2（⑩）与 MFlashKV（⑲）后，本次新增 PD Next（⑳），评测基准顺延为 ㉑–㉒。目录名与既有 URL 均未改动，旧链接照常可访问。
- 精读页中的解读文字为编者观点,关键数字均与论文原文核对;图片以 300 DPI 摘自原文,版权归原作者所有,仅供学习研究。