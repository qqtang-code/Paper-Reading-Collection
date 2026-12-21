# ⚡ 高效推理与部署(Efficient Inference & Deployment)

在模型与系统层面让 LLM 推理更快、更省、能部署到更小硬件:低精度量化、架构与 KV 压缩、服务系统,以及"把扩容本身做成省算力手段"的架构工作。每篇均含中文精读页与英文版;编号按分类顺序(⑪–⑳)。

| 论文 | 主题 | 中文精读 | 英文版 |
|------|------|----------|--------|
| FreeToken(2026-09) | MoE · 边缘部署 · 带宽自适应 | [freetoken/](freetoken/) | [en.html(英文速读)](freetoken/en.html) |
| ReSET(2026-08) | 量化 · NVFP4 · 温度缩放 | [reset/](reset/) | [en.html(英文速读)](reset/en.html) |
| DeepSeek-V4.1-Flash(2026-09) | KV Cache 压缩 · MoE · 多模态 · 长上下文 | [deepseek-v41-flash/](deepseek-v41-flash/) | [en.html(完整英译)](deepseek-v41-flash/en.html) |
| KITE / SST(2026-09 · StepFun) | 架构扩展 · KV 复用 · Prefill/Decode 成本分离 · MoE | [kite/](kite/) | [en.html(完整英译)](kite/en.html) |
| Revisiting Pipeline Parallelism(2026-10 · OSDI 2026 · Korea University) | 流水线并行 · 动态 Chunked Prefill · 延迟预测模型 · Delay Scheduling · 在线服务 | [pp-serving/](pp-serving/) | [en.html(完整英译)](pp-serving/en.html) |
| STAR(v2 2026-05 · HPDC 2026 · 南京大学 × 阿里巴巴) | Decode 重调度 · LLM-native 剩余长度预测 · PD 分离 · KV Cache 迁移 · 负载均衡 | [star/](star/) | [en.html(英文速读)](star/en.html) |
| MiniMax-M4(2026-12 · MiniMax 技术报告) | MSA2 · Shared-KV MQA · MFlashKV · AFD · Fast MegaEngine · DSpark | [minimax-m4/](minimax-m4/) | [en.html(英文速读)](minimax-m4/en.html) |
| AInfer-PD(v3 2026-11 · Ant Group) | Agentic RL · Distributed MoE · In-place P/D · Collective Ordering · DeepEP | [ainfer-pd/](ainfer-pd/) | [en.html(英文速读)](ainfer-pd/en.html) |
| MFlashKV(2026-12 · MiniMax) | KV 卸载 · 两层前瞻 · 4 KiB SSD 页 · 跨层与跨请求共享 LRU · GPU 异步 I/O | [mflashkv/](mflashkv/) | [en.html(完整英译)](mflashkv/en.html) |
| PD Next (2026-12 · Rank Computing) | 共享专家 · 统一 KV 池 · 前瞻抢占 | [pd-next/](pd-next/) | [EN 速读](pd-next/en.html) |

三类通信/调度工作互补:**Revisiting Pipeline Parallelism** 调流水线 stage / microbatch 的时间形状,减少 pipeline bubble;**STAR** 用目标 LLM 隐状态持续预测剩余生成长度,在 PD 分离的 decode 实例之间迁移请求,均衡当前与未来 token 负载;**AInfer-PD** 则在同一 worker 内让长 prefill 分段推进,用 rank 对齐的 collective 顺序与相位私有 DeepEP 状态,消除原位 P/D 复用的分布式通信环。三者分别作用于跨 stage 流水线、decode 请求重分配与同 worker 的 P/D 通信协调。

[MiniMax-M4 总报告](minimax-m4/) 中的 KV 卸载设计可以分两步读。先看 [MSA2](../attention-kv-cache/msa2/) 如何提前两层选出所需 KV 块，再看 [MFlashKV](mflashkv/) 如何调度显存缓存和 SSD 读取，以及并发会话数如何影响实际吞吐。

注意力层面的工作(稀疏注意力、KV Cache 驱逐、稀疏比路由)见 [attention-kv-cache/](../attention-kv-cache/)。

返回[总索引](../README.md)。
