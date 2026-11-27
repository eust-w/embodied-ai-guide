# Google DeepMind Robotics (Gemini Robotics) 技术栈逆向拆解

> **更新时间**：2026-11-27 ｜ **所属阵营**：海外先锋 ｜ **核心标签**：`Gemini Robotics 2.5` `ER 2 云端推理` `MuJoCo 生态`

## 1. 核心定位与赌注
[Google DeepMind Robotics](https://deepmind.google/models/gemini-robotics/) 是全球科技巨头中把**旗舰多模态基础模型（Gemini）向物理世界延伸最彻底**的玩家。
- **核心赌注**：不造整机，赌的是“**最强通用多模态基础模型 + 具身空间推理（Embodied Reasoning）+ 云/端协同 API**”最终会成为全球机器人硬件厂商的通用大脑底座，配合自家的 [MuJoCo / MuJoCo Warp](https://github.com/google-deepmind/mujoco_playground) 仿真生态掌握标准话语权。

## 2. 近期前沿探索（2025–2026）
- **2025 年 3 月 — [Gemini Robotics & ER](https://deepmind.google/blog/gemini-robotics-brings-ai-into-the-physical-world/)**：正式发布双模型体系——直接输出动作的 VLA（Gemini Robotics）与专注空间/物理推理的大脑（Gemini Robotics-ER），并于 6 月推出面向本地低延迟部署的 [Gemini Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/)。
- **2025 年 9 月 — [Gemini Robotics 1.5](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world/)**：打通物理世界智能体（Physical Agent）推理与工具调用能力（2026 年 4 月演进至 [ER 1.6](https://deepmind.google/blog/gemini-robotics-er-1-6/)）。
- **2026 年 7 月 — [Gemini Robotics 2 & ER 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)**：将模型能力从桌面双臂拓展至**全身智能（Whole-Body Intelligence）**，并于 2026 年 10 月将 [Gemini Robotics ER 2 上线 Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/gemini-robotics-embodied-reasoning-2-is-now-available-on-google-cloud)。
- **2026 年 11 月 — [Gemini Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)**：进一步加速真实世界通用物理智能的落地，同时与 Boston Dynamics 围绕新一代电动 Atlas 展开深度合作。

## 3. 技术与数据路线
- **双模型分层哲学**：明确区分 **ER（Embodied Reasoning，慢思考与空间-时间视频理解，支持调用搜索等工具）** 与 **VLA（高速灵巧执行，提供端侧部署版）**，跨固定机械臂到全尺寸人形泛化。
- **底层生态闭环**：手握顶级多模态预训练底座 + 开源物理引擎 [MuJoCo / MuJoCo Playground 1.0](https://github.com/google-deepmind/mujoco_playground/discussions/383)，形成从云端 API 到仿真器再到头部整机伙伴（如 Boston Dynamics）的完整纵深。

## 4. 商业化与开源策略
- **商业化路径**：通过 Google Cloud 开放具身推理模型（如 ER 2）与精选机器人主机厂（OEM）深度合作，走“云端 AI 底座 + 生态赋能”路线。
- **开源策略**：开源仿真基础设施（MuJoCo、MuJoCo Warp、MuJoCo Playground、Menagerie），但核心 Gemini Robotics 权重闭源，通过 API 与战略合作开放。

## 5. 护城河与潜在风险
- **核心护城河**：无可匹敌的多模态基础模型研发实力、TPU 集群算力优势，以及 Google Cloud 的全球企业级分发渠道。
- **潜在风险**：
  1. **商业落地节奏与硬件距离**：大厂研究团队历史上常面临“技术领先但商业化推进慢于垂直整机初创公司”的挑战；
  2. **客户粘性竞争**：在机器人开发生态中需直面 NVIDIA（Cosmos + GR00T + Isaac）与开源社区（OpenPI / LeRobot）的双重夹击。
