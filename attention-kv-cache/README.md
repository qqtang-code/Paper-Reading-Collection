# 🎯 注意力与 KV Cache(Attention & KV Cache)

**这一层解决「一层里哪些 key 被看到」。** 十篇论文排在同一条谱系上——**可见键集合由谁决定**,决定权从外在结构逐步移向模型自身,直到被刻意放弃;DoSA 是这一叠里的例外:它不改决策者,只改「筛选」这件事本身要花多少算力。

| 决策者 | 论文 | 机制 | 精读 | 英文版 |
|--------|------|------|------|--------|
| **位置 / 结构**(零学习、零选择开销) | CoWindow Attention(2026-10) | 共享近邻窗 + 前缀 sink 窗,长程距离按全局 KV-head 索引均分成互补区间;训练与推理同一规则 | [cowindow-attention/](cowindow-attention/) | [en.html(完整英译)](cowindow-attention/en.html) |
| **复用同模型已有的选择** | HySparse2(2026-09) | 两级 KV 共享:cross-decoder 全注意力层用 self-decoder 隐状态构造 K/V;稀疏层复用全注意力层的 KV cache 与选择索引,并把最近 128 token 强制入选 | [hysparse2/](hysparse2/) | [en.html(完整英译)](hysparse2/en.html) |
| **复用同模型已有的选择(修正版)** | Prism Attention(2026-10) | 锚层(Proposal)不再交 top-$\kappa$,而交一个放大 $\rho$ 倍的候选池 $\rho\kappa$(INT2 分组非对称量化打分);下游精修层在池内用自己的 query 重新打分、自选 top-$\kappa$——精修成本 $\propto \rho\kappa$,与上下文长度无关 | [prism-attention/](prism-attention/) | [en.html(完整英译)](prism-attention/en.html) |
| **层内内容打分** | PISA(2026-09) | 键做 $O(\log N)$ 层金字塔,从最粗层逐层 Top-K 展开,块分数用子块摘要上的 LogSumExp | [pisa/](pisa/) | [en.html(英文速读)](pisa/en.html) |
| **层内学习的轻量路由** | Elastic Attention(2026-09) | 每层 0.27M 参数 Attention Router 按输入决定每个 KV 头走全注意力还是稀疏注意力 | [elastic-attention/](elastic-attention/) | [en.html(英文速读)](elastic-attention/en.html) |
| **模型自己声明** | Declarative Attention(2026-09) | 模型在思维链里用 `<global>` / `<focus>` / `<local>` 标签声明看哪里,引擎解析后跳过大部分 KV 读取 | [declarative-attention/](declarative-attention/) | [en.html(完整英译)](declarative-attention/en.html) |
| **复用同模型已有的 Summary** | KSA V2(2026-10) | 3:1 混合里每个 chunk 的 Summary 本就被逐层精修却只当低分辨率记忆用。KSA V2 让它演两个角色:**存储时**把每 $k_m$ 个连续 Summary KV 池化成层私有 Meta 条目(远端压缩率 $k_s\to k_s k_m=1024$,而层间流动的 Summary 表示不动),同一批 Summary 又当块级路由查询给每个 $b$-token 块打分、让原 Full 层只读 sink + 选中块 + 局部窗口 | [ksa-v2/](ksa-v2/) | [en.html(完整英译)](ksa-v2/en.html) |
| **不需要信号** | Random Attention(2026-09) | 保住 prompt + 每个 KV 头内均匀随机驱逐;证明选择信号几乎不贡献精度 | [random-attention/](random-attention/) | [en.html(英文速读)](random-attention/en.html) |
| **不改决策者(例外:选择本身的算力)** | DoSA(2026-09) | 不改「谁被看到」:用一个可证明不丢 winner 的分数上界做认证式拒绝,把每个 key 的全头打分从无条件计算变成条件计算 | [dosa/](dosa/) | [en.html(完整英译)](dosa/en.html) |
| **目标层的索引器提前两层选块** | MiniMax Sparse Attention 2 (MSA2, 2026-12) | 16 个索引头取最大分数，4× Softmax Pool 压缩索引键。128 个查询头共享 KV，最多选取 128 个 16-token 块 | [msa2/](msa2/) | [en.html(完整英译)](msa2/en.html) |

几个互补的读法:

- **CoWindow Attention 与 HySparse2 都在"不动选择质量"的前提下省钱**,但省钱的位置不同:前者消掉跨 head 重复的长程连接(位置定义、零开销),后者消掉跨层重复的 KV 构建与存储(复用全注意力层的既有选择)。两者都要求架构里保留足够多的注意力头 / 全注意力层作为"锚"。
- **PISA 与 Elastic Attention 都承认"选择"本身要花钱**,于是一个把选择复杂度压到 $O(\log N)$(金字塔),一个把选择器压到 0.27M 参数并只训它。
- **Declarative Attention 把决定权完全交给模型自述**(零训练零样本,代价是多花解码步);**Random Attention 是这条谱系的边界反例**——既然不选也行,前几种方法省下的到底是哪部分钱就需要重新算账。
- **Prism Attention 与 HySparse2 / KSA V2 同属「复用」这一档,但复用的东西不一样**:HySparse2 复用全注意力层**已经算完的 KV 与选择索引**(共享即采信),KSA V2 复用模型**自己逐层算出的 Summary**,Prism 复用的则是一个**更宽的候选池**($\rho\kappa$ 个候选而非 top-$\kappa$ 判决)——决定可以被共享,但不能被信任,每层保留一次池内重打分、自选 top-$\kappa$ 的否决权。它与 Random Attention 的关系更有意思:后者证明「选择信号几乎不贡献精度」,那么 Prism 花在候选池与精修上的算力,理论收益上限正是「选择信号到底值多少分」——这两篇放在一起读,是这个档位接下来最值得做的一次对撞实验。
- **MSA2 与 [MFlashKV](../efficient-inference/mflashkv/) 共用同一组选块结果。** 前者解释为何目标层的索引器可以使用第 n−2 层的隐状态为第 n 层选块，后者展示 GPU 如何利用提前量异步读回 4 KiB 的 KV 页。

模型层与系统层的效率工作(架构与缓存压缩、量化与内核、服务系统)见 [efficient-inference/](../efficient-inference/);度量能力边界的工作见 [benchmarks/](../benchmarks/)。

返回[总索引](../README.md)。
