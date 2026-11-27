# 01. Diffusion Policy & ACT 深挖：终结单步 MSE 模仿学习时代

- **原论文**：[Diffusion Policy (arXiv:2303.04137)](https://arxiv.org/abs/2303.04137) ｜ [ACT / ALOHA (arXiv:2304.13705)](https://arxiv.org/abs/2304.13705)
- **所属层级**：L2 必读基石

## 1. 前人卡死在哪？
2023 年之前，视觉模仿学习（Behavior Cloning）一直被两个死穴折磨：
- **多峰分布均值塌陷（Multi-modal Collapse）**：绕过桌上的障碍物，向左绕和向右绕都是对的。用传统 MSE 回归训练神经网络，模型会学出两者的平均轨迹——**笔直撞进障碍物正中间**。
- **误差复合放大（Compounding Error）**：单步预测每一步偏 1 毫米，50 步之后机器人进入从未见过的 OOD 状态，动作瞬间发散。

## 2. 两篇论文的核心破局机制
- **Diffusion Policy（条件扩散策略）**：不直接回归动作，而是把策略建模为**条件去噪过程**（从高斯噪声出发，以当前视觉观测为条件迭代去噪出一段动作序列）。扩散模型天然能精准表达复杂的多峰概率分布，想走左边就完整走左边，绝不取平均。
- **ACT（Action Chunking with Transformers）**：提出**动作块（Action Chunking）**与 **Temporal Ensembling（时间集成）**——一次预测未来 $k$ 步完整动作块（把任务有效视界缩短 $k$ 倍，大幅压制误差累积），并用 CVAE 捕捉人类示范的多样性，同时推出低成本双臂遥操作硬件 **ALOHA**。

## 3. 工程复现的隐藏代价与坑点
- **Diffusion Policy 的推理开销**：标准 DDPM 去噪步数多，早期真机跑高频控制吃力（后来普遍改用 DDIM 少步采样或 Flow Matching 提速）。
- **Temporal Ensembling 的“柔顺但迟钝”权衡**：把多个历史 Chunk 加权平均虽然很平滑，但在需要快速避障或突发接触修正时响应会变慢。
- **2D 视觉局限**：两篇原版都用 2D RGB 视觉，换视角或换背景容易掉点——这直接催生了后续的 [DP3 (3D Diffusion Policy)](https://arxiv.org/abs/2403.03954) 与 [iDP3](https://arxiv.org/abs/2410.10803)。
