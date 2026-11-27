# 07. 具身智能架构师实战实验室（Hands-On Engineering Labs）

> **核心原则**：从“看懂概念”到“独立构建 AGI 人形机器人系统”之间，隔着亲手写下**时间同步对齐、6D 旋转表示、Flow Matching Action Expert、RTC 异步前缀约束、以及 System 0 安全护栏**的每一行核心代码。
> 本实验室提炼出 **7 个自包含、零冗余、可直接跑通验证的架构级最小核心模块（Minimal Core Implementations）**。

## 7 大渐进式硬核实验（L2 奠基 → L4 系统架构师）

| 实验 | 对应系统层级 | 核心手写代码（可运行） | 解决的真实工程生死线 |
| :--- | :--- | :--- | :--- |
| **[Lab 01](01-data-sync-and-6d-rotation.md)** | 数据基建层 | [`lab01_sync_and_6d.py`](code/lab01_sync_and_6d.py) | 修复 65ms 视觉-关节相位差 + 6D 连续旋转转换 + 1%–99% 分位数归一化 |
| **[Lab 02](02-flow-matching-action-expert.md)** | 小脑模型层 | [`lab02_flow_matching_vla.py`](code/lab02_flow_matching_vla.py) | PyTorch 实现 **Flow Matching Action Expert** 训练与 8 步 ODE 采样 |
| **[Lab 03](03-rtc-async-deployment.md)** | 实时部署层 | [`lab03_rtc_async_scheduler.py`](code/lab03_rtc_async_scheduler.py) | **Real-Time Chunking (RTC)** 异步双缓冲 + 已承诺前缀锁死平滑续写 |
| **[Lab 04](04-system0-safety-and-wbc.md)** | 脊髓安全层 | [`lab04_system0_safety_shield.py`](code/lab04_system0_safety_shield.py) | 1000Hz **System 0 安全护栏**（限位/斜坡/阻抗柔顺/看门狗熔断） |
| **[Lab 05](05-end-to-end-humanoid-blueprint.md)** | 整机架构师 | [`lab05_humanoid_runtime_loop.py`](code/lab05_humanoid_runtime_loop.py) | 把 System 2 + System 1 (RTC) + System 0 串成完整 **AGI 人形闭环架构** |
| **[Lab 06](06-humanoid-wbc-balance.md)** | 双足运控层 | [`lab06_humanoid_wbc_balance.py`](code/lab06_humanoid_wbc_balance.py) | 55kg 双足人形倒立摆抗推恢复控制（System 0 WBC 实战） |
| **[Lab 07](07-vla-latency-profiler.md)** | 性能压测层 | [`lab07_vla_latency_profiler.py`](code/lab07_vla_latency_profiler.py) | 真机部署全链路 P50/P95/P99 尾延迟压测与 100ms 超时审计 |
