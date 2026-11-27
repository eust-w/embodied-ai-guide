# 路线之争 #1：端到端 VLA vs 世界模型（World Model）

> **核心判断**：这不是一场“非此即彼”的宗教战争，而是**短期商业交付效率**与**长期物理通用性上限**之间的资源分配博弈。2026 年的真实演进方向，已经从“纯 VLA vs 纯世界模型”走向 **WAM（World Action Model）与 VLA + 神经仿真器的混合融合**。

![端到端 VLA vs 世界模型合流全景](../assets/vla-vs-world-model.svg)

## 一、两大流派的核心赌注是什么？

```mermaid
flowchart TB
    subgraph VLA["流派 A：端到端 VLA（直接学 观测+指令 -> 动作）"]
        V1["多模态输入<br/>RGB + 语言指令 + 本体状态"] --> V2["VLM 骨干 + Action Expert<br/>(Flow Matching / Autoregressive)"]
        V2 --> V3["高频连续动作块<br/>Action Chunk"]
    end

    subgraph WM["流派 B：世界模型 / WAM（先懂物理演进，再出动作）"]
        W1["当前观测 + 候选动作"] --> W2["世界基础模型<br/>预测未来视频/隐状态演进"]
        W2 --> W3["用途 1：生成海量合成训练数据<br/>用途 2：规划 / 联合动作生成 (WAM)"]
    end
```

### 1. 端到端 VLA 阵营的底层逻辑
- **核心代表**：[Physical Intelligence（π0 / π0.5 / π0.7）](https://www.pi.website/blog/pi05)、[Figure AI（Helix / Helix 02）](https://www.figure.ai/news/helix-02)、[智元 GO-1](https://huggingface.co/agibot-world/GO-1)。
- **核心赌注**：互联网 VLM 已经压缩了海量人类世界语义知识，只要用足够多、足够多样化的真机遥操作数据 + 互联网图文/子任务标注进行共训（Co-training），就能直接打通“感知 → 推理 → 动作”，省去显式建模物理世界的巨大复杂度。
- **典型突破**：[π0.5](https://arxiv.org/abs/2504.16054) 通过联合训练高层语义子任务预测与底层动作生成，在未见过的陌生家庭环境中展现了开放世界泛化能力；2026 年 1 月 [Figure Helix 02](https://www.figure.ai/news/helix-02) 进一步展示了全身自主长程任务能力；2026 年 4 月 Physical Intelligence 推出 [π0.7](https://www.pi.website/pi07) 探索可控性与涌现能力。

### 2. 世界模型（World Model / WAM）阵营的底层逻辑
- **核心代表**：[NVIDIA Cosmos（至 Cosmos 3 WAM 骨干）](https://www.nvidia.com/en-us/ai/cosmos/) + [Isaac GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots)，以及深度结合仿真与自博弈的 [Skild AI（S1 / Physical Self-Play）](https://www.skild.ai/blogs/physical-self-play)。
- **核心赌注**：真机遥操作数据永远赶不上互联网视频的规模。如果模型只能死记硬背“见过什么画面就怎么动”，遇到新材质、新遮挡和长程反事实场景必然撞墙。必须先让模型学习**物理世界的因果演进规律**（包括借助合成轨迹与交互式神经仿真），再将物理先验注入策略学习。

## 二、硬核 Trade-off 权衡矩阵

| 评估维度 | 端到端 VLA | 世界模型（World Model / WAM） | 工程决策启示 |
| :--- | :--- | :--- | :--- |
| **真机部署延迟** | **优势明显**：异步大小脑 + Flow Matching 可稳定跑 20–200Hz | **劣势明显**：在线视频/状态推演计算开销大，难直接进高频控制环 | 真机高频执行层短期仍以轻量化 Action Expert 为主 |
| **数据扩展性（Scaling）** | 受限于真机遥操作采集成本与人力吞吐 | **潜力巨大**：可吸收海量无动作标注的人类/互联网视频 | 缺钱买真机车队的团队很难靠纯遥操作拼过巨头 |
| **物理因果与反事实推理** | 偏相关性拟合，容易受视觉背景干扰 | 显式预测状态转移，天然适合长程规划与安全预判 | 复杂长程/未见物体操作需要世界模型补位 |
| **当前工程成熟度（2026）** | **高**：已有开源标杆（OpenPI、GR00T、GO-1）和工厂/家庭实测 | **中→高**：作为**合成数据生成器与仿真评估器**已率先规模化落地 | 现阶段最务实架构：世界模型做“离线数据工厂”，VLA 做“在线执行器” |

## 三、2026 年的真实收敛方向：从对立走向合流

观察 2026 年头部玩家的最新动作可以看到明显合流趋势：
1. **NVIDIA 路线**：明确提出用 [Cosmos 3](https://www.nvidia.com/en-us/ai/cosmos/) 作为 World Action Models（WAMs）骨干，同时用 Cosmos Reason 增强开源推理型 VLA [Isaac GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots)，并用世界模型构建交互式仿真（[Cosmos Interactive Simulation](https://developer.nvidia.com/blog/build-world-models-for-interactive-simulation-with-nvidia-cosmos/)）。
2. **闭环自博弈与少样本学习**：[Skild AI 在 S1 与 Physical Self-Play](https://www.skild.ai/blogs/physical-self-play) 中将仿真、合成数据与真机上下文学习结合，绕开纯遥操作的数据天花板。

> **一句话总结**：别再问“VLA 会不会干掉世界模型”。未来的具身基础设施里，**世界模型负责在云端/离线规模化制造“物理经验”，VLA/策略网络负责在端侧毫秒级释放“肌肉记忆”**。
