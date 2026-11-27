# Embodied AI Guide: Full-Stack Mental Models & Global Player Teardowns

[简体中文](README.md) | **English**

> **Cognition-first, code-light.** Instead of dumping 500 uncurated paper links, this open-source e-book gives engineers, researchers, and builders **HD system architecture diagrams, sharp technical trade-offs, and 5-dimension reverse-engineered teardowns of 21 leading Western & Chinese robotics companies (10 Overseas + 11 China).**

[![Style](https://img.shields.io/badge/Focus-Architecture%20%26%20Trade--offs-0EA5E9)](#)
[![Teardowns](https://img.shields.io/badge/Player%20Teardowns-10%20Global%20%2B%2011%20China-F59E0B)](03-company-teardowns/landscape-matrix.md)
[![Visuals](https://img.shields.io/badge/Original%20SVGs-10%20Architecture%20Diagrams-10B981)](#visual-architecture-highlights)
[![Updated](https://img.shields.io/badge/Tracker-2026%20Active-8B5CF6)](05-frontier-updates/2026-monthly-log.md)

![Embodied AI Guide Full-Stack Panorama](assets/embodied-ai-panorama.svg)

---

## Why This Repo Exists

Most `awesome-embodied-ai` repos are link graveyards. **Embodied AI Guide** is written for **every role and mastery level** (from L1 newcomers to L3 system architects & investors) with three strict principles:

1. **System Trade-offs Over Hype**: Every debate—End-to-End VLA vs. World Models, Sim vs. Real Teleop, Humanoid vs. Wheeled Dual-Arm—is broken down into latency budgets, data costs, failure modes, and ROI.
2. **Rare Dual-Market Teardowns (21 Companies)**: Deep, standardized 5-dimension analyses covering both **10 Western leaders** (Physical Intelligence, Google DeepMind, Figure AI, Skild AI, Tesla Optimus, Boston Dynamics, Agility Robotics, Apptronik, Sanctuary AI, 1X) and **11 top Chinese players** (Unitree, AgiBot, Galbot, ROBOTERA, X Square Robot, Galaxea AI, LimX Dynamics, Fourier, Spirit AI, UBTECH, Leju).
3. **Role × Level Playbooks**: Tailored learning tracks for Software/Infra, CV/LLM, Controls/Robotics, Product/Investors, and Students.

---

## Visual Architecture Highlights

- **Full-Stack Panorama**: [`assets/embodied-ai-panorama.svg`](assets/embodied-ai-panorama.svg)
- **Global Strategy Four-Quadrant Map**: [`assets/company-quadrant.svg`](assets/company-quadrant.svg)
- **VLA vs. World Model Convergence**: [`assets/vla-vs-world-model.svg`](assets/vla-vs-world-model.svg)
- **Humanoid vs. Wheeled ROI**: [`assets/humanoid-vs-wheeled-roi.svg`](assets/humanoid-vs-wheeled-roi.svg)
- **4-Layer Data Pyramid & Pipeline**: [`assets/data-pyramid-pipeline.svg`](assets/data-pyramid-pipeline.svg)
- **System 2 / System 1 / System 0 Control Loop**: [`assets/brain-cerebellum-loop.svg`](assets/brain-cerebellum-loop.svg)
- **200ms Latency Budget & Real-Time Chunking (RTC)**: [`assets/rtc-latency-budget.svg`](assets/rtc-latency-budget.svg)
- **Hardware Impossible Triangle & End-Effector Tiers**: [`assets/hardware-impossible-triangle.svg`](assets/hardware-impossible-triangle.svg)
- **2022–2026 10-Pillar Paper Evolution Map**: [`assets/embodied-paper-evolution.svg`](assets/embodied-paper-evolution.svg)
- **6 Seminal Paper Deep-Dives Puzzle**: [`assets/paper-deep-dives-map.svg`](assets/paper-deep-dives-map.svg)

---

## Table of Contents (Full Book in Chinese + Bilingual Terms)

- **00. Start Here**: [What Is Embodied AI](00-start-here/01-what-is-embodied.md) · [Jargon Buster](00-start-here/02-jargon-buster.md) · [Learning Roadmap](00-start-here/03-learning-roadmap.md) · [Interview Prep](00-start-here/04-interview-guide.md) · [Role × Level Playbooks](00-start-here/05-role-playbooks.md)
- **01. Tech Debates**: [VLA vs. World Model](01-tech-debates/vla-vs-world-model.md) · [Sim vs. Real Data](01-tech-debates/sim-vs-real-data.md) · [Humanoid vs. Wheeled](01-tech-debates/humanoid-vs-wheeled.md)
- **02. System Architecture**: [Data Pipeline](02-system-architecture/01-data-pipeline.md) · [Brain & Cerebellum](02-system-architecture/02-brain-and-cerebellum.md) · [Sim2Real & Deployment](02-system-architecture/03-sim2real-and-deploy.md) · [Hardware Constraints](02-system-architecture/04-hardware-constraints.md)
- **03. Company Teardowns (21 Players)**: [Global Matrix](03-company-teardowns/landscape-matrix.md) · [Overseas (10)](03-company-teardowns/overseas/README.md) · [China (11)](03-company-teardowns/china/README.md)
- **04. Curated Radar & 05. 2026 Frontier Log**: [L1→L4 Progressive Curriculum](04-curated-radar/progressive-curriculum.md) · [10-Pillar Milestone Papers](04-curated-radar/must-read-papers.md) · [10 Paper Deep-Dives](04-curated-radar/paper-deep-dives/README.md) · [Open-Source Picks](04-curated-radar/open-source-picks.md) · [2026 Monthly Log](05-frontier-updates/2026-monthly-log.md)

---

- **06. Zero-Overlap Role Playbooks (L2/L3 Deep Dives)**: [Software & Data Infra](06-role-playbooks/01-software-infra.md) · [ML/VLA Engineers](06-role-playbooks/02-ml-vla-engineer.md) · [Robotics Controls](06-role-playbooks/03-robotics-control.md) · [PMs, Founders & Investors](06-role-playbooks/04-pm-founder-investor.md) · [Students & Researchers](06-role-playbooks/05-student-researcher.md)

---

- **07. Hands-On Architect Labs (Runnable Python/PyTorch Core)**: [Labs Overview](07-hands-on-lab/README.md) · [Lab 01 Time-Sync & 6D Rot](07-hands-on-lab/01-data-sync-and-6d-rotation.md) · [Lab 02 Flow Matching VLA](07-hands-on-lab/02-flow-matching-action-expert.md) · [Lab 03 RTC Scheduler](07-hands-on-lab/03-rtc-async-deployment.md) · [Lab 04 System 0 Safety Shield](07-hands-on-lab/04-system0-safety-and-wbc.md) · [Lab 05 End-to-End Humanoid Loop](07-hands-on-lab/05-end-to-end-humanoid-blueprint.md) · [Lab 06 Humanoid Balance WBC](07-hands-on-lab/06-humanoid-wbc-balance.md) · [Lab 07 P99 Latency Profiler](07-hands-on-lab/07-vla-latency-profiler.md)

---

## Contribute & Debate

We welcome field engineers to challenge claims, submit real-robot pitfalls, or help expand English translations! See [CONTRIBUTING.md](CONTRIBUTING.md).
