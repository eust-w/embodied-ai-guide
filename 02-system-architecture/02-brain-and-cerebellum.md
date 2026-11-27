# 02. 大小脑协同：三层异步架构、动作专家选型与长程具身记忆

> **核心命题**：大模型太慢（100ms–500ms），小模型太傻（缺乏常识与长程规划），神经网络不可靠（存在长尾幻觉）。**大小脑协同的本质，是在“语义泛化”、“高频连续控制”与“确定性物理安全”三个互相冲突的目标之间，切出最稳健的三层异步架构。**

## 一、三层异步协同标准架构（System 2 / System 1 / System 0）

![具身智能三层异步协同控制闭环](../assets/brain-cerebellum-loop.svg)

```mermaid
flowchart TB
    USER["人类高层指令<br/>例如：把桌上用过的碗放进洗碗机并擦干水渍"] --> S2

    subgraph S2["大脑 System 2：慢思考 VLM (1-10 Hz)"]
        P1["全局场景理解与空间定位"]
        P2["长程子任务拆解与多尺度记忆"]
        P3["异常检测与失败重规划"]
    end

    S2 -->|"条件信号<br/>(自然语言子任务 / 连续隐向量 Latent)"| S1

    subgraph S1["小脑 System 1：快执行动作策略 (20-200 Hz)"]
        A1["多视角腕部/头部视觉 + 本体状态融合"]
        A2["Flow Matching / Diffusion Action Expert"]
        A3["输出未来 H 步连续动作块 (Action Chunk)"]
    end

    S1 -->|"平滑目标位姿/关节轨迹"| S0

    subgraph S0["脊髓层 System 0：底层伺服与安全护栏 (500-1000 Hz)"]
        W1["全身协同控制 WBC / 逆动力学"]
        W2["阻抗/力控柔顺 + 碰撞与力矩硬限幅"]
    end

    S0 -. "本体状态 / 异常力矩反馈" .-> S1
    S0 -. "子任务卡死 / 跌倒告警" .-> S2
```

### 为什么要强制拆成三个不同频率的环？
- **System 2（1–10 Hz，周期 100–1000ms）**：物理世界的高层语义状态变化很慢（“杯子还在桌上”、“抽屉还没关”），不需要 200Hz 重复推理，把宝贵算力留给十亿至百亿级 VLM 做开放世界理解与长程记忆。
- **System 1（20–200 Hz，周期 5–50ms）**：手眼协调、物体滑移补偿、软体折叠需要毫秒级视觉-本体闭环，必须由轻量化 Action Expert（通常 100M–300M 参数）承担。
- **System 0（500–1000 Hz，周期 1–2ms）**：电机电流环、全身动力学平衡（WBC）与碰撞力矩急停属于**硬实时（Hard Real-Time）**，绝不能受 Python GC、GPU 显存抖动或网络丢包影响，必须用 C++/RTOS 死锁在底层控制器上。

---

## 二、大小脑接口设计的 4 条主流流派权衡

