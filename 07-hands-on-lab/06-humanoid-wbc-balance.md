# Lab 06：双足人形全身抗推平衡控制（LIPM + System 0 WBC 实战）

- **配套可运行脚本**：[`code/lab06_humanoid_wbc_balance.py`](code/lab06_humanoid_wbc_balance.py)
- **对应架构章节**：[02-02 大小脑协同](../02-system-architecture/02-brain-and-cerebellum.md) ｜ [06-03 控制与学习策略融合](../06-role-playbooks/03-robotics-control.md)

## 核心验证内容
1. 构建 55kg 双足人形在质心高度 $0.92	ext{ m}$ 下的双轴倒立摆动力学模型（500Hz 步进，含力矩饱和 $\pm 120	ext{ Nm}$）；
2. 在 $0.4	ext{s}$ 时注入斜向强烈外力推搡（Pitch `+75 Nm`、Roll `-45 Nm`）；
3. 验证 System 0 确定性平衡控制器如何把被推歪的人形机器人快速拉回直立稳定态（`0.00°` 级收敛）。
