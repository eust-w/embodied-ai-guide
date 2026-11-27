# 01. 数据基建：视频 / 点云 / 触觉多模态清洗与流转

> **核心命题**：在具身智能时代，**Data Pipeline 就是新的 Compiler**。大多数模型在真机上“抽搐、抓偏、原地发呆”，80% 的根因不在模型结构，而在数据采集同步、坐标系标定与清洗管线里的隐蔽 Bug。

## 一、端到端具身数据流转架构

![具身四层数据金字塔与标准化流水线](../assets/data-pyramid-pipeline.svg)

```mermaid
flowchart LR
    subgraph Collect["1. 多源异构采集层"]
        A1["多目 RGB / 深度相机 (30-60Hz)"]
        A2["本体关节角 / 速度 / 力矩 (100-500Hz)"]
        A3["视触觉 / 六维力传感器 (60-1000Hz)"]
    end

    subgraph Sync["2. 同步与质控层"]
        B1["硬件级时间同步<br/>PTP / 硬件触发 / 帧级重采样"]
        B2["自动化清洗与切分<br/>去静止帧 / 异常力矩剔除 / 成功失败打标"]
    end

    subgraph Store["3. 标准化存储与训练流"]
        C1["LeRobotDataset 格式<br/>Parquet (状态/动作) + MP4 (多视角视频)"]
        C2["跨本体归一化与混合采样<br/>Action Space 对齐 + Web/Sim/Real 配比"]
    end

    Collect --> Sync --> Store
```

## 二、一线数据基建的 4 个隐形杀手

### 1. 时间戳错位（Temporal Misalignment）
- **现象**：相机图像经过 USB/GMSL 传输、ISP 编码和缓存队列，实际到达主机时往往滞后于关节编码器 30ms–100ms。
- **后果**：模型学到的其实是“过去的画面 → 现在的动作”，真机部署时一旦控制频率拉高，机械臂就会出现明显的相位滞后与高频振荡。
- **解法**：相机与控制主机必须采用硬件触发或 PTP 时钟同步，并在落盘前标定端到端管线延迟（Camera-to-Action Latency）。

### 2. 无效静止帧与“拖沓遥操作”（Idle Frames）
- **现象**：人类操作员遥操作时经常停顿思考 1–2 秒，导致数据集中 20%–35% 的帧是“画面没动、动作增量接近 0”。
- **后果**：策略模型学会了“随时原地发呆”，在真机推理时极易陷入死锁状态。
- **解法**：基于关节速度阈值自动裁剪静止段，并对低质量轨迹（反复重试、剧烈抖动）做自动打分过滤。

### 3. 数据格式碎片化与 [LeRobotDataset](https://github.com/huggingface/lerobot) 事实标准
早期每个实验室都用自己的 HDF5 / ROSBag / Pickle 格式，换一个模型就要重写整套 DataLoader。2025–2026 年，Hugging Face 推出的 **LeRobotDataset（Parquet 存高频状态/动作 + MP4 存多目压缩视频）** 已成为开源界与头部数据集（如 [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md) 提供的 HDF5 转 LeRobot 工具，以及 [NVIDIA Isaac GR00T](https://github.com/isaac-sim/IsaacLab/issues/5561) 的 LeRobot 格式兼容）的通用交换底座。

### 4. 跨本体归一化（Cross-Embodiment Normalization）
不同机器人的关节限位、末端坐标系（绝对位姿 vs 相对增量 Delta Pose）、夹爪开合范围完全不同。直接混训会导致梯度互相打架，必须在数据加载层统一为标准分位数归一化（如 1%–99% Quantile Normalization）并显式编码本体掩码（Embodiment Mask）。