| 流派 | 跨层接口形式 | 代表系统 | 核心优势 | 核心短板与工程风险 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 显式语言子任务接口** | System 2 输出自然语言短句（如“拿起蓝色海绵”），条件化小脑 | [Physical Intelligence π0.5](https://www.pi.website/blog/pi05)、[Gemini Robotics ER + VLA](https://deepmind.google/models/gemini-robotics/) | 可解释性极强；可独立调试/替换大脑；天然复用海量互联网语言标注 | **语言带宽瓶颈**：文字很难精确描述连续 3D 几何（如“顺着纸箱边缘轻压 15°”） |
| **2. 连续隐向量接口（Latent Conditioning）** | VLM 中间层隐状态通过 Cross-Attention 直接喂给 200Hz 小脑 | [Figure Helix / Helix 02](https://www.figure.ai/news/helix-02) | 端到端梯度打通、信息无损、兼顾细粒度视觉几何与高层语义 | 黑盒难解释；大脑与小脑深度耦合，单独升级 VLM 底座需整体重训 |
| **3. 空间关键点 / 3D 值图接口** | System 2 输出 2D/3D 抓取点、Affordance 或关系关键点约束 | [VoxPoser](https://arxiv.org/abs/2307.05973)、[ReKep](https://arxiv.org/abs/2409.01652) | 强几何先验，近乎零样本泛化，无需大量真机微调 | 面对软体形变、遮挡与复杂双手接触力操作时，显式几何抽象迅速失效 |
| **4. 单体统一端到端（Monolithic）** | 单个统一大模型直接吃视觉语言吐出动作 Token 或连续动作 | 早期 [RT-2](https://arxiv.org/abs/2307.15818)、[π0-FAST](https://arxiv.org/abs/2501.09747) | 架构极简，Scaling Law 故事最性感 | 推理太慢（如自回归解码单 Chunk 达 ~750ms），难以直接进高频真机闭环 |

---

## 三、小脑动作专家（Action Expert）三大生成范式硬核对比

选定大小脑接口后，小脑到底用哪种生成头吐出连续动作？这是 2025–2026 算法架构师最常面对的选型题：

| 生成范式 | 代表工作 | 训练效率 | 端侧推理速度 | 动作平滑与多峰表达 | 工程选型结论 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Flow Matching（流匹配）** | [π0 / π0.5](https://arxiv.org/html/2410.24164v1)、[OpenPI](https://github.com/Physical-Intelligence/openpi) | 高 | **极快（5–10 步 ODE 积分，~50–100ms）** | **极佳**：向量场路径更直，天然支持 [RTC](https://arxiv.org/html/2506.07339v1) 前缀约束 | **2026 真机高频灵巧操作首选** |
| **Diffusion（DDPM/DDIM）** | [Diffusion Policy](https://arxiv.org/abs/2303.04137)、[DP3](https://arxiv.org/abs/2403.03954) | 中 | 中（DDIM 10–20 步） | 极佳，社区开源代码最丰富 | 中小规模任务、单任务快速验证极稳 |
| **Autoregressive + 压缩分词** | [FAST](https://arxiv.org/abs/2501.09747)、[OAT](https://arxiv.org/html/2602.04215v1) | **极高（FAST 提速 5x）** | 慢（逐 Token 串行解码，30–60 步） | 好，且与 LLM Next-Token 训练框架完全统一 | 适合超大规模预训练，但真机部署需配合投机解码/蒸馏提速 |

---

## 四、动作融合策略：如何避免相邻 Chunk 衔接打架？

当小脑以 10–20Hz 吐出长度为 $H$（例如未来 0.8 秒、共 40 步）的 Action Chunk 时，系统有三种执行策略：
1. **Receding Horizon（滚动时域截断）**：每次只执行前 $k$ 步（如前 8 步）就丢弃剩余动作、重新推理。缺点：若推理延迟大，等待新 Chunk 时会产生卡顿。
2. **Temporal Ensembling（时间集成加权）**：每个时间步把覆盖当前时刻的所有历史预测 Chunk 按指数衰减权重 $w_i = \exp(-m \cdot i)$ 加权平均。缺点：面对多模态分支（突然决定改从左边绕）时，加权平均会再次把两条合法轨迹平均成“撞上去”。
3. **Real-Time Chunking（RTC 前缀条件续写）**：在异步后台推理新 Chunk 时，直接把正在执行的前缀作为硬条件锁定（详见 [03. 真机部署与延迟预算](03-sim2real-and-deploy.md)），是目前兼顾平滑度与反应速度的最优解。

---

## 五、2026 最难啃的硬骨头：长程具身记忆与防死循环

当前绝大多数 VLA 仍是**马尔可夫短视模型**（只输入当前帧或过去 1 秒画面），面对“擦三遍桌面”、“先找电池再装进遥控器”这类任务极易陷入无限循环。工程上正按 4 个层级逐步攻克：
1. **L1 工程兜底（外部有限状态机 + 进度追踪）**：用 System 2 定期输出结构化进度 JSON（已完成步骤列表），防止底层策略重复抓同一个物体。
2. **L2 视觉关键帧记忆池（Keyframe Memory Bank）**：按视觉特征变化率（而非固定时间间隔）抽帧压缩，保留几分钟前的关键操作证据（如“抽屉里放了什么”）。
3. **L3 多尺度具身记忆（Multi-Scale Embodied Memory）**：如 [Physical Intelligence 记忆研究](https://www.pi.website/download/Mem.pdf)，同时维护高频短窗口与低频压缩长记忆，端到端训练跨分钟检索能力。
4. **L4 失败检测与自恢复（Failure Detection & Recovery）**：专门训练一个轻量级 Critic/进度评估头——一旦发现连续 3 秒任务进度值不增反降（卡死/掉落），立刻触发 System 2 重规划或调用专门的恢复子策略。
