# 08. GelSight360 / Digit 360 & 触觉盲操深挖：打破纯视觉操作的天花板

- **原论文与发布**：[GelSight360 (arXiv:2304.04268)](https://arxiv.org/html/2304.04268v1) ｜ [GelSight FlexiRay (arXiv:2411.18979)](https://arxiv.org/html/2411.18979v1) ｜ [Digit 360](https://www.gelsight.com/gelsight-and-meta-ai-introduce-digit-360-tactile-sensor/) ｜ [Tactile Dexterity (arXiv:2401.12496)](https://arxiv.org/html/2401.12496v2)
- **所属层级**：L3 → L4 灵巧手与视触觉融合

## 1. 为什么纯视觉 VLA 在精密装配里一定会撞墙？
在插拔线束、手内旋转螺母、抓握易碎或光滑透明物体时，机械手自身会挡住摄像头视线，而且视觉像素**看不到静摩擦力的临界滑移瞬间**。

## 2. 视触觉（Camera-Based Tactile）的核心突破
- **把触觉变成“高分辨率图像”**：以 GelSight / Digit 系列为代表，在硅胶弹性体背后藏一颗微型相机与多色 LED，接触时的微米级形变直接转化为 RGB 纹理图像，天然复用现代 CNN/ViT 视觉编码器。
- **从平面到全向指尖与柔性体**：[GelSight360](https://arxiv.org/html/2304.04268v1) 与 Meta AI 联合推出的 [Digit 360](https://www.gelsight.com/gelsight-and-meta-ai-introduce-digit-360-tactile-sensor/) 突破了早期平面传感器只能“指腹垂直按压”的局限，实现类人指尖的全向接触力与微几何感知。
- **盲操验证**：[Tactile Dexterity (2024)](https://arxiv.org/html/2401.12496v2) 证明，仅凭多指触觉反馈（无视觉输入）即可在仿真与真机中完成复杂物体搜寻与手内重定向。

## 3. 工业量产的 3 个现实坑点
1. **弹性体表皮耐磨寿命**：高频工业摩擦几千次后硅胶涂层极易磨损、划伤，导致图像特征分布漂移；
2. **Sim2Real 触觉仿真难**：真实硅胶的非线性剪切形变与光学反射很难在物理引擎中高速精确仿真；
3. **五指布线与带宽墙**：5 根手指塞入 5 路高帧率微型相机视频流，对灵巧手关节走线可靠性与机载带宽都是严峻考验。
