# 02. 大小脑协同：慢思考（VLM）与快执行（低延迟控制）

> **核心命题**：大模型太慢，小模型太傻。大小脑协同的本质是在**语义泛化**与**实时闭环控制**之间切出最合理的异步接口。

```mermaid
flowchart TB
    U["人类自然语言指令"] --> B["大脑 System 2 (VLM, 1-10Hz)<br/>场景理解 / 长程拆解 / 异常重规划"]
    B -->|语义子任务 / 连续隐向量| C["小脑 System 1 (Action Policy, 20-200Hz)<br/>多视角高频观测 -> Action Chunk"]
    C --> W["底层全身控制 WBC / 关节伺服 (500-1000Hz)"]
    W -->|力矩与关节状态反馈| C
    W -->|任务失败/阻塞信号| B
```

## 本章撰写大纲
1. **接口设计的三条流派**：自然语言子任务接口（如 [π0.5](https://www.pi.website/blog/pi05)） vs 连续隐空间接口（如 [Figure Helix](https://www.figure.ai/news/helix)） vs 单体端到端。
2. **异步推理与动作融合（Temporal Ensembling）**：如何在大模型还没算完下一帧时，保证机械臂丝滑不卡顿？
3. **长程记忆难题**：具身智能如何记住“刚才已经把杯子放进柜子了”？（参考 [Physical Intelligence 多尺度具身记忆研究](https://www.pi.website/download/Mem.pdf)）。
