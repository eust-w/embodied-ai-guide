# Lab 01：时间同步对齐、静止帧裁剪与 6D 旋转表示实战

- **配套可运行脚本**：[`code/lab01_sync_and_6d.py`](code/lab01_sync_and_6d.py)
- **对应架构章节**：[02-01 多模态数据基建](../02-system-architecture/01-data-pipeline.md)

## 你将亲手验证的 4 个生产级组件
1. **`rotmat_to_6d` / `rot6d_to_rotmat`**：实现 3D 旋转矩阵与连续 6D 旋转之间的无奇异双向转换（含 Gram-Schmidt 正交化恢复）。
2. **`align_camera_to_joints`**：模拟 30Hz 滞后 65ms 的相机图像与 200Hz 关节编码器，将关节状态精确插值到相机真实曝光瞬间。
3. **`trim_idle_frames`**：自动识别并裁剪遥操作员发呆停顿的连续零增量帧。
4. **`quantile_normalize`**：验证存在 50.0 异常传感器尖峰时，1%–99% 分位数归一化如何保住正常动作动态范围。
