# PD Next

[中文精读](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/pd-next/) · [English guide](https://qqtang-code.github.io/Paper-Reading-Collection/efficient-inference/pd-next/en.html) · [arXiv v1](https://arxiv.org/abs/2612.26609v1) · [高效推理与部署](../)

Hao Yin, Yichen Wang, Hanrui Zhang, Fangyong Jin, Junping Zhao · Rank Computing

两组注意力卡分开运行，四张专家卡同时贡献计算和 KV 存储。对照同并发和各自峰值，理解长会话吞吐的提升与远程访问的代价。

两种语言均内嵌 300 DPI 原图并链接原文对应页，含 21 图、9 表及算法 1。[原创瓶颈对照图](figs/limits.svg) 根据原文图 5–7、表 3 和表 7 整理，版式参考躺在废墟里的 lieflat-charts Type Colonnade。
