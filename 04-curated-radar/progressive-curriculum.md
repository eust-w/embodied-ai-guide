# 具身智能 L1 → L4 渐进式进阶总纲（从零入门到前沿无人区）

> **核心理念**：不要一上来就啃 2026 年最新论文，也不要永远停留在概念科普。本总纲把全仓所有模块与 10 大研究方向串成一条 **由浅入深、层层递进的 4 阶修炼梯子**，确保你每迈上一阶，都能彻底理解“为什么下一代技术必须出现”。

```mermaid
flowchart TB
    L1["L1 · 认知启蒙与破除幻觉 (1-2天)<br/>本质区别 + 黑话祛魅 + 三大路线之争"]
    L2["L2 · 经典奠基与最小闭环 (2-4周)<br/>ACT / Diffusion Policy / RT-2 / OpenVLA + LeRobot / MuJoCo 实操"]
    L3["L3 · 现代全栈与真机深水区 (1-3月)<br/>π0.5 / Helix 02 / GR00T + 大小脑协同 + RTC 部署 + 视触觉 + 角色实战"]
    L4["L4 · 前沿无人区与开放问题 (持续)<br/>V-JEPA 2 / Cosmos 世界模型 + Real2Sim2Real (ASAP) + 具身记忆 + 物理自博弈"]

    L1 --> L2 --> L3 --> L4
```

---

## 第一阶（L1）：建立物理 AI 世界观，识破概念泡沫
- **必读章节**：
  1. [00-01 具身智能的本质区别](../00-start-here/01-what-is-embodied.md)（彻底告别“LLM + 机械臂 SDK”幻觉）
  2. [00-02 黑话祛魅词典](../00-start-here/02-jargon-buster.md)
  3. [01 三大路线之争](../01-tech-debates/vla-vs-world-model.md)（[VLA vs 世界模型](../01-tech-debates/vla-vs-world-model.md) / [仿真 vs 真机](../01-tech-debates/sim-vs-real-data.md) / [人形 vs 轮式](../01-tech-debates/humanoid-vs-wheeled.md)）
  4. [03 全球 21 家玩家全景矩阵](../03-company-teardowns/landscape-matrix.md)
- **本阶通关标志**：能用 5 分钟画出具身系统三层架构，并一眼识破“倍速/遥操作剪辑”的公关 Demo。

---

## 第二阶（L2）：吃透现代具身奠基范式，跑通最小闭环
- **核心认知跃迁**：搞懂“为什么单步回归不行 → 必须 Action Chunking & Diffusion → 为什么单任务策略泛化差 → 必须跨本体预训练与 VLA”。
- **必读奠基论文**（详见 [10 大方向论文全景图谱](must-read-papers.md)）：
  - 动作生成基石：**ACT / ALOHA** → **Diffusion Policy** → **DP3 (3D 点云策略)**
  - VLA 起源：**RT-2** → **Open X-Embodiment** → **OpenVLA**
  - 空间规划基石：**SayCan** → **VoxPoser** → **ReKep**
  - 低成本数采：**Mobile ALOHA** → **UMI**
- **动手闭环**：按 [开源框架避坑指南](open-source-picks.md) 跑通 `LeRobot` 数据格式 + `MuJoCo Playground` 或 `Isaac Lab` 仿真评测。

---

## 第三阶（L3）：打穿现代工程全栈与分角色深水区
- **核心认知跃迁**：从“跑通论文代码”跨越到“扛住 200ms 延迟、8 小时连续运行、跨物体与陌生环境泛化”。
- **必读全栈硬核章节**：
  - [02-01 多模态数据基建](../02-system-architecture/01-data-pipeline.md)（时间同步、静止帧裁剪、Parquet+MP4）
  - [02-02 大小脑协同](../02-system-architecture/02-brain-and-cerebellum.md)（System 2 / System 1 / System 0 异步解耦）
  - [02-03 真机部署与 RTC](../02-system-architecture/03-sim2real-and-deploy.md)（延迟预算、Real-Time Chunking、安全护栏）
  - [02-04 灵巧手、视触觉与功耗墙](../02-system-architecture/04-hardware-constraints.md)
- **按角色进入专属手册**：直接切入 [06 角色专属实战手册](../00-start-here/05-role-playbooks.md)（软件 Infra / VLA 算法 / 机器人控制 / 产品投资 / 硕博科研）。
- **必读现代标杆论文**：**π0 / π0.5**、**FAST 动作分词**、**OpenVLA-OFT**、**RTC**、**Figure Helix / GR00T N1.6 / Gemini Robotics 2.5**。

---

## 第四阶（L4）：直面 2026 前沿无人区与未解难题
真正决定 2026–2028 年谁能做出通用具身 AGI 的 6 大开放战场：
1. **隐空间世界模型与无动作视频学习**：[V-JEPA 2 / 2.1](https://arxiv.org/abs/2506.09985)、[VLA-JEPA](https://arxiv.org/abs/2602.10098) 与 [NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/)——如何从百万小时互联网视频学物理因果，只用几十小时真机数据就零样本泛化？
2. **Real2Sim2Real 动力学对齐**：[ASAP](https://arxiv.org/abs/2502.01143) 与 [Skild Physical Self-Play](https://www.skild.ai/blogs/physical-self-play)——如何用残差动力学模型抹平仿真与真机的物理鸿沟？
3. **长程多尺度具身记忆**：[Multi-Scale Embodied Memory](https://www.pi.website/download/Mem.pdf)——如何让机器人记住 10 分钟前把钥匙放进了哪个抽屉？
4. **次优/脏数据鲁棒学习**：[Ambient Diffusion Policy](https://arxiv.org/abs/2606.12365)——如何直接从夹杂大量失败和抖动的廉价遥操作数据中训出高手策略？
5. **极速实时异步推理**：[FASTER](https://arxiv.org/html/2603.19199v1)、[FutureRTC](https://arxiv.org/html/2607.24008v1) 与 [OAT 动作分词](https://arxiv.org/html/2602.04215v1)。
6. **足式全身移动操作与视触觉盲操**：[NaVILA](https://arxiv.org/abs/2412.04453)、[HumanPlus](https://arxiv.org/abs/2406.10454) 与全向视触觉 [GelSight360 / Digit 360](https://www.gelsight.com/gelsight-and-meta-ai-introduce-digit-360-tactile-sensor/)。
