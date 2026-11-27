# 03. FAST 动作分词 & Real-Time Chunking (RTC)：打破训练与真机延迟双墙

- **原论文**：[FAST (arXiv:2501.09747)](https://arxiv.org/abs/2501.09747) ｜ [RTC (arXiv:2506.07339)](https://arxiv.org/html/2506.07339v1) ｜ [RTC Blog](https://www.pi.website/research/real_time_chunking)
- **所属层级**：L3 → L4 真机实时部署必修

## 1. 两道卡死大参数 VLA 的工程墙
- **训练墙（离散分词失效）**：高频连续动作（50Hz）相邻两帧几乎一样，传统逐维分桶会产生大量高度冗余的重复 Token，导致自回归 VLA 极难收敛。
- **部署墙（异步块间跳变）**：十亿级 VLA 单次推理动辄 100–200ms，期间物理世界已经变了。同步等推理会“走一步顿一下”；朴素异步切换新旧 Chunk 则会因位姿断层引发剧烈抖动甚至撞机。

## 2. 核心破局机制
- **FAST（Frequency-space Action Sequence Tokenization）**：把连续动作序列先做 **离散余弦变换（DCT）** 压到频域，再做字节对编码（BPE）压缩。类似 JPEG 压缩图片，去除了高频时间冗余，使自回归 VLA（如 π0-FAST）**训练算力需求直降 5 倍**并能攻克叠衣等高难灵巧任务。
- **RTC（Real-Time Chunking）**：不改模型训练，直接在推理期用 **Inpainting（图像补全式前缀约束）** 解决异步衔接——当 Chunk 1 正在执行时，后台开始用最新画面生成 Chunk 2，但强行锁死“Chunk 1 尚未执行完、已承诺发给电机的那段前缀”，让流匹配模型从前缀末端平滑续写后续动作。

## 3. 工程权衡与 2026 后续演进
- **FAST 的硬伤**：训练快 5 倍，但推理时必须用完整 2B 语言主干逐个自回归解码 30–60 个 Token，单 Chunk 耗时高达 ~750ms（对比 300M Flow Action Expert 仅 ~100ms）。
- **2026 演进**：分词侧出现了保证任意序列合法可解码的 [OAT (arXiv:2602.04215)](https://arxiv.org/html/2602.04215v1)；部署侧 RTC 进一步衍生出预测式优化 [FutureRTC](https://arxiv.org/html/2607.24008v1) 与流式加速框架 [FASTER](https://arxiv.org/html/2603.19199v1)。
