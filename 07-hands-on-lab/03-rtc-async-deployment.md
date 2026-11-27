# Lab 03：手写 Real-Time Chunking (RTC) 异步平滑调度器

- **配套可运行脚本**：[`code/lab03_rtc_async_scheduler.py`](code/lab03_rtc_async_scheduler.py)
- **对应架构章节**：[02-03 真机部署与延迟预算](../02-system-architecture/03-sim2real-and-deploy.md) ｜ [精读 FAST & RTC](../04-curated-radar/paper-deep-dives/03-fast-and-rtc.md)

## 运行结果对比
脚本对比了“朴素异步硬切换”与“RTC 锁定已承诺前缀 + 平滑过渡续写”的加速度跳变（Max Jerk Jump），直观量化了 RTC 如何压平 100ms 延迟带来的块间冲击。
