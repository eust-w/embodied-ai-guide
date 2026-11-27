# 01. 软件 / 后端 / Infra 工程师实战手册：Embodied Data Infra 与低延迟部署

> **专属定位**：不讲刚体动力学推导，不讲 Transformer 数学公式。只解决软件与 Infra 工程师进入具身团队后，**前 90 天最容易立大功的 3 个硬核工程战场**。

## 一、战场 1：构建高吞吐多模态数据管线（Embodied Data Infra）

具身团队的数据规模很快会突破几十 TB 到 PB 级（多目 30–60Hz RGB 视频 + 500Hz 关节状态 + 触觉）。你的核心任务是把“手工作坊拷硬盘”改造成工业级数据流水线：

- **落盘格式标准化**：全面向 [LeRobotDataset（Parquet + MP4）](https://github.com/huggingface/lerobot) 靠拢——Parquet 负责高效列式扫描与统计归一化，MP4（合理 GOP 间隔，便于随机帧寻址）负责压缩多视角视频。
- **必建 4 道自动化入库质检门禁（CI for Data）**：
  1. **帧率与丢帧检测**：自动拦截掉帧率 > 2% 或相机时间戳跳跃的 episode；
  2. **视觉-关节相位对齐校验**：检查相机曝光时间戳与关节编码器时间戳偏移是否超过阈值（通常需压在 < 15ms）；
  3. **静止帧自动裁剪**：计算连续帧关节角增量 L2 范数，自动标记并裁剪操作员发呆段；
  4. **元数据与版本血缘**：每条轨迹强制绑定 `robot_serial_id`、`camera_extrinsics_hash`、`teleop_operator_id` 和 `task_success_label`，否则 3 个月后根本查不出是哪台标定歪了的机器污染了训练集。

## 二、战场 2：边缘低延迟推理服务化（Serving & RTC）

把大参数 VLA 从研究员的 Jupyter Notebook 搬到真机生产环境，核心是死磕 **P99 延迟与确定性**：

| 优化环节 | 常见新手写法（坑） | 生产级 Infra 改造 |
| :--- | :--- | :--- |
| **图像前处理** | Python PIL / CPU 串行 Resize + JPEG 编解码（耗时 15–30ms） | C++/CUDA 零拷贝预处理，机载端直接硬件编码传输 |
| **端云通信** | HTTP/REST 轮询传大图，遇 Wi-Fi 抖动直接卡死 | 局域网有线 / 专属 5G + gRPC / ZeroMQ / DDS 零拷贝流，带严格心跳超时熔断 |
| **推理调度** | 同步阻塞等整个 Action Chunk 跑完 | 实现 [Real-Time Chunking (RTC)](https://www.pi.website/research/real_time_chunking) 异步双缓冲调度，推理与执行重叠 |
| **可观测性** | 真机撞了只能看手机录像猜原因 | 全链路黑匣子录制（环形缓冲记录故障前 10 秒原始图像 + 推理输入输出 + 关节力矩） |

## 三、战场 3：你的 30 天转行作品集建议
不要去卷“训练一个新 VLA 架构”，做一个能让具身 CTO 眼前一亮的工程项目：
- **项目构想**：基于开源 [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md) 子集或 [LeRobot](https://github.com/huggingface/lerobot) 数据，写一套 **分布式多模态数据清洗 + 静止帧自动过滤 + 帧级同步异常检测 + 可视化回放面板**，并附带单机吞吐压测报告。
