# 04. V-JEPA 2 & NVIDIA Cosmos 深挖：隐空间预测 vs 生成式世界模型

- **原论文与平台**：[V-JEPA 2 (arXiv:2506.09985)](https://arxiv.org/abs/2506.09985) ｜ [V-JEPA 2.1 (arXiv:2603.14482)](https://arxiv.org/html/2603.14482v2) ｜ [NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/)
- **所属层级**：L4 世界模型前沿

## 1. 两种世界模型的底层分歧
同样叫“世界模型”，2025–2026 年分化出两条截然不同的技术路线：
- **像素生成派（以 NVIDIA Cosmos 为代表）**：给定当前画面和动作，直接生成未来的高清视频像素。**优势**：人类肉眼可检查，天然适合作为**合成数据工厂**和**交互式神经仿真器**（[Cosmos Interactive Sim](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/)）；**代价**：把大量参数浪费在预测无关背景像素（如树叶晃动、墙面纹理）上，推理极重。
- **隐空间预测派（以 Meta V-JEPA 2 为代表）**：彻底放弃像素重建，只在高维抽象特征空间里预测被遮挡的未来状态。

## 2. V-JEPA 2 最震撼的工程数字
- **预训练**：用超过 **100 万小时**无动作标注的互联网视频训出 10 亿参数视频编码器，捕获极强的运动与物理常识。
- **后训练零样本规划（V-JEPA 2-AC）**：仅用不到 **62 小时**来自 DROID 数据集的无标签机器人交互视频微调动作条件预测头，就能在**两个全新陌生实验室的 Franka 机械臂上零样本完成抓取与放置规划**（无需采集目标实验室数据，也无需任务奖励）。
- **2026 演进**：[V-JEPA 2.1](https://arxiv.org/html/2603.14482v2) 进一步解锁稠密几何特征并将导航规划提速 10 倍，[VLA-JEPA](https://arxiv.org/abs/2602.10098) 开始将其直接与 VLA 动作生成融合。

## 3. 工程选型结论
- 想批量扩增训练数据、搭建逼真评测环境 → 用 **Cosmos 类生成式世界模型**；
- 想做轻量快速的物理先验表征、低样本零样本规划 → 紧盯 **V-JEPA 2 / VLA-JEPA 隐空间预测路线**。
