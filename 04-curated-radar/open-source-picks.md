# 开源框架与数据集点评（附一线避坑指南）

> **买手原则**：只收录 2026 年仍在一线高频迭代、真正能帮你省掉半年造轮子时间的开源项目，并把最容易踩坑的地方写在明面上。

## 一、选型速查矩阵

| 项目 | 类别 | 一句话推荐理由 | 一线实测避坑指南 |
| :--- | :--- | :--- | :--- |
| **[Hugging Face LeRobot](https://github.com/huggingface/lerobot)** | 端到端学习库 + 数据标准 | 社区事实标准数据集格式（Parquet + MP4），已打通 [Isaac Lab-Arena](https://huggingface.co/docs/lerobot/envhub_isaaclab_arena) 与低成本硬件 | 数据格式 v2/v3 字段与统计量演进快，接入第三方 VLA 前务必先跑通单条样本的归一化对齐校验 |
| **[Physical Intelligence OpenPI](https://github.com/Physical-Intelligence/openpi)** | 开源 VLA 标杆 | 含 π0、π0-FAST、π0.5 工业级实现与权重，拆解现代 Flow Matching Action Expert 的最佳范本 | 显存需求高；迁移到自定义机械臂时，极易因坐标系定义（增量 vs 绝对位姿）不一致导致撞机 |
| **[NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab)** | GPU 物理仿真 + RL 框架 | 结合 [Isaac Sim](https://developer.nvidia.com/isaac/sim) RTX 渲染与 [GR00T-Mimic](https://build.nvidia.com/nvidia/isaac-gr00t-synthetic-manipulation/blueprintcard) 合成数据管线，工业界首选 | 驱动/Isaac Sim 版本强耦合，务必锁死 release tag 与容器镜像，切忌在生产环境直接跟 main 分支 |
| **[MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground)** + **[MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp)** | 轻量级高吞吐物理仿真 | 2026 年演进至 Playground 1.0，支持 PyTorch/Warp 后端与 [Sim-to-Real 工作流](https://github.com/google-deepmind/mujoco_playground/discussions/383)，上手比 Isaac 轻得多 | 视觉逼真度不如光追引擎，若做强视觉依赖的 VLA 渲染微调需配合其他渲染器 |
| **[AgiBot World / GO-1](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md)** | 车队级真机数据集 + 开源模型 | 极少数公开的大规模质控双臂/人形真机数据集（[HF](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha)）与开源权重（[GO-1](https://huggingface.co/agibot-world/GO-1)） | 全量数据体量极大，建议先下载子集并转换 LeRobot 格式跑通小规模基线再全量拉取 |
| **[OpenVLA-OFT](https://openvla-oft.github.io/)** | 高速微调开源 VLA | 针对传统自回归 VLA 太慢的痛点提供现成并行解码与动作块改造方案 | 预训练基座仍以单臂/桌面数据为主，复杂双臂全身协同需补充大量目标本体数据 |
| **[MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)** | 高质量机器人模型资产库 | DeepMind 维护的权威机器人 URDF/MJCF 模型集合，避免自己手写错惯量参数 | 并非所有机型都已完成 GPU 后端（MJX/Warp）碰撞体优化，训练前需检查接触网格简化 |

## 二、给不同预算团队的开源组合配方

- **个人开发者 / 学生（单卡 4090 / 预算 < 1 万元）**：`LeRobot` + `MuJoCo Playground` + 低成本开源桌面主从臂（SO-ARM）。
- **初创团队（多卡 A100/H100 / 追求真机交付）**：`Isaac Lab + Cosmos 合成扩增` + `OpenPI / GO-1 微调` + `UMI / 车队遥操作` + `RTC 异步部署层`。
