# Lab 07：端到端 VLA 真机部署 P50/P95/P99 延迟压测基准

- **配套可运行脚本**：[`code/lab07_vla_latency_profiler.py`](code/lab07_vla_latency_profiler.py)
- **对应架构章节**：[02-03 真机部署与延迟预算](../02-system-architecture/03-sim2real-and-deploy.md)

## 核心洞察
在真机工程里，**平均延迟（Mean/P50）骗人，P99 尾延迟才决定撞不撞机**。本压测脚本定量对比了两种真实架构：
- **`naive_cloud_python`**：Python PIL 缩放 + 办公 Wi-Fi 长尾抖动 + 未编译 FP16 模型；
- **`edge_hybrid`**：CUDA 零拷贝预处理 + 有线/专属局域网 + TensorRT FP8 量化。
