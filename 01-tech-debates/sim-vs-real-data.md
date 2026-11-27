# 路线之争 #2：仿真合成数据 vs 真机遥操作

> **状态**：核心骨架已定稿，待补充真机采集成本测算与域随机化实战案例。

## 核心分歧一览

| 维度 | 真机遥操作（Real-World Teleop） | 仿真合成数据（Sim / Synthetic Data） |
| :--- | :--- | :--- |
| **物理保真度** | 100% 真实（天然包含形变、摩擦、光照噪声） | 存在 Sim2Real Gap（柔性体、液态、精密接触难建模） |
| **规模化边际成本** | 线性增长（人力 + 硬件折旧 + 场地维护） | 接近对数级下降（GPU 算力并行扩展） |
| **数据多样性** | 受限于真实场景搭建速度 | 可通过域随机化与 [NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/) 批量扩增 |
| **代表实践** | [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md)、[Physical Intelligence](https://www.pi.website/blog/pi05) | [NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab)、[Skild AI](https://blogs.nvidia.com/blog/skild-ai-s1-physical-ai/) |

## 待深化章节大纲
1. **数据金字塔模型**：互联网视频（L0）→ 仿真合成轨迹（L1）→ 真机遥操作（L2）→ 真机自主纠错回流（L3）的配比权衡。
2. **真机遥操作数据工厂的隐形坑**：操作员动作风格不一致、延迟抖动、无效空闲帧清洗。
3. **Sim2Real 在哪些任务上已经过关，在哪些任务上仍在撞墙？**
