# Lab 04：手写 1000Hz System 0 确定性安全护栏

- **配套可运行脚本**：[`code/lab04_system0_safety_shield.py`](code/lab04_system0_safety_shield.py)
- **对应架构章节**：[02-02 大小脑协同](../02-system-architecture/02-brain-and-cerebellum.md) ｜ [06-03 控制与学习策略融合](../06-role-playbooks/03-robotics-control.md)

## 4 重硬件保护铁律
`System0SafetyShield` 用确定性代码实现了 Watchdog 超时悬停、外部力矩超限柔顺退让、硬限位钳位与速度斜坡限幅（Slew-Rate Limiting）。
