# 2026 具身智能前沿月报与年度脉络复盘

> **追踪原则**：过滤纯概念渲染和公关通稿，只记录真正改变模型范式、开源基建、硬件量产与资本格局的实质性节点。

## 2026 年度三大核心风向判断
1. **模型路线合流**：从“VLA vs 世界模型”的口水战，收敛为 **“离线世界模型 / 仿真自博弈造经验 + 在线 VLA / 小脑毫秒级执行”** 的分层协作（代表：NVIDIA Cosmos 3 + GR00T N1.6、Skild S1、自变量 WALL-B）。
2. **数据格式统一**：[LeRobotDataset（Parquet + MP4）](https://github.com/huggingface/lerobot) 成为社区与工业界（NVIDIA Isaac Lab-Arena、AgiBot World）的通用交换底座。
3. **产业进入“交付与资本化大考”**：从宇树科创板上市到电动 Atlas 产线启动、Optimus Gen 3 试产线亮相，2026 年的关键词从“能不能动”彻底转向 **“成本、良率、连续运行 MTBF 与真实复购”**。

---

## 2026 年核心里程碑时间线

| 时间 | 事件与主角 | 为什么重要（硬核解读） | 权威来源 |
| :--- | :--- | :--- | :--- |
| **2026-11** | **Gemini Robotics 2.5**、**NVIDIA Cosmos 交互式仿真** & **MuJoCo Playground 1.0** | DeepMind 发布最新物理智能模型 2.5；世界模型迈向可交互神经仿真工程化 | [DeepMind 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) ｜ [NVIDIA Cosmos](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/) ｜ [MuJoCo 1.0](https://github.com/google-deepmind/mujoco_playground/discussions/383) |
| **2026-09** | **Agility 发布 Digit 5** & **Skild AI S1 / Physical Self-Play** | Digit 突破 6.5 万小时真机运行并推合作安全版 Digit 5；Skild 验证单视频学习与物理自博弈 | [Digit 5](https://www.agilityrobotics.com/content/agility-unveils-digit-5-humanoid-robot-built-for-cooperatively-safe-work-at-scale) ｜ [Skild Self-Play](https://www.skild.ai/blogs/physical-self-play) |
| **2026-08** | **宇树科创板上市**、**银河通用×宇树 Galbot ET1** & **千寻 Spirit v1.6 登顶 RoboArena** | 宇树 2025 营收 17.08 亿率先上市；国产 VLA 登顶北美真实评测基准 | [凤凰财经](https://finance.ifeng.com/c/8yMt3eNPJ6h) ｜ [Galbot ET1](https://kuku.baidu.com/landing/tscp_doc/fbd78a2997c8e75bba79b1278808b246) ｜ [Spirit v1.6](https://www.spirit-ai.com/news/34) |
| **2026-05** | **逐际动力发布 LimX Luna**（继 4 月开源 **FluxVLA Engine**、2 月 2 亿美元 B 轮） | 国产主机厂开始输出系统级 VLA 工程底座与商业化交互整机 | [LimX 官方里程碑](https://limxdynamics.com/about) |
| **2026-04** | **Physical Intelligence 发布 π0.7** & **1X 落成 NEO Factory** | 纯软件 VLA 巨头探索可控性与涌现能力；1X 加码美国本土 C 端人形量产工厂 | [π0.7](https://www.pi.website/pi07) ｜ [NEO Factory](https://www.1x.tech/discover/neo-factory) |
| **2026-01** | **开年大爆发**：Figure **Helix 02**、电动 **Atlas 量产版**、NVIDIA **GR00T N1.6**、**Optimus Gen 3 试产线**、Skild C 轮 | 全球头部玩家在同一月份集体交出“全身自主 + 量产试产线 + 开源推理 VLA”答卷 | [Helix 02](https://www.figure.ai/news/helix-02) ｜ [Atlas](https://bostondynamics.com/blog/boston-dynamics-unveils-new-atlas-robot-to-revolutionize-industry/) ｜ [GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots) |
