# Embodied AI Guide：具身智能全栈认知与玩家图谱

> **重认知、轻代码｜拒绝论文堆砌与公关通稿，用系统架构图、犀利路线权衡（Trade-off）与公司技术栈逆向拆解，帮你建立具身智能的硬核全局观。**

[![Content Style](https://img.shields.io/badge/定位-重认知·轻代码-blue)](#)
[![Format](https://img.shields.io/badge/形式-开源电子书%20%2B%20视频推演-green)](#视频合集入口)
[![Updated](https://img.shields.io/badge/追踪周期-2026%20持续更新-orange)](05-frontier-updates/2026-monthly-log.md)

---

## 一图流：具身智能全栈全景图

```mermaid
flowchart TB
    subgraph L1["1. 数据与仿真基建 (Data & Sim)"]
        D1["真机遥操作数据<br/>AgiBot World / ALOHA"]
        D2["物理仿真与合成数据<br/>Isaac Lab / Cosmos"]
        D3["互联网多模态先验<br/>视频 / 图文 / 人类第一视角"]
    end

    subgraph L2["2. 模型架构与路线之争 (Models & Debates)"]
        M1["慢思考大脑 (System 2)<br/>VLM 任务拆解 / 空间推理"]
        M2["快执行小脑 (System 1)<br/>VLA Flow / Diffusion Policy (20-200Hz)"]
        M3["世界模型 (World Model / WAM)<br/>物理动力学预测与反事实推演"]
        M1 <--> M2
        M3 -. 合成数据 / 联合规划 .-> M2
    end

    subgraph L3["3. 真机部署与硬件约束 (Deploy & Hardware)"]
        H1["端云协同与推理加速<br/>延迟墙 / 量化 / 异步执行"]
        H2["本体形态权衡<br/>双足人形 vs 轮式双臂"]
        H3["末端执行与传感<br/>灵巧手 / 视触觉 / 功耗墙"]
    end

    L1 --> L2 --> L3
```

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
- [01. 具身智能的本质区别：为什么“LLM + 机械臂”不是具身智能？](00-start-here/01-what-is-embodied.md)（已发布）
- [02. 黑话祛魅词典：VLA、世界模型、Sim2Real、遥操作、大小脑](00-start-here/02-jargon-buster.md)（已发布）
- [03. 不同背景（软件 / 算法 / 自动化）的转行与入门路径](00-start-here/03-learning-roadmap.md)（已发布）

### 01. 路线之争：行业核心分歧与权衡
- [端到端 VLA vs 世界模型（World Model）](01-tech-debates/vla-vs-world-model.md)（已发布）
- [仿真合成数据 vs 真机遥操作](01-tech-debates/sim-vs-real-data.md)（已发布）
- [双足人形 vs 轮式双臂](01-tech-debates/humanoid-vs-wheeled.md)（已发布）

### 02. 硬核全栈：具身系统的五脏六腑
- [01. 数据基建：视频 / 点云 / 触觉多模态清洗与流转](02-system-architecture/01-data-pipeline.md)（已发布）
- [02. 大小脑协同：慢思考（VLM）与快执行（低延迟控制）](02-system-architecture/02-brain-and-cerebellum.md)（已发布）
- [03. 真机部署：推理加速、端云协同与误差收敛](02-system-architecture/03-sim2real-and-deploy.md)（已发布）
- [04. 硬件约束：灵巧手、视触觉传感器与算力功耗墙](02-system-architecture/04-hardware-constraints.md)（已发布）

### 03. 玩家图谱：全球头部公司技术栈逆向
- [全球头部玩家全景对比矩阵（技术路线 × 落地场景）](03-company-teardowns/landscape-matrix.md)（已发布）
- [公司拆解统一 5 维硬核模板](03-company-teardowns/_TEMPLATE.md)
- **海外先锋**：[索引](03-company-teardowns/overseas/README.md) ｜ [Physical Intelligence (π) 深度拆解](03-company-teardowns/overseas/physical-intelligence.md)（首篇标杆已发布）
- **国内主力**：[索引](03-company-teardowns/china/README.md)（宇树、智元、银河通用、星动纪元、自变量）

### 04. 买手级精选
- [必读论文精讲（按演进脉络）](04-curated-radar/must-read-papers.md)
- [开源框架与数据集点评（附避坑指南）](04-curated-radar/open-source-picks.md)

### 05. 前沿月报
- [2026 前沿月报：持续追踪重磅发布与路线变更](05-frontier-updates/2026-monthly-log.md)

---

## 视频合集入口（Single Source of Truth）

本项目采用**文档与视频联动**模式：每章定稿后，直接基于本仓库的架构图与对比矩阵录制“白板/图表推演流”深度解析视频，同步发布于 **B 站** 与 **YouTube**。

| 期数 | 对应章节 | 视频脚本 | B 站 / YouTube 链接 |
| :--- | :--- | :--- | :--- |
| **EP01** | 00-01 本质区别 & 全书全景图 | [EP01 推演脚本](video-scripts/EP01-embodied-panorama.md) | `[待发布后填入链接]` |
| **EP02** | 01-01 端到端 VLA vs 世界模型 | [EP02 推演脚本](video-scripts/EP02-vla-vs-world-model.md) | `[待发布后填入链接]` |

---

## 为什么做这个项目？

1. **拒绝“Awesome 链接坟墓”**：收藏夹里躺着 500 篇论文链接并不会让你懂具身智能。本书只保留真正改变工程范式的论文、框架与架构权衡。
2. **所有公司拆解使用同一把尺子**：每家公司强制围绕 **①核心定位与赌注、②近期前沿探索、③技术与数据路线、④商业化与开源策略、⑤护城河与潜在风险** 五个维度写作，拒绝公关通稿。
3. **欢迎 Issue 辩论**：如果你在一线做遥操作管线、VLA 训练、Isaac 仿真或真机部署，欢迎提 Issue 指出反例、补充实测坑点或挑战文中的路线判断。
