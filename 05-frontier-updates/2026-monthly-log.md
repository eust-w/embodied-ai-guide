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
| **2026-11** | **NVIDIA Cosmos 交互式神经仿真** & **MuJoCo Playground 1.0** | 世界模型正式走向可交互仿真工程化；DeepMind 推出面向真机闭环的 MuJoCo Playground 1.0 + Warp 后端 | [NVIDIA Blog](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/) ｜ [MuJoCo Discussion](https://github.com/google-deepmind/mujoco_playground/discussions/383) |
| **2026-09** | **Skild AI 发布 S1 与 Physical Self-Play** | 单视频上下文学习 + 大规模物理自博弈，验证跳出纯人力遥操作瓶颈的新路径 | [Skild Self-Play](https://www.skild.ai/blogs/physical-self-play) ｜ [NVIDIA Blog](https://blogs.nvidia.com/blog/skild-ai-s1-physical-ai/) |
| **2026-08** | **宇树科技登陆科创板** & **银河通用×宇树推出双足 Galbot ET1** | 宇树 2025 营收 17.08 亿率先上市；强本体与强大脑生态结盟在 WRC 亮相 | [凤凰财经](https://finance.ifeng.com/c/8yMt3eNPJ6h) ｜ [Galbot ET1](https://kuku.baidu.com/landing/tscp_doc/fbd78a2997c8e75bba79b1278808b246) |
| **2026-05** | **逐际动力发布 LimX Luna**（继 4 月开源 **FluxVLA Engine**、2 月 2 亿美元 B 轮） | 国产主机厂开始输出系统级 VLA 工程底座与商业化交互整机 | [LimX 官方里程碑](https://limxdynamics.com/about) |
| **2026-04** | **Physical Intelligence 发布 π0.7** & **1X 落成 NEO Factory** | 纯软件 VLA 巨头探索可控性与涌现能力；1X 加码美国本土 C 端人形量产工厂 | [π0.7](https://www.pi.website/pi07) ｜ [NEO Factory](https://www.1x.tech/discover/neo-factory) |
| **2026-01** | **开年大爆发**：Figure **Helix 02**、电动 **Atlas 量产版**、NVIDIA **GR00T N1.6**、**Optimus Gen 3 试产线**、Skild C 轮 | 全球头部玩家在同一月份集体交出“全身自主 + 量产试产线 + 开源推理 VLA”答卷 | [Helix 02](https://www.figure.ai/news/helix-02) ｜ [Atlas](https://bostondynamics.com/blog/boston-dynamics-unveils-new-atlas-robot-to-revolutionize-industry/) ｜ [GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots) |
