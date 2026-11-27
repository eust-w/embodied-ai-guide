# 具身智能 10 大方向 · 里程碑论文全景精讲（L2 奠基 → L4 前沿）

> **阅读建议**：不要按时间线盲目通读！先看 [L1 → L4 渐进式进阶总纲](progressive-curriculum.md) 确定你当前的层级，再按需切入下方 **10 大完整方向**。每篇论文只写最硬核的 **“解决什么痛点 → 核心范式突破 → 真实局限性”**。

![具身智能 10 大方向与里程碑论文演进图谱](../assets/embodied-paper-evolution.svg)

> **深度精读入口**：想跳过摘要直接啃透全部 10 大方向的奠基与前沿论文？进入 **[10 篇核心论文单篇硬核深挖](paper-deep-dives/README.md)**（Diffusion Policy/ACT · π0/π0.5 · FAST/RTC · V-JEPA 2/Cosmos · ASAP/HumanPlus · UMI/AgiBot World）。

---

## 方向一：模仿学习与连续动作生成基石（L2 必修）

| 论文 | 年份 | 核心突破 | 工程局限 / 演进动因 |
| :--- | :--- | :--- | :--- |
| **[Diffusion Policy](https://arxiv.org/abs/2303.04137)** | 2023 | 首次将条件扩散模型引入视觉运动策略，彻底解决单步回归的“多模态动作平均塌陷”问题 | 2D 视觉泛化偏弱、多步去噪推理耗时高 |
| **[ACT / ALOHA](https://arxiv.org/abs/2304.13705)** | 2023 | 提出 **Action Chunking with Transformers** + 低成本双臂遥操作套件，大幅缓解模仿学习误差复合放大 | 仅针对单任务低成本桌面双臂，缺乏跨任务语言泛化 |
| **[DP3 (3D Diffusion Policy)](https://arxiv.org/abs/2403.03954)** | 2024 | 用稀疏 3D 点云表征结合扩散策略，仅用 10–40 条示范即展现极强的空间与视角泛化 | 依赖外参相机标定与点云分割，移动人形部署受限 |
| **[iDP3 (Improved DP3)](https://arxiv.org/abs/2410.10803)** | 2024 | 去除相机标定与分割约束，用第一视角 3D 点云在全尺寸人形上实现单场景采集、跨真实场景泛化 | 纯视觉点云仍缺乏大规模语义常识与语言指令跟随 |
| **[Ambient Diffusion Policy](https://arxiv.org/abs/2606.12365)** | 2026 | 面向**次优/带噪遥操作数据**的模仿学习框架，打破“必须极高质量专家示范”的昂贵前提 | 前沿方向，在超大规模多本体数据集上的泛化仍待验证 |

---

## 方向二：VLA 视觉-语言-动作大模型演进（L2 → L3 核心主线）

| 论文 / 发布 | 年份 | 核心突破 | 工程局限 / 演进动因 |
| :--- | :--- | :--- | :--- |
| **[RT-2](https://arxiv.org/abs/2307.15818)** | 2023 | 正式确立 **VLA** 概念：将动作离散化为文本 Token 与互联网 VLM 共训，实现语义涌现迁移 | 离散分桶精度低、控制频率仅几 Hz，无法做高频灵巧操作 |
| **[Open X-Embodiment / RT-X](https://arxiv.org/abs/2310.08864)** | 2023 | 联合全球实验室汇聚跨本体大数据集，首次证明跨机器人形态预训练能带来正向迁移 | 原始数据质量与格式参差不齐，后续被 LeRobot 等新标准升级 |
| **[OpenVLA](https://arxiv.org/abs/2406.09246)** | 2024 | 首个具备高影响力的完全开源 7B VLA 模型，彻底引爆全球开源 VLA 生态 | 原始自回归逐 Token 解码速度极慢，难以高频真机部署 |
| **[π0](https://arxiv.org/html/2410.24164v1)** ([Blog](https://www.pi.website/blog/pi0)) | 2024 | 提出 **预训练 VLM + Flow Matching 连续动作专家**，确立现代高频连续灵巧操作 VLA 标杆 | 跨全新陌生家庭环境的开放世界泛化尚未打穿 |
| **[OpenVLA-OFT](https://arxiv.org/html/2502.19645v1)** ([项目页](https://openvla-oft.github.io/)) | 2025 | 通过并行解码、动作块与连续动作头改造，将开源 VLA 推理吞吐与微调成功率拉升一个量级 | 仍偏单任务/目标本体微调范式 |
| **[π0.5](https://arxiv.org/abs/2504.16054)** ([Blog](https://www.pi.website/blog/pi05)) & **[π0.7](https://www.pi.website/pi07)** | 2025–2026 | 异构共训（多本体 + 互联网图文 + 语义子任务预测）实现**陌生家庭开放世界泛化**；π0.7 探索可控性 | 高度依赖大规模真实遥操作与复杂异构数据配方 |
| **[Figure Helix / Helix 02](https://www.figure.ai/news/helix-02)** | 2025–2026 | 工业级异步双系统大小脑 VLA，从双机协同收纳推进到全身自主长程操作 | 完全闭源，硬件深度绑定 Figure 本体 |
| **[NVIDIA GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots)** & **[智元 GO-1](https://huggingface.co/agibot-world/GO-1)** | 2025–2026 | 开源生态两大工业级标杆：GR00T 融合 Cosmos Reason 推理，GO-1 基于 AgiBot World 车队真机数据 | 落地自家本体仍需精细动作空间对齐与闭环微调 |
| **[Gemini Robotics 2 / 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)** | 2026 | 将旗舰多模态大模型延伸至全身智能与工厂试点（奔驰产线 Apollo 2 96% 试点）与云端 ER 2 API | 核心权重闭源，面向生态伙伴与云端开放 |

---

## 方向三：世界模型、隐空间预测与物理仿真（L3 → L4）

| 论文 / 工作 | 年份 | 核心突破 | 工程局限 |
| :--- | :--- | :--- | :--- |
| **[DreamerV3](https://arxiv.org/abs/2301.04104)** | 2023 | 用统一超参在隐空间世界模型里做想象训练，跨百余个异构控制任务展现极强通用性 | 面向复杂开放世界视觉与灵巧操作的扩展仍受限 |
| **[V-JEPA 2](https://arxiv.org/abs/2506.09985)** & **[V-JEPA 2.1](https://arxiv.org/html/2603.14482v2)** | 2025–2026 | Meta 提出非像素重建的隐空间视频世界模型：100 万+小时无标注视频预训练 + 仅 **62 小时**机器人数据即实现零样本规划 | 2.1 强化稠密特征与导航速度，但复杂双手灵巧操作仍需与动作专家结合 |
| **[VLA-JEPA](https://arxiv.org/abs/2602.10098)** | 2026 | 将 JEPA 隐空间预测表征直接注入 VLA，打通“世界模型表征 + 动作生成” | 前沿融合架构，工程生态尚在快速演进期 |
| **[NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/)** | 2025–2026 | 面向物理 AI 的生成式世界基础模型（至 Cosmos 3 WAM），支撑[交互式神经仿真](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/)与海量合成数据生成 | 算力开销大，在线高频控制仍需与轻量化策略配合 |
| **[MuJoCo Playground](https://arxiv.org/html/2502.08844v1)** ([1.0](https://github.com/google-deepmind/mujoco_playground/discussions/383)) | 2025–2026 | DeepMind 开源轻量级 GPU 并行仿真与 Sim2Real 工作流（2026.11 演进至 PyTorch + MuJoCo Warp） | 视觉光追画质不如 Isaac Sim，强项在极速物理与运控训练 |

---

## 方向四：全身强化学习运控、Real2Sim2Real 与自博弈（L3 → L4）

| 论文 / 工作 | 年份 | 核心突破 | 工程局限 |
| :--- | :--- | :--- | :--- |
| **[HumanPlus](https://arxiv.org/abs/2406.10454)** | 2024 | 用 40 小时人类动作数据在仿真中训出全身低层策略，实现单目相机实时全身影子模仿（Shadowing） | 复杂接触力操作仍需额外上肢示范微调 |
| **[ASAP](https://arxiv.org/abs/2502.01143)** | 2025 | 提出 **Aligning Simulation and Real-World Physics**：用真机回流数据训残差动作模型补偿动力学误差，在 Unitree G1 上实现超高动态全身动作 | 需真机迭代采集残差数据，对不同硬件需重新对齐 |
| **[Skild Physical Self-Play & S1](https://www.skild.ai/blogs/physical-self-play)** | 2026 | 大规模仿真自博弈 + 单视频上下文学习，突破跨形态泛化与遥操作数据瓶颈 | 闭源路线，核心自博弈环境与奖励工程细节未公开 |

---

## 方向五：空间智能、3D 值图与关键点约束（L2 → L3）

| 论文 | 年份 | 核心突破 | 工程局限 |
| :--- | :--- | :--- | :--- |
| **[SayCan](https://arxiv.org/pdf/2204.01691)** | 2022 | 用底层技能的可行性价值函数（Affordance）约束 LLM 规划，首次解决“大模型胡乱下达物理不可执行指令”难题 | 受限于预定义技能库，无法端到端学习新灵巧动作 |
| **[VoxPoser](https://arxiv.org/abs/2307.05973)** | 2023 | 让 LLM + VLM 零样本合成 3D 空间代价/价值图，直接规划出避障与抓取轨迹 | 面对软体、动态物体和精密力控时，纯 3D 几何路径规划失效 |
| **[ReKep](https://arxiv.org/abs/2409.01652)** | 2024 | 将操作任务表达为“关系关键点（Relational Keypoints）时空约束”，实现无需训练的复杂多步操作 | 依赖上游关键点跟踪器精度，遮挡严重时易丢失约束 |

---

## 方向六：低成本真机数采与大规模数据集（L2 → L3）

- **[Mobile ALOHA](https://arxiv.org/abs/2401.02117)**（2024）：低成本全身移动双臂遥操作范式，配合静态 ALOHA 数据共训即可学出炒菜、擦红酒等高难家务。
- **[UMI (Universal Manipulation Interface)](https://arxiv.org/abs/2402.10329)**（2024）：手持便携夹爪实现“无真机野外数采”，被工业界广泛借鉴（如自变量 QUANXTA Zero）。
- **[AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md)**（2025）：开源车队级、高质控人形操作大数据集，确立真机数据工程新标杆。

---

## 方向七：动作分词、推理加速与异步实时部署（L3 → L4）

- **[FAST](https://arxiv.org/abs/2501.09747)**（2025）：基于离散余弦变换（DCT）压缩高频连续动作，让自回归 VLA 首次搞定高难灵巧任务且**训练速度提升 5 倍**（但自回归解码推理较慢，单 Chunk 约 750ms）。
- **[OAT (Ordered Action Tokenization)](https://arxiv.org/html/2602.04215v1)**（2026.02）：改进动作分词的完备可解码性，解决任意 Token 序列解码非法动作块的问题。
- **[Real-Time Chunking (RTC)](https://arxiv.org/html/2506.07339v1)**（2025.06）→ **[FASTER](https://arxiv.org/html/2603.19199v1)**（2026.03）& **[FutureRTC](https://arxiv.org/html/2607.24008v1)**（2026.07）：彻底攻克大参数 VLA 异步执行的块间跳变与延迟墙，是真机部署必读三部曲。

---

## 方向八：灵巧手操作与视触觉感知（L3 → L4）

- **[GelSight360](https://arxiv.org/html/2304.04268v1)**（2023）& **[GelSight FlexiRay](https://arxiv.org/html/2411.18979v1)**（2024）& **[Digit 360](https://www.gelsight.com/gelsight-and-meta-ai-introduce-digit-360-tactile-sensor/)**：推动视触觉从平面走向全向指尖与柔性体表面感知。
- **[Learning to Seek and Manipulate with Tactile Dexterity](https://arxiv.org/html/2401.12496v2)**（2024）：证明多指灵巧手结合触觉反馈可完成无视觉依赖的“盲操”手内操作。

---

## 方向九：长程具身记忆（L4 无人区）

- **[Multi-Scale Embodied Memory for VLAs](https://www.pi.website/download/Mem.pdf)**（Physical Intelligence）：把短期高频视觉窗口与长期压缩语义/视觉记忆融合，攻克 VLA 跨分钟级任务的“短视遗忘与死循环”死穴。

---

## 方向十：具身导航（VLN）与足式移动操作（L3 → L4）

- **[NaVILA](https://arxiv.org/abs/2412.04453)**（2024–2025）：将 VLA 与足式机器人运动控制（Locomotion）统一在双层框架中，使四足/人形机器人能直接听懂自然语言指令在复杂室内外地形中完成长程导航。
