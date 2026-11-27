# 02. 黑话祛魅词典：10 分钟看穿具身智能高频术语

> **阅读方式**：不要背定义。每个术语只记三件事——**它解决什么痛点、工程上怎么实现、最容易被营销话术误导的点是什么**。

## 1. VLA（Vision-Language-Action，视觉-语言-动作模型）
- **人话翻译**：把看图说话的多模态大模型（VLM）改造成“看图听指令、直接输出机械臂动作”的模型。
- **工程真相**：VLA 通常复用互联网预训练的 VLM 作为骨干保留语义理解能力，再接一个专门输出连续动作轨迹的动作头（Action Expert，如流匹配 Flow Matching 或扩散模型），典型代表包括 [Physical Intelligence π0 / π0.5](https://www.pi.website/blog/pi05)、[Figure Helix](https://www.figure.ai/news/helix) 以及开源的 [NVIDIA Isaac GR00T N1.6](https://nvidianews.nvidia.com/news/nvidia-releases-new-physical-ai-models-as-global-partners-unveil-next-generation-robots) 与 [智元 GO-1](https://huggingface.co/agibot-world/GO-1)。
- **常见误区**：以为只要叫 VLA 就“全自动泛化”。实际上，纯靠单一场景微调的 VLA 换个桌子高度就可能失效，泛化高度依赖预训练数据的多样性与共训策略。

## 2. World Model（世界模型）与 WAM（World Action Model）
- **人话翻译**：让模型在“脑子里”模拟物理世界——给定当前画面和某个动作，预测下一秒物理世界会变成什么样。
- **工程真相**：在具身领域，世界模型（如 [NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/)）主要有两大工程用途：①作为**神经仿真器**生成海量合成视频与轨迹数据；②作为 **World Action Model (WAM)** 骨干，将物理动力学预测与策略学习结合。
- **常见误区**：把“能生成逼真视频的模型”直接等同于“懂物理规律的世界模型”。视觉逼真（像素像）不等于物理一致（碰撞、重力、接触力正确）。

## 3. Sim2Real（仿真到现实迁移）
- **人话翻译**：在电脑里的虚拟物理引擎（如 [NVIDIA Isaac Lab](https://github.com/isaac-sim/IsaacLab)）把机器人练到满级，再把策略权重拷到真机上跑。
- **工程真相**：目前在**双足/四足运动控制（Locomotion）**上 Sim2Real 已经极度成熟（结合域随机化 Domain Randomization），但在**柔性物体与精细灵巧操作（Manipulation）**上，仿真引擎对摩擦、形变、光学反射的建模误差（Sim2Real Gap）依然巨大。

## 4. Teleoperation（遥操作）
- **人话翻译**：人类操作员戴 VR 头显、穿动捕服或推主从机械臂（Leader-Follower），手把手教机器人干活，顺便录下高质量“画面 + 动作”数据。
- **工程真相**：遥操作是目前灵巧操作最核心的高质量真机数据来源（例如 [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World/blob/main/README.md) 大规模真机数据集与 [Hugging Face LeRobot](https://github.com/huggingface/lerobot) 生态中的低成本主从臂）。痛点在于人力成本高、数据吞吐受物理时间限制。

## 5. System 1 / System 2（大小脑协同）
- **人话翻译**：大脑（System 2）负责慢思考“先拿抹布再擦水”，小脑（System 1）负责高频肌肉反射“手腕以 200Hz 微调角度别碰倒杯子”。
- **工程真相**：大模型参数太大，单次推理往往 100ms–500ms，根本扛不住实时闭环控制。因此工业界普遍走向**异步解耦架构**（如 [Figure Helix](https://www.figure.ai/news/helix) 的双系统设计）：VLM 低频输出高层意图/隐状态，小脑策略高频消费该状态并输出连续动作。

## 6. Action Chunking & Flow Matching（动作块与流匹配）
- **人话翻译**：不一步一步预测动作，而是一次性吐出未来 0.5–1 秒的一整段平滑动作序列（Action Chunk），并利用流匹配（Flow Matching）比传统扩散模型更快地去噪生成连续动作。
- **工程真相**：直接回归单步动作会遇到“多模态平均灾难”（左手绕或右手绕取平均变成撞上去），而 Action Chunking + Flow Matching/Diffusion 能表达多峰分布并显著降低高频抖动（见 [π0 论文](https://arxiv.org/html/2410.24164v1)）。

## 7. Cross-Embodiment（跨本体泛化）
- **人话翻译**：用 10 种不同构型机器人（单臂、双臂、轮式、人形）的数据一起训同一个大脑，让模型能迁移到新硬件上。
- **工程真相**：这是 [Skild AI 的 Omni-Bodied 路线](https://www.skild.ai/blogs/building-the-general-purpose-robotic-brain) 与 [Physical Intelligence](https://www.pi.website/blog/pi05) 的核心赌注之一，难点在于统一不同自由度、相机视角和传感器坐标系。
