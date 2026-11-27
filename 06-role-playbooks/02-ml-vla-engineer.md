# 02. CV / LLM / 多模态算法工程师实战手册：VLA 微调、共训与闭环评测

> **专属定位**：假设你已精通 PyTorch、Transformer 与扩散/流匹配模型，本手册只讲**从数字 AI 切入物理 AI 时最致命的 4 个范式反差与实操配方**。

## 一、数字 AI vs 具身算法：4 个最容易栽跟头的反差

1. **离线 Loss 下降 ≠ 真机成功率上升**：在模仿学习中，验证集 MSE 降到极低可能只是过拟合了单一轨迹，真机执行时只要偏移 2 毫米就会因 Covariate Shift 彻底崩溃。**一切模型迭代必须以仿真/真机闭环成功率（Rollout Success Rate）为唯一准绳**。
2. **动作空间表示（Action Representation）比改骨干网络更致命**：绝对关节角 vs 相对增量（Delta EEF Pose）、夹爪二值化 vs 连续开合、世界坐标系 vs 机器人基坐标系——选错动作表示，模型怎么调参都学不会。
3. **灾难性遗忘（Catastrophic Forgetting）**：用几千条单一桌面遥操作数据直接全参微调 VLM，会瞬间毁掉大模型原有的开放世界语义定位能力。必须参考 [Physical Intelligence π0.5](https://www.pi.website/blog/pi05) 引入**互联网图文 + 目标检测框 + 语义子任务共训**，或冻结部分视觉/语言层做渐进解冻。
4. **评估基准陷阱**：只在单一固定视角、固定光照的离线仿真里刷分没有意义；2026 年标准做法是直接接入 [NVIDIA Isaac Lab-Arena + LeRobot](https://huggingface.co/blog/nvidia/generalist-robotpolicy-eval-isaaclab-arena-lerobot) 做跨光照、跨物体摆放的自动化泛化评测。

## 二、VLA 失败诊断决策树（看 10 秒回放定位根因）

| 真机/仿真失败现象 | 最可能的根因 | 优先验证动作 |
| :--- | :--- | :--- |
| **手爪停在物体上方 2cm 处反复犹豫** | 训练集静止帧过多，或动作分布多峰导致均值塌陷 | 检查数据静止帧裁剪阈值；确认是否使用 Flow Matching/Diffusion 而非 L2 回归 |
| **动作方向大致对，但总是固定偏左/偏前 1–2cm** | 相机外参标定偏移，或训练/推理图像裁剪分辨率不一致 | 对比推理端与训练端完全一致的图像预处理（Crop/Resize/Color Space） |
| **机械臂高频抖动、Chunk 交界处猛顿** | 端到端推理延迟过大 + 朴素异步硬切 Chunk | 统计 P99 端到端延迟；接入 [RTC 前缀约束](https://arxiv.org/html/2506.07339v1) 或 Temporal Ensembling |
| **换个颜色的杯子或换句指令就原地发呆** | VLM 语义遗忘或视觉过拟合背景纹理 | 引入颜色/光照域随机化、背景增强以及互联网 VLM 数据共训 |

## 三、你的 30 天跨界实战闭环
1. **Week 1**：拉取 [OpenPI](https://github.com/Physical-Intelligence/openpi) 或 [OpenVLA-OFT](https://openvla-oft.github.io/) 源码，逐行读懂 `Observation → Tokenization → Action Expert (Flow Matching) → Action Chunk` 的张量维度流转。
2. **Week 2–3**：在 [Isaac Lab](https://github.com/isaac-sim/IsaacLab) 或 [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground) 跑通一个标准抓取/叠放任务的基线评测，并故意注入光照干扰与位姿偏移做 OOD 压测。
3. **Week 4**：对比“纯微调 vs 共训/数据增强”以及“同步执行 vs RTC 异步执行”的成功率曲线，写成硬核复盘发到 GitHub/知乎。
