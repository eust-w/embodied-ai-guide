# 必读论文精讲（按演进脉络 · 买手级精选）

> **买手原则**：拒绝 500 篇论文的大杂烩。本清单按 **4 条技术主线** 精选真正改变工程范式的里程碑论文，每篇只讲清楚：**解决什么痛点 → 核心架构创新 → 真实局限性**。

---

## 脉络一：VLA 架构与高频实时部署

| 论文 / 工作 | 机构 & 时间 | 核心突破 | 一线工程局限 |
| :--- | :--- | :--- | :--- |
| **[π0: Vision-Language-Action Flow Model](https://arxiv.org/html/2410.24164v1)** ([Blog](https://www.pi.website/blog/pi0)) | Physical Intelligence (2024.10) | 将预训练 VLM 与 Flow Matching 连续动作专家结合，确立现代高频连续动作 VLA 标杆 | 跨全新家庭环境的开放世界泛化能力仍受限于训练分布 |
| **[π0.5: Open-World Generalization](https://arxiv.org/abs/2504.16054)** ([Blog](https://www.pi.website/blog/pi05)) | Physical Intelligence (2025.04) | 异构数据共训（多本体遥操作 + 高层语义子任务 + 互联网图文），实现陌生家庭长程任务泛化 | 对高度精细的柔性接触与高失败率边缘状态仍需纠错机制 |
| **[OpenVLA-OFT](https://arxiv.org/html/2502.19645v1)** ([项目页](https://openvla-oft.github.io/)) | Stanford 等 (2025.02) | 通过并行解码、动作块（Action Chunking）与连续动作头优化，大幅拉高开源 VLA 推理速度与真机成功率 | 仍主要针对单任务/微调场景，跨本体预训练规模不及巨头闭源版 |
| **[Real-Time Chunking (RTC)](https://arxiv.org/html/2506.07339v1)** ([Blog](https://www.pi.website/research/real_time_chunking)) | Physical Intelligence (2025.06) | 异步推理时把“正在执行的已承诺动作前缀”作为条件约束，彻底解决大参数 VLA 块间跳变抖动 | 延迟极端恶化时仍受限于前缀覆盖窗口；2026 衍生出 [FutureRTC](https://arxiv.org/html/2607.24008v1) 与 [FASTER](https://arxiv.org/html/2603.19199v1) |

---

## 脉络二：世界模型、合成数据与仿真自博弈

| 论文 / 工作 | 机构 & 时间 | 核心突破 | 一线工程局限 |
| :--- | :--- | :--- | :--- |
| **[NVIDIA Cosmos & Isaac GR00T N1 系列](https://www.nvidia.com/en-us/ai/cosmos/)** ([N1.6 发布](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots)) | NVIDIA (2025–2026) | 提出 Cosmos 世界基础模型（WAM）+ GR00T 开源推理 VLA + 交互式神经仿真全栈闭环（[Cosmos 交互仿真](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/)） | 训练与部署对高端 NVIDIA GPU 生态强绑定 |
| **[Skild S1 & Physical Self-Play](https://www.skild.ai/blogs/physical-self-play)** ([S1 博客](https://skild.ai/blogs/s1)) | Skild AI (2026.09) | 借助仿真自博弈与单视频上下文学习（In-Context Learning），打破纯遥操作数据瓶颈并实现跨形态泛化 | 关键训练管线与权重闭源，社区难以直接复现 |
| **[MuJoCo Playground](https://arxiv.org/html/2502.08844v1)** ([GitHub](https://github.com/google-deepmind/mujoco_playground)) | Google DeepMind (2025–2026) | 开源轻量级 GPU 并行仿真与 Sim2Real 工作流（2026.11 演进至 [Playground 1.0 + MuJoCo Warp](https://github.com/google-deepmind/mujoco_playground/discussions/383)） | 渲染级光追画质弱于 Isaac Sim，偏向高吞吐物理与控制训练 |

---

## 脉络三：低成本真机数采与多尺度具身记忆

| 论文 / 工作 | 机构 & 时间 | 核心突破 | 一线工程局限 |
| :--- | :--- | :--- | :--- |
| **[UMI: Universal Manipulation Interface](https://arxiv.org/abs/2402.10329)** ([项目页](https://umi-gripper.github.io/)) | Stanford / Columbia (2024) | 手持便携夹爪实现“无真机野外数采”，极大压低真实场景数据采集成本 | 依赖高精度视觉里程计追踪，无法直接采集全身动力学与复杂灵巧手力矩 |
| **[Multi-Scale Embodied Memory for VLAs](https://www.pi.website/download/Mem.pdf)** | Physical Intelligence | 针对 VLA 短视遗忘问题，引入多尺度时间记忆机制支撑分钟级长程任务 | 记忆压缩与检索延迟在大规模真机实时闭环中仍需精调 |

---

## 脉络四：视触觉与灵巧手操作

- **[GelSight360](https://arxiv.org/html/2304.04268v1)** 与 **[GelSight FlexiRay](https://arxiv.org/html/2411.18979v1)**：理解相机式视触觉如何从平面走向全向指尖与柔性体表面，为多指灵巧手补齐“盲操”所需的接触几何与滑移感知。
