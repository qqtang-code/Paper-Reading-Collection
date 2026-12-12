# MSA2 · 让 128 个查询头共用一次 KV 读取

**MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale**

Xunhao Lai、Vito Zhang、Yufeng Yang 等 · MiniMax 等 · 2026 年 12 月技术报告 · 52 页

> 选中的 token 少了，GPU 仍可能在等数据或等 softmax。MSA2 让 128 个查询头共享一个 KV 头，用较宽的向量提高每次指数运算对应的矩阵计算量。从第 2 层起（层号从 0 开始），每层的索引器提前两层选出目标块，给读取历史 KV 留出时间。
>
> Selecting fewer tokens can still leave a GPU waiting for memory or softmax. MSA2 reuses one KV head across 128 query heads and widens the vectors to do more matrix work per exponential. Starting at layer 2 (zero-based), each indexer selects its own blocks two layers early, leaving time to fetch historical KV.

[中文精读](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/msa2/) · [Full English edition](https://qqtang-code.github.io/Paper-Reading-Collection/attention-kv-cache/msa2/en.html) · [官方 PDF](https://github.com/MiniMax-AI/MSA/blob/main/docs/MiniMax_Sparse_Attention_v2.pdf)

- **分类**　注意力与 KV Cache · 学习式块选择 · Shared-KV MQA · Max-Max · Softmax Pool · MagiSparse
- **本地阅读**　[中文](index.html) · [English](en.html) · 两版共用 [29 图、13 表](figs/)，含附录，均按 300 DPI 从原文提取。[裁剪记录](crops.json) 可查原文页码与区域。

## 跟着一次查询读懂两条分支

1. **谁选块**（图 1–5，表 3）　从第 2 层起（层号从 0 开始），第 n 层的索引器读取第 n−2 层的 MoE 前残差，用自己的投影打分。训练时的共享归一化约束让不同索引头的分数可比。推理时在 16 个索引头和块内压缩键上直接取最大值，省去打分时的指数运算。前两层使用各自的输入。
2. **压缩了什么**（图 7–10，§4.1）　Softmax Pool 把 4 个索引键合为 1 个，每个 16-token 块保留 4 个代表键。1M 上下文仍有 65,536 个候选块。索引器选出的 128 块给主分支提供 2,048 个 token 的名义预算，实际可见范围还受因果掩码限制。
3. **数据怎么复用**（式 2，图 11–13）　主分支每个 token、每层只存一个 256 维向量。键使用全部维度，其中 64 维施加 RoPE，值直接复用其余 192 维。与 MSA 相比，主分支 KV 占用降到四分之一。

## 两组数字的适用范围

- **图 13，算子性能**　与 MSA 相比，MSA2 的 FP8 预填充和解码稀疏注意力内核分别达到 **4.48× 和 8.00×** 的 TFLOP/s。各方法使用各自模型的头配置。端到端吞吐还取决于索引、Top-k、访存与其他模型层。
- **图 26–28、表 11，检索边界**　在 128K 单 token 键检索的 800 条样本上，全部索引层压缩时准确率为 **74.50%**，保留 5 层不压缩为 **93.38%**，全部不压缩为 **94.50%**。选这 5 层所用的 200 条校准样本来自同一批数据，泛化效果仍需独立测试。

## 接着读

[MFlashKV](../../efficient-inference/mflashkv/README.md) 追踪这些选中的块如何从 SSD 进入 HBM，解释为何 16 个 token 恰好占一页。[MiniMax-M4 总报告](../../efficient-inference/minimax-m4/README.md) 展示两项设计如何进入完整模型。

返回[分类目录](../README.md) · [总索引](../../README.md)
