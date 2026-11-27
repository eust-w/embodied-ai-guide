# 全球头部具身智能玩家全景对比矩阵

> **使用说明**：本矩阵聚焦“核心赌注、模型/数据路线与商业化节奏”，所有判断均基于公开技术论文、开源仓库与 2025–2026 年可验证进展。全部 9 家核心玩家均已完成 [5 维统一模板](_TEMPLATE.md) 深度逆向拆解。

## 一、海外先锋阵营

| 公司 | 核心定位与赌注 | 代表模型 / 产品 | 技术与数据路线 | 开源与生态策略 | 详细拆解 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[Physical Intelligence (π)](https://www.pi.website/)** | 纯软件通用物理大脑（跨本体 VLA） | [π0](https://www.pi.website/blog/pi0) / [π0.5](https://www.pi.website/blog/pi05) / [π0.7](https://www.pi.website/pi07) | Flow Matching VLA + 多本体真机遥操作 + 互联网语义共训 | 开源 [OpenPI](https://github.com/Physical-Intelligence/openpi)（含 π0-FAST、π0.5） | [深度拆解](overseas/physical-intelligence.md) |
| **[Figure AI](https://www.figure.ai/)** | 软硬一体全栈通用人形机器人 | [Figure 03](https://www.figure.ai/news/introducing-figure-03) / [Helix](https://www.figure.ai/news/helix) / [Helix 02](https://www.figure.ai/news/helix-02) | 端到端大小脑 VLA（Helix）+ 自研人形硬件垂直闭环 | 闭源为主，切入物流与家庭长程任务 | [深度拆解](overseas/figure-ai.md) |
| **[Skild AI](https://www.skild.ai/)** | Omni-Bodied 跨形态通用机器人大脑 | [Skild Brain](https://www.skild.ai/blogs/building-the-general-purpose-robotic-brain) / [S1](https://skild.ai/blogs/s1) | 深度结合仿真、合成数据与 [Physical Self-Play](https://www.skild.ai/blogs/physical-self-play)，支持单视频上下文学习 | 闭源大脑，与 NVIDIA 及硬件伙伴合作 | [深度拆解](overseas/skild-ai.md) |
| **[Tesla Optimus](https://www.tesla.com/SI)** | 车端 FSD 端到端架构与制造规模向人形迁移 | Optimus Gen 3（2026 Fremont 试产线） | 复用车端纯视觉端到端与自研算力/执行器供应链 | 完全闭源，先服务自有超级工厂 | [深度拆解](overseas/tesla-optimus.md) |
| **[NVIDIA（生态底座）](https://www.nvidia.com/en-us/industries/robotics/)** | 物理 AI“卖水人”：算力 + 仿真 + 基础模型 | [Cosmos](https://www.nvidia.com/en-us/ai/cosmos/) / [Isaac GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots) / [Isaac Lab](https://github.com/isaac-sim/IsaacLab) | 世界基础模型（WAM）+ 开源 VLA + 物理仿真与数据蓝图 | 大规模开源模型与仿真框架，绑定 GPU 生态 | 见 [01-01](../01-tech-debates/vla-vs-world-model.md) |

## 二、国内主力阵营

| 公司 | 核心定位与赌注 | 核心进展与看点（2025–2026） | 技术与商业化侧重 | 详细拆解 |
| :--- | :--- | :--- | :--- | :--- |
| **[宇树科技 (Unitree)](https://www.unitree.com/)** | 极致性价比硬件量产与运动控制王者 | [Unitree G1](https://www.unitree.com/g1) 等出货领先；2025 年营收 17.08 亿元，[2026 年 8 月登陆科创板](https://finance.ifeng.com/c/8yMt3eNPJ6h) | 硬件供应链 + 高动态运控绝对优势，提供 [官方开源生态](https://www.unitree.com/mobile/opensource) | [深度拆解](china/unitree.md) |
| **[智元机器人 (AgiBot)](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md)** | 全栈量产 + 开源数据与大模型生态构建 | 开源大规模真机数据集 [AgiBot World](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha) 及基座模型 [GO-1](https://huggingface.co/agibot-world/GO-1) | 车队级数采工厂 + 开源社区影响力 + 工业/商用交付 | [深度拆解](china/agibot.md) |
| **[银河通用 (Galbot)](https://www.galbot.com/)** | 仿真合成数据 + 泛化抓取 + 轮式先行商业化 | [GraspVLA](https://www.ncsti.gov.cn/kjdt/xwjj/202505/t20250528_206113.html) / [银河星脑](https://www.worldrobotconference.com/expo/company/434.html)；2026 WRC 与宇树联合亮相双足 [Galbot ET1](https://kuku.baidu.com/landing/tscp_doc/fbd78a2997c8e75bba79b1278808b246) | 强仿真合成数据 + 零售/药房/工业真实商业闭环 | [深度拆解](china/galbot.md) |
| **[星动纪元 (ROBOTERA)](https://www.robotera.com/)** | 清华系软硬全栈自研 + 五指灵巧手路线 | 端到端原生模型 [ERA-42](https://www.robotera.com/en/) + 五指灵巧手 XHAND1；[海外业务占比达 50%](http://jjckb.xinhuanet.com/20260113/fdc62ef249fc453182951f60812d9f1f/c.html) | 全驱动灵巧手 + 世界模型融合 + 全球化高毛利交付 | [深度拆解](china/robot-era.md) |
| **[自变量机器人 (X Square)](https://x2robot.com/)** | 统一端到端具身基础模型先锋 | WALL-A / WALL-OSS-1.0 → 2026 世界统一模型 [WALL-B](https://x2robot.com/events/bright2026-2.0) + [Quanta X1 Pro](https://x2robot.com/en/product/quantum1) + [UMI 数采](https://x2robot.com/en/pages/quanxtazero) | 真实世界数据驱动 + 统一模型架构 + 清洁/物流落地 | [深度拆解](china/x-square-robot.md) |
