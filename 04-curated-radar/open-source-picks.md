# 开源框架与数据集点评（附避坑指南）

> **买手原则**：只推 2026 年仍在一线高频维护、有真实社区生态的项目，并直言它们的上手坑点。

| 项目 | 定位 | 推荐理由 | 一线避坑指南 |
| :--- | :--- | :--- | :--- |
| **[Hugging Face LeRobot](https://github.com/huggingface/lerobot)** | 端到端机器人学习库 + 数据集标准 | 事实上的社区数据格式标准（Parquet + MP4），已打通 [Isaac Lab-Arena](https://huggingface.co/docs/lerobot/envhub_isaaclab_arena) 与低成本硬件 | 数据集版本（v2/v3）迭代快，微调第三方模型前务必先核对特征字段与归一化配置 |
| **[Physical Intelligence OpenPI](https://github.com/Physical-Intelligence/openpi)** | 开源 VLA 标杆（π0 / π0-FAST / π0.5） | 工业级高质量 VLA 代码与权重，学习现代 Action Expert 实现的最佳教材 | 显存与算力门槛高于轻量策略，直接套用到差异过大的自定义本体前需做好动作空间对齐 |
| **[NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab)** | GPU 并行物理仿真与强化学习框架 | 运动控制与大规模合成数据的行业首选，支持 [LeRobot 评测集成](https://huggingface.co/blog/nvidia/generalist-robotpolicy-eval-isaaclab-arena-lerobot) | 环境依赖重（驱动/Isaac Sim 版本强绑定），切忌在没有固定版本 tag 的情况下盲目拉 main 分支 |
| **[AgiBot World / GO-1](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md)** | 超大规模真机人形操作数据集 + 开源基座模型 | 极少数公开的真机车队级高质量双臂/人形操作数据（[HF 数据集](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha)，[GO-1 权重](https://huggingface.co/agibot-world/GO-1)） | 原始数据体量极大，建议先拉取子集并转为 LeRobot 格式跑通小规模实验再全量下载 |
