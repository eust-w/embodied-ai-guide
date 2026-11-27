# Lab 05：AGI 人形机器人全栈运行时总装（System 2 + System 1 RTC + System 0）

- **配套可运行脚本**：[`code/lab05_humanoid_runtime_loop.py`](code/lab05_humanoid_runtime_loop.py)
- **目标**：在 1ms 步进主循环中跑通 **5Hz 大脑任务推进 + 50Hz 小脑 RTC 动作块生成 + 1000Hz 脊髓安全护栏与碰撞柔顺恢复** 的完整闭环，并支持直接替换为 OpenPI / GR00T / MuJoCo / Isaac Lab 工业栈。
