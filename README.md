# Embodied AI Guide：具身智能全栈认知与玩家图谱

**简体中文** | [English](README_EN.md)

> **重认知、轻代码｜拒绝论文堆砌与公关通稿，用高清全栈架构图、犀利路线权衡（Trade-off）与全球 21 家头部玩家技术栈逆向拆解，帮你建立具身智能的硬核全局观。**

[![Content Style](https://img.shields.io/badge/定位-重认知·轻代码-0EA5E9)](#)
[![Teardowns](https://img.shields.io/badge/玩家逆向-海外10家%20%2B%20国内11家-F59E0B)](03-company-teardowns/landscape-matrix.md)
[![Format](https://img.shields.io/badge/形式-开源电子书%20%2B%206期视频脚本-10B981)](#视频合集入口)
[![Updated](https://img.shields.io/badge/追踪周期-2026%20持续更新-8B5CF6)](05-frontier-updates/2026-monthly-log.md)

![Embodied AI Guide 全栈全景架构图](assets/embodied-ai-panorama.svg)

---

## 按身份快速导航（藏宝图入口）

| 你的背景 | 推荐 30 分钟速通路线 | 你最该先看的核心问题 |
| :--- | :--- | :--- |
| **软件 / 后端 / 全栈工程师** | [00-01 本质区别](00-start-here/01-what-is-embodied.md) → [00-02 黑话祛魅](00-start-here/02-jargon-buster.md) → [00-03 转行路径](00-start-here/03-learning-roadmap.md) | 为什么“调 LLM API + 接机械臂 SDK”在真实物理世界会瞬间崩溃？ |
| **CV / LLM / 多模态算法工程师** | [01-01 VLA vs 世界模型](01-tech-debates/vla-vs-world-model.md) → [02-02 大小脑协同](02-system-architecture/02-brain-and-cerebellum.md) → [04-01 必读论文](04-curated-radar/must-read-papers.md) | 连续动作空间、高频控制延迟与数据稀缺如何重塑大模型训练范式？ |
| **自动化 / 嵌入式 / 机器人控制** | [01-02 仿真 vs 真机数据](01-tech-debates/sim-vs-real-data.md) → [02-03 真机部署](02-system-architecture/03-sim2real-and-deploy.md) → [02-04 硬件约束](02-system-architecture/04-hardware-constraints.md) | 传统 MPC/WBC 与学习型策略（RL/VLA）的边界在哪里？如何协同？ |
| **产品 / 投资 / 行业观察者** | [01-03 人形 vs 轮式](01-tech-debates/humanoid-vs-wheeled.md) → [03 全球玩家全景矩阵](03-company-teardowns/landscape-matrix.md) → [05 2026 前沿月报](05-frontier-updates/2026-monthly-log.md) | 2026 年进入“交付赛”后，谁在做真闭环，谁在拍 Demo？ |

---

## 全书藏宝图目录

### 00. 新手村：10 分钟建立全局观
- [01. 具身智能的本质区别：为什么“LLM + 机械臂”不是具身智能？](00-start-here/01-what-is-embodied.md)
- [02. 黑话祛魅词典：VLA、世界模型、Sim2Real、遥操作、大小脑](00-start-here/02-jargon-buster.md)
- [03. 不同背景（软件 / 算法 / 自动化）的转行与入门路径](00-start-here/03-learning-roadmap.md)
- [04. 具身智能求职与面试硬核题库（算法 / Data Infra / 真机部署）](00-start-here/04-interview-guide.md)
- [05. 分角色 × 分层次学习作战手册（L1 扫盲 → L2 实操 → L3 决策）](00-start-here/05-role-playbooks.md)

### 01. 路线之争：行业核心分歧与权衡
- [端到端 VLA vs 世界模型（World Model）](01-tech-debates/vla-vs-world-model.md)
- [仿真合成数据 vs 真机遥操作](01-tech-debates/sim-vs-real-data.md)
- [双足人形 vs 轮式双臂](01-tech-debates/humanoid-vs-wheeled.md)

### 02. 硬核全栈：具身系统的五脏六腑
- [01. 数据基建：视频 / 点云 / 触觉多模态清洗与流转](02-system-architecture/01-data-pipeline.md)
- [02. 大小脑协同：慢思考（VLM）与快执行（低延迟控制）](02-system-architecture/02-brain-and-cerebellum.md)
- [03. 真机部署：推理加速、端云协同与误差收敛](02-system-architecture/03-sim2real-and-deploy.md)
- [04. 硬件约束：灵巧手、视触觉传感器与算力功耗墙](02-system-architecture/04-hardware-constraints.md)

### 03. 玩家图谱：全球 21 家头部公司技术栈逆向
- [全球 21 家玩家全景对比矩阵 & 战略四象限图谱](03-company-teardowns/landscape-matrix.md) ｜ [5 维统一拆解模板](03-company-teardowns/_TEMPLATE.md)
- **海外先锋（10 家）**：[Physical Intelligence (π)](03-company-teardowns/overseas/physical-intelligence.md) ｜ [Google DeepMind](03-company-teardowns/overseas/google-deepmind-robotics.md) ｜ [Figure AI](03-company-teardowns/overseas/figure-ai.md) ｜ [Skild AI](03-company-teardowns/overseas/skild-ai.md) ｜ [Tesla Optimus](03-company-teardowns/overseas/tesla-optimus.md) ｜ [Boston Dynamics](03-company-teardowns/overseas/boston-dynamics.md) ｜ [Agility Robotics](03-company-teardowns/overseas/agility-robotics.md) ｜ [Apptronik](03-company-teardowns/overseas/apptronik.md) ｜ [Sanctuary AI](03-company-teardowns/overseas/sanctuary-ai.md) ｜ [1X Tech NEO](03-company-teardowns/overseas/1x-technologies.md)
- **国内主力（11 家）**：[宇树科技](03-company-teardowns/china/unitree.md) ｜ [智元机器人](03-company-teardowns/china/agibot.md) ｜ [银河通用](03-company-teardowns/china/galbot.md) ｜ [星动纪元](03-company-teardowns/china/robot-era.md) ｜ [自变量机器人](03-company-teardowns/china/x-square-robot.md) ｜ [星海图](03-company-teardowns/china/galaxea.md) ｜ [逐际动力](03-company-teardowns/china/limx-dynamics.md) ｜ [傅利叶智能](03-company-teardowns/china/fourier.md) ｜ [千寻智能](03-company-teardowns/china/spirit-ai.md) ｜ [优必选](03-company-teardowns/china/ubtech.md) ｜ [乐聚智能](03-company-teardowns/china/leju.md)

### 04. 买手级精选 & 05. 前沿月报
- [L1 → L4 渐进式进阶总纲（从零入门到前沿无人区）](04-curated-radar/progressive-curriculum.md)
- [10 大方向 · 里程碑论文全景精讲（L2 奠基 → L4 前沿）](04-curated-radar/must-read-papers.md)
- [10 篇核心论文单篇硬核深挖（机制拆解 + 复现避坑）](04-curated-radar/paper-deep-dives/README.md)
- [开源框架与数据集点评（附一线避坑指南）](04-curated-radar/open-source-picks.md)
- [2026 前沿月报与年度脉络复盘](05-frontier-updates/2026-monthly-log.md)

---

### 06. 角色专属实战手册（L2 实操 × L3 决策 · 零重叠）
- [分角色 × 分层次导航总图（公共 L1 底座 + 专属入口）](00-start-here/05-role-playbooks.md)
- [01. 软件 / 后端 / Infra 工程师：Embodied Data Infra 与低延迟部署](06-role-playbooks/01-software-infra.md)
- [02. CV / LLM / 多模态算法工程师：VLA 微调、共训与闭环评测](06-role-playbooks/02-ml-vla-engineer.md)
- [03. 自动化 / 嵌入式 / 控制工程师：传统控制与学习型策略融合边界](06-role-playbooks/03-robotics-control.md)
- [04. 产品 / 创始人 / 投资人：具身项目尽调 10 问与商业 ROI 算账](06-role-playbooks/04-pm-founder-investor.md)
- [05. 高校本硕博 / 科研新人：万元级最小实验栈与顶会选题突围](06-role-playbooks/05-student-researcher.md)

---

### 07. 具身智能架构师实战实验室（可运行核心代码）
- [实战实验室总览（7 大自包含核心模块，L2 → 整机架构师）](07-hands-on-lab/README.md)
- [Lab 01：时间同步、静止帧裁剪与 6D 旋转表示](07-hands-on-lab/01-data-sync-and-6d-rotation.md)
- [Lab 02：PyTorch Flow Matching Action Expert](07-hands-on-lab/02-flow-matching-action-expert.md)
- [Lab 03：Real-Time Chunking (RTC) 异步平滑调度器](07-hands-on-lab/03-rtc-async-deployment.md)
- [Lab 04：1000Hz System 0 确定性安全护栏](07-hands-on-lab/04-system0-safety-and-wbc.md)
- [Lab 05：AGI 人形机器人全栈运行时总装蓝图](07-hands-on-lab/05-end-to-end-humanoid-blueprint.md)
- [Lab 06：双足人形全身抗推平衡控制（LIPM + WBC）](07-hands-on-lab/06-humanoid-wbc-balance.md)
- [Lab 07：真机部署 P50/P95/P99 尾延迟压测基准](07-hands-on-lab/07-vla-latency-profiler.md)

---

## 视频合集入口（Single Source of Truth）

本项目采用**文档与视频联动**模式：每章定稿后，直接基于本仓库的架构图与对比矩阵录制“白板/图表推演流”深度解析视频，同步发布于 **B 站** 与 **YouTube**。

| 期数 | 对应章节 | 视频脚本 | B 站 / YouTube 链接 |
| :--- | :--- | :--- | :--- |
| **EP01** | 00-01 本质区别 & 全书全景图 | [EP01 推演脚本](video-scripts/EP01-embodied-panorama.md) | `[待发布后填入链接]` |
| **EP02** | 01-01 端到端 VLA vs 世界模型 | [EP02 推演脚本](video-scripts/EP02-vla-vs-world-model.md) | `[待发布后填入链接]` |
| **EP03** | 03 海内外头部具身公司硬核拆解 | [EP03 推演脚本](video-scripts/EP03-company-teardowns.md) | `[待发布后填入链接]` |
| **EP04** | 01-02 & 02-01 四层数据金字塔与数据基建 | [EP04 推演脚本](video-scripts/EP04-data-and-sim2real.md) | `[待发布后填入链接]` |
| **EP05** | 02-03 & 02-04 真机延迟预算、RTC 与硬件功耗墙 | [EP05 推演脚本](video-scripts/EP05-hardware-and-deploy.md) | `[待发布后填入链接]` |
| **EP06** | 00-04 & 00-05 分角色转行避坑与面试硬核题库 | [EP06 推演脚本](video-scripts/EP06-career-and-roles.md) | `[待发布后填入链接]` |

---

## 在线电子书部署 & 参与共建

- **一键启用在线文档站**：本仓库已内置 VitePress 配置与 GitHub Actions 工作流。在仓库 `Settings → Pages` 中将 Source 设为 **GitHub Actions**，每次推送至 `main` 分支即可自动部署在线电子书。
- **欢迎硬核对线与避坑投稿**：详见 [CONTRIBUTING.md](CONTRIBUTING.md)，支持直接发起「路线辩论」或「一线真机踩坑」Issue。
