# 01. 数据基建：视频 / 点云 / 触觉多模态清洗与流转

> **核心命题**：在具身智能时代，**Data Pipeline 就是新的 Compiler**。脏数据进，抖动与撞机出。

```mermaid
flowchart LR
    C["多源采集<br/>多目RGB / 深度 / 关节 / 触觉"] --> S["硬件时间同步与对齐<br/>PTP / 帧级时间戳"]
    S --> Q["自动化质检与清洗<br/>去静止帧 / 异常力矩过滤 / 失败切分"]
    Q --> F["标准化存储格式<br/>LeRobotDataset (Parquet + MP4)"]
    F --> T["分布式训练流式加载<br/>跨本体归一化与重采样"]
```

## 本章撰写大纲
1. **多模态时间对齐陷阱**：相机曝光延迟与高频关节编码器不同步，如何直接毁掉策略收敛？
2. **数据集格式之战的终结者**：为什么 [LeRobotDataset（Parquet + MP4）](https://github.com/huggingface/lerobot) 正成为社区与工业界（如 [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md) 与 [NVIDIA GR00T](https://github.com/isaac-sim/IsaacLab/issues/5561)）的事实交换标准？
3. **质量 > 数量**：如何定义并自动过滤“低质量遥操作轨迹”？
