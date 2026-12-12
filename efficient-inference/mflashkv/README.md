# MFlashKV · 提前两层选块，给远程 SSD 留出读取时间

**MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving**

Weiqi Xu、Weiwei Chen、Xunhao Lai 等 · MiniMax、北京大学、中国科学院大学 · 2026 年 12 月技术报告 · 35 页

> 多轮智能体每步只访问少量历史，但下一步要用的块可能改变。MFlashKV 把历史 KV 存在共享 SSD 池中，让训练过的索引器提前给出注意力最终使用的块集合。GPU 只为显存中缺失的历史块发起读取，每块恰好一页。
>
> An agent may attend to only a few blocks at a time, yet need different ones on its next turn. MFlashKV retains historical KV in a shared SSD pool. Two layers before attention runs, a trained indexer selects the exact blocks it will consume. The GPU fetches only missing pages while the model continues computing.

[中文精读](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/mflashkv/) · [Full English edition](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/mflashkv/en.html) · [官方 PDF](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)

- **分类**　高效推理与部署 · KV 卸载 · 两层前瞻 · 跨层与跨请求 LRU · GPU 驱动的远程 I/O
- **本地阅读**　[中文](index.html) · [English](en.html) · 两版共用 [18 图、6 表](figs/)，均按 300 DPI 从原文提取。[裁剪记录](crops.json) 可查原文页码与区域。

## 一次解码如何取回历史 KV

1. **先选块**（图 7–8）　第 n 层索引器取第 n−2 层的 MoE 前残差，在该层执行 MoE 时完成选块。读取可与第 n−1 层的计算重叠。前两层没有这个窗口，KV 留在 HBM。
2. **再查缓存**（图 9–11）　压缩后的 FP4 索引常驻显存，平均每 token、每层 18 字节。主分支的 FP8 共享 KV 每块占 16 × 256 字节，正好 **4 KiB**。同一 GPU 上的层和请求共享 LRU 缓存，预填充末尾的选块记录用于预热。
3. **只取缺页**（图 12、15）　GPU 批量提交异步读取，接近使用时再收取结果。目标层直接使用提前选出的块，省去第二轮选块与纠错读取。在每个解码 rank 有 64 个请求、缓存配额为 64K 的消融中，每步暴露的 KV 读取耗时从无前瞻的 **10.23 ms** 降至 **0.59 ms**。

## 性能和精度要分开看

- **容量与吞吐**（§8.1–8.2，图 13，表 3）　实验使用 4 个节点上的 32 块 SSD，闭环回放 429 个 DeepSWE 会话，每个会话复制 10 份，统一模拟投机接受过程。768 并发时，SSD 方案与全 HBM 分别达到 **38.5K 和 38.8K 输出 token/s**。在每个输出 token 的中位耗时不超过 25 ms 的条件下，两者最高实测吞吐分别是 **53.8K 和 38.8K token/s**，对应的并发量不同。
- **训练条件**（表 4–6）　在早期检查点直接同时启用两层前瞻与 4× 索引压缩，RULER-32K 多键检索从 **81.8% 降至 32.8%**。作者随后在更晚的长上下文检查点上分阶段切换并继续训练。系统对照统一使用适配后的模型。

## 接着读

[MSA2](../../attention-kv-cache/msa2/README.md) 解释索引器如何学会提前选块，以及共享 KV 为何能装进 4 KiB。[MiniMax-M4 总报告](../minimax-m4/README.md) 把这条存储路径放回完整推理系统。

返回[分类目录](../README.md) · [总索引](../../README.md)
