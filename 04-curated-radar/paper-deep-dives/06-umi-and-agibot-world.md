# 06. UMI & AgiBot World 深挖：手持“野外数采” vs 车队级数采工厂

- **原论文与仓库**：[UMI (arXiv:2402.10329)](https://arxiv.org/abs/2402.10329) ｜ [AgiBot World GitHub](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md) ｜ [AgiBotWorld-Alpha HF](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha)
- **所属层级**：L2 → L3 数据工程底座

## 1. 真机数据采集的两极路线
在数据决定上限的具身时代，行业分化出两种极具代表性的真实数据采集哲学：

| 维度 | 极简手持派：[UMI](https://umi-gripper.github.io/) | 车队工厂派：[AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md) |
| :--- | :--- | :--- |
| **核心硬件** | 3D 打印手持夹爪 + 鱼眼 GoPro 相机 + 两侧小镜子（提供隐式立体深度） | 成百台真实人形机器人 + 标准化场景工位 + 专职遥操作员与质检流水线 |
| **最大杀手锏** | **完全摆脱昂贵真机限制**，背个包就能去真实家庭、咖啡馆、商场采集极高多样性的“野外数据” | **零本体鸿沟（Zero Embodiment Gap）**，完整记录真机关节力矩、双臂全身协同与真实失败片段 |
| **隐蔽工程坑** | 强依赖视觉 SLAM 位姿追踪精度；无法采集复杂灵巧手多指力控与双足全身动力学 | 重资产投入（场地 + 车队折旧 + 人力），数据规模随人力线性增长 |

## 2. 工业界的真实取舍
- **初创小团队 / 科研实验室**：优先用 **UMI** 或低成本主从臂低成本快速验证场景多样性（如自变量机器人推出的 [QUANXTA Zero UMI 方案](https://x2robot.com/en/pages/quanxtazero)）。
- **重资本整机厂 / 基座大模型玩家**：用 **AgiBot World 式车队数采工厂**建立高保真、带完整力控与失败标注的核心底座，再与仿真合成数据和 UMI 野外数据混合共训。
