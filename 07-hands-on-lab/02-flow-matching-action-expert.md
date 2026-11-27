# Lab 02：手写 Flow Matching Action Expert（π0 风格连续动作专家）

- **配套可运行脚本**：[`code/lab02_flow_matching_vla.py`](code/lab02_flow_matching_vla.py)
- **对应架构章节**：[02-02 大小脑协同](../02-system-architecture/02-brain-and-cerebellum.md) ｜ [精读 π0/π0.5](../04-curated-radar/paper-deep-dives/02-pi0-and-pi05.md)

## 核心代码解析
1. **`compute_loss`**：在噪声 $x_0 \sim \mathcal{N}(0, I)$ 与目标动作块 $x_1$ 之间做线性插值，训练网络拟合条件速度场 $x_1 - x_0$。
2. **`sample_chunk`**：用仅 **8 步欧拉积分**直接生成平滑 16 步 Action Chunk，直观体会为什么 Flow Matching 比 100 步 DDPM 更适合真机高频控制。
