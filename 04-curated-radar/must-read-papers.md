# 必读论文精讲（按演进脉络）

> **买手原则**：只收录真正改变工程范式的里程碑论文，按“为什么读它 → 核心突破 → 局限性”呈现。

## 脉络一：VLA 架构与开放世界泛化
1. **π0: A Vision-Language-Action Flow Model for General Robot Control**（Physical Intelligence, 2024.10）
   - **链接**：[arXiv](https://arxiv.org/html/2410.24164v1) ｜ [官方博客](https://www.pi.website/blog/pi0)
   - **为什么必读**：确立了“预训练 VLM + Flow Matching 连续动作专家”的现代 VLA 主流范式，解决了高频灵巧动作的平滑生成问题。
2. **π0.5: A Vision-Language-Action Model with Open-World Generalization**（Physical Intelligence, 2025.04）
   - **链接**：[arXiv](https://arxiv.org/abs/2504.16054) ｜ [官方博客](https://www.pi.website/blog/pi05)
   - **为什么必读**：系统性回答了“VLA 如何在未见过的真实家庭泛化”——核心答案是异构数据共训（多本体 + 互联网数据 + 语义子任务预测）。
3. **Multi-Scale Embodied Memory for Vision-Language-Action Models**（Physical Intelligence）
   - **链接**：[PDF](https://www.pi.website/download/Mem.pdf)
   - **为什么必读**：直击 VLA“短视、记不住刚才做过什么”的长程任务死穴。

## 脉络二：世界模型与跨本体通用大脑
4. **NVIDIA Cosmos & Isaac GR00T N1 系列技术路线**（2025–2026）
   - **链接**：[NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/) ｜ [GR00T N1.6 发布](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots)
   - **为什么必读**：看懂“世界基础模型（WAM）+ 开源推理 VLA + 物理仿真合成数据”的工业级全栈拼图。
5. **Skild Brain & S1 / Physical Self-Play**（Skild AI, 2025–2026）
   - **链接**：[Skild Brain](https://www.skild.ai/blogs/building-the-general-purpose-robotic-brain) ｜ [S1 In-Context Learning](https://skild.ai/blogs/s1) ｜ [Physical Self-Play](https://www.skild.ai/blogs/physical-self-play)
   - **为什么必读**：理解如何跳出纯遥操作陷阱，用大规模仿真自博弈实现跨形态与单视频上下文学习。
