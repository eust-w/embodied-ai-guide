# 05. 分角色 × 分层次学习作战手册（Role & Level Playbooks）

> **设计初衷**：具身智能横跨软件、大模型、控制、硬件与商业化，**不同角色在不同阶段最需要看的内容完全不同**。这份手册按 **5 类核心角色 × 3 个能力层级（L1 认知扫盲 → L2 工程实操 → L3 架构与商业决策）** 帮你精准裁剪阅读与行动路径，拒绝无效内耗。

---

## 一、三层能力坐标定义

| 层级 | 目标状态 | 建议耗时 | 通关检验标准 |
| :--- | :--- | :--- | :--- |
| **L1 · 认知建立** | 听懂黑话、识破公关 Demo、看懂全栈架构与头部玩家格局 | 1–2 天 | 能向同事 5 分钟讲清 VLA、世界模型、Sim2Real 与大小脑的真实关系 |
| **L2 · 工程切入** | 跑通开源仿真/数据闭环，能定位常见真机或训练踩坑点 | 2–6 周 | 能独立跑通 `LeRobot` 数据格式或 `Isaac Lab / MuJoCo Playground` 评测闭环 |
| **L3 · 架构与决策** | 能做技术路线选型、数据飞轮配比、硬件 ROI 测算或赛道投资判断 | 持续精进 | 能针对具体场景写出“本体形态 + 数据配比 + 延迟预算 + 商业回本”方案 |

---

## 二、五大角色专属作战路线

### 角色 1：软件 / 后端 / Infra 工程师（最被低估的高薪切入口）
- **L1 认知必读**：[00-01 本质区别](01-what-is-embodied.md) → [00-02 黑话祛魅](02-jargon-buster.md)
- **L2 工程主攻**：[02-01 多模态数据基建](../02-system-architecture/01-data-pipeline.md) → [02-03 真机部署与延迟预算](../02-system-architecture/03-sim2real-and-deploy.md) → [04-02 开源框架避坑](../04-curated-radar/open-source-picks.md)
- **L3 进阶跃迁**：主攻 **Embodied Data Infra**（PB 级多目视频/点云 Parquet+MP4 清洗调度）与 **边缘低延迟推理引擎**（RTC 异步调度、端云降级、安全护栏），复习 [00-04 面试题库（Data Infra 篇）](04-interview-guide.md)。
- **避坑提醒**：不要花半年去啃纯机械动力学公式；先用你的分布式系统与 C++/Python 工程长板解决团队最痛的数据同步与部署延迟问题。

### 角色 2：CV / LLM / 多模态算法工程师（从数字 AI 跨界物理 AI）
- **L1 认知必读**：[00-01 本质区别](01-what-is-embodied.md) → [01-01 VLA vs 世界模型](../01-tech-debates/vla-vs-world-model.md)
- **L2 工程主攻**：[02-02 大小脑协同与记忆](../02-system-architecture/02-brain-and-cerebellum.md) → [04-01 必读论文精讲](../04-curated-radar/must-read-papers.md)（重点精读 π0、π0.5、RTC、OpenVLA-OFT）
- **L3 进阶跃迁**：重点拆解 [Physical Intelligence](../03-company-teardowns/overseas/physical-intelligence.md)、[Google DeepMind](../03-company-teardowns/overseas/google-deepmind-robotics.md)、[Skild AI](../03-company-teardowns/overseas/skild-ai.md) 与 [千寻智能](../03-company-teardowns/china/spirit-ai.md)、[自变量](../03-company-teardowns/china/x-square-robot.md) 的模型与共训配方。
- **避坑提醒**：千万别只盯着离线训练 Loss！算法跨界具身最大的分水岭，是亲手在仿真或低成本机械臂上经历一次“离线指标 95%、真机 3 秒撞桌”的闭环排错。

### 角色 3：自动化 / 嵌入式 / 机器人控制工程师（从传统控制向学习型融合）
- **L1 认知必读**：[00-02 黑话祛魅](02-jargon-buster.md) → [01-02 仿真 vs 真机数据](../01-tech-debates/sim-vs-real-data.md)
- **L2 工程主攻**：[02-03 真机部署](../02-system-architecture/03-sim2real-and-deploy.md) → [02-04 灵巧手与功耗墙](../02-system-architecture/04-hardware-constraints.md)
- **L3 进阶跃迁**：重点研究 **System 1（学习型策略）与 System 0（500–1000Hz WBC/阻抗力控/安全护栏）的耦合边界**，以及 [宇树](../03-company-teardowns/china/unitree.md)、[Boston Dynamics](../03-company-teardowns/overseas/boston-dynamics.md)、[逐际动力](../03-company-teardowns/china/limx-dynamics.md) 的运控与本体工程路径。
- **避坑提醒**：传统控制并没有过时，而是下沉成了不可替代的“脊髓安全层”与高动态底盘底座；补齐 PyTorch + Isaac Lab / MuJoCo Warp 强化学习工具链，你的稀缺性会翻倍。

### 角色 4：产品经理 / 创业者 / 投资人 / 行业观察者（穿透泡沫看交付）
- **L1 认知必读**：[首页全景图](../README.md) → [01-03 双足人形 vs 轮式双臂](../01-tech-debates/humanoid-vs-wheeled.md)
- **L2 深度调研**：通读 [03 全球 21 家玩家全景矩阵与四象限图](../03-company-teardowns/landscape-matrix.md) → [05 2026 前沿月报](../05-frontier-updates/2026-monthly-log.md)
- **L3 商业决策**：重点对比三类商业化样本——**硬件量产上市派**（[宇树](../03-company-teardowns/china/unitree.md)、[优必选](../03-company-teardowns/china/ubtech.md)）、**真实产线 ROI 派**（[Agility Digit](../03-company-teardowns/overseas/agility-robotics.md)、[银河通用](../03-company-teardowns/china/galbot.md)、[Sanctuary 2026 转型](../03-company-teardowns/overseas/sanctuary-ai.md)）与 **C 端激进订阅派**（[1X NEO](../03-company-teardowns/overseas/1x-technologies.md)）。
- **避坑提醒**：看任何公司 Demo 时必问三句话：①**是不是倍速或遥操作剪辑？** ②**换个物体/光照还能不能跑？** ③**连续跑 8 小时无人工接管的故障率是多少？**

### 角色 5：高校本硕博学生 / 科研新人（低预算高产出路径）
- **L1 认知必读**：[00-01 本质区别](01-what-is-embodied.md) → [00-03 入门路径](03-learning-roadmap.md)
- **L2 动手实战**：按 [04-02 开源组合配方](../04-curated-radar/open-source-picks.md) 直接用单卡 GPU + `LeRobot` + `MuJoCo Playground` 跑通最小闭环，先复现再创新。
- **L3 选题突围**：避开拼卡拼数据的“千亿通用基座”正面战场，优先切入**多尺度具身记忆、RTC 推理加速、视触觉融合、跨本体迁移、失败检测与自恢复**等“小算力也能出高影响力顶会”的硬骨头方向（参考 [04-01 必读论文](../04-curated-radar/must-read-papers.md)）。
