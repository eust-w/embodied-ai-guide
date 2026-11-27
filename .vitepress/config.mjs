import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'zh-CN',
  title: 'Embodied AI Guide',
  description: '具身智能全栈认知与玩家图谱：重认知、轻代码的中文开源电子书',
  base: '/embodied-ai-guide/',
  lastUpdated: true,
  srcExclude: ['**/node_modules/**', '**/video-scripts/**', '**/launch-kit/**'],
  themeConfig: {
    nav: [
      { text: '首页藏宝图', link: '/' },
      { text: '00 新手村', link: '/00-start-here/01-what-is-embodied' },
      { text: '01 路线之争', link: '/01-tech-debates/vla-vs-world-model' },
      { text: '02 硬核全栈', link: '/02-system-architecture/01-data-pipeline' },
      { text: '03 玩家图谱', link: '/03-company-teardowns/landscape-matrix' },
      { text: '04 买手精选', link: '/04-curated-radar/must-read-papers' },
      { text: '05 前沿月报', link: '/05-frontier-updates/2026-monthly-log' },
      { text: '06 角色实战', link: '/06-role-playbooks/01-software-infra' },
      { text: '07 代码实验室', link: '/07-hands-on-lab/README' }
    ],
    sidebar: [
      {
        text: '00. 新手村：建立全局观',
        items: [
          { text: '01. 具身智能的本质区别', link: '/00-start-here/01-what-is-embodied' },
          { text: '02. 黑话祛魅词典', link: '/00-start-here/02-jargon-buster' },
          { text: '03. 不同背景转行与入门路径', link: '/00-start-here/03-learning-roadmap' },
          { text: '04. 求职与面试硬核题库', link: '/00-start-here/04-interview-guide' },
          { text: '05. 分角色×分层次作战手册', link: '/00-start-here/05-role-playbooks' }
        ]
      },
      {
        text: '01. 路线之争：核心分歧与权衡',
        items: [
          { text: '端到端 VLA vs 世界模型', link: '/01-tech-debates/vla-vs-world-model' },
          { text: '仿真合成数据 vs 真机遥操作', link: '/01-tech-debates/sim-vs-real-data' },
          { text: '双足人形 vs 轮式双臂', link: '/01-tech-debates/humanoid-vs-wheeled' }
        ]
      },
      {
        text: '02. 硬核全栈：系统五脏六腑',
        items: [
          { text: '01. 多模态数据基建', link: '/02-system-architecture/01-data-pipeline' },
          { text: '02. 大小脑协同与记忆', link: '/02-system-architecture/02-brain-and-cerebellum' },
          { text: '03. 真机部署与延迟预算', link: '/02-system-architecture/03-sim2real-and-deploy' },
          { text: '04. 灵巧手、视触觉与功耗墙', link: '/02-system-architecture/04-hardware-constraints' }
        ]
      },
      {
        text: '03. 玩家图谱：全球 21 大公司逆向',
        items: [
          { text: '全球玩家全景对比矩阵', link: '/03-company-teardowns/landscape-matrix' },
          { text: '海外 · Physical Intelligence (π)', link: '/03-company-teardowns/overseas/physical-intelligence' },
          { text: '海外 · Figure AI', link: '/03-company-teardowns/overseas/figure-ai' },
          { text: '海外 · Skild AI', link: '/03-company-teardowns/overseas/skild-ai' },
          { text: '海外 · Tesla Optimus', link: '/03-company-teardowns/overseas/tesla-optimus' },
          { text: '海外 · Boston Dynamics Atlas', link: '/03-company-teardowns/overseas/boston-dynamics' },
          { text: '海外 · 1X Technologies NEO', link: '/03-company-teardowns/overseas/1x-technologies' },
          { text: '海外 · Google DeepMind Robotics', link: '/03-company-teardowns/overseas/google-deepmind-robotics' },
          { text: '海外 · Agility Robotics Digit', link: '/03-company-teardowns/overseas/agility-robotics' },
          { text: '海外 · Apptronik Apollo 2', link: '/03-company-teardowns/overseas/apptronik' },
          { text: '海外 · Sanctuary AI', link: '/03-company-teardowns/overseas/sanctuary-ai' },
          { text: '国内 · 宇树科技 Unitree', link: '/03-company-teardowns/china/unitree' },
          { text: '国内 · 智元机器人 AgiBot', link: '/03-company-teardowns/china/agibot' },
          { text: '国内 · 银河通用 Galbot', link: '/03-company-teardowns/china/galbot' },
          { text: '国内 · 星动纪元 ROBOTERA', link: '/03-company-teardowns/china/robot-era' },
          { text: '国内 · 自变量机器人 X Square', link: '/03-company-teardowns/china/x-square-robot' },
          { text: '国内 · 星海图 Galaxea AI', link: '/03-company-teardowns/china/galaxea' },
          { text: '国内 · 逐际动力 LimX Dynamics', link: '/03-company-teardowns/china/limx-dynamics' },
          { text: '国内 · 傅利叶智能 Fourier', link: '/03-company-teardowns/china/fourier' },
          { text: '国内 · 千寻智能 Spirit AI', link: '/03-company-teardowns/china/spirit-ai' },
          { text: '国内 · 优必选 UBTECH', link: '/03-company-teardowns/china/ubtech' },
          { text: '国内 · 乐聚智能 Leju KUAVO', link: '/03-company-teardowns/china/leju' }
        ]
      },
      {
        text: '06. 角色专属实战手册（L2/L3 零重叠）',
        items: [
          { text: '01. 软件 / Data Infra 实战', link: '/06-role-playbooks/01-software-infra' },
          { text: '02. CV / LLM / VLA 算法实战', link: '/06-role-playbooks/02-ml-vla-engineer' },
          { text: '03. 控制与学习型策略融合', link: '/06-role-playbooks/03-robotics-control' },
          { text: '04. 产品 / 创始人 / 投资人尽调', link: '/06-role-playbooks/04-pm-founder-investor' },
          { text: '05. 高校硕博低预算突围', link: '/06-role-playbooks/05-student-researcher' }
        ]
      },
      {
        text: '07. 架构师代码实战实验室',
        items: [
          { text: '实验室总览', link: '/07-hands-on-lab/README' },
          { text: 'Lab 01 时间同步与 6D 旋转', link: '/07-hands-on-lab/01-data-sync-and-6d-rotation' },
          { text: 'Lab 02 Flow Matching 动作专家', link: '/07-hands-on-lab/02-flow-matching-action-expert' },
          { text: 'Lab 03 RTC 异步平滑调度', link: '/07-hands-on-lab/03-rtc-async-deployment' },
          { text: 'Lab 04 System 0 安全护栏', link: '/07-hands-on-lab/04-system0-safety-and-wbc' },
          { text: 'Lab 05 人形全栈运行时总装', link: '/07-hands-on-lab/05-end-to-end-humanoid-blueprint' },
          { text: 'Lab 06 双足全身抗推平衡', link: '/07-hands-on-lab/06-humanoid-wbc-balance' },
          { text: 'Lab 07 真机 P99 延迟压测', link: '/07-hands-on-lab/07-vla-latency-profiler' }
        ]
      },
      {
        text: '04. 买手级精选 & 05. 前沿月报',
        items: [
          { text: 'L1 → L4 渐进式进阶总纲', link: '/04-curated-radar/progressive-curriculum' },
          { text: '10 大方向里程碑论文全景', link: '/04-curated-radar/must-read-papers' },
          { text: '精读 · 01 Diffusion Policy & ACT', link: '/04-curated-radar/paper-deep-dives/01-diffusion-policy-and-act' },
          { text: '精读 · 02 π0 → π0.5 架构与共训', link: '/04-curated-radar/paper-deep-dives/02-pi0-and-pi05' },
          { text: '精读 · 03 FAST 分词 & RTC 部署', link: '/04-curated-radar/paper-deep-dives/03-fast-and-rtc' },
          { text: '精读 · 04 V-JEPA 2 & Cosmos', link: '/04-curated-radar/paper-deep-dives/04-vjepa2-and-world-models' },
          { text: '精读 · 05 ASAP & HumanPlus', link: '/04-curated-radar/paper-deep-dives/05-asap-real2sim2real' },
          { text: '精读 · 06 UMI & AgiBot World', link: '/04-curated-radar/paper-deep-dives/06-umi-and-agibot-world' },
          { text: '精读 · 07 VoxPoser & ReKep', link: '/04-curated-radar/paper-deep-dives/07-voxposer-and-rekep' },
          { text: '精读 · 08 GelSight & 触觉盲操', link: '/04-curated-radar/paper-deep-dives/08-gelsight-and-tactile-dexterity' },
          { text: '精读 · 09 长程记忆 & 次优数据', link: '/04-curated-radar/paper-deep-dives/09-embodied-memory-and-long-horizon' },
          { text: '精读 · 10 NaVILA & Mobile ALOHA', link: '/04-curated-radar/paper-deep-dives/10-navila-and-mobile-manipulation' },
          { text: '开源框架与避坑指南', link: '/04-curated-radar/open-source-picks' },
          { text: '2026 前沿月报', link: '/05-frontier-updates/2026-monthly-log' }
        ]
      }
    ],
    socialLinks: [
      { icon: 'github', link: 'https://github.com/eust-w/embodied-ai-guide' }
    ],
    search: { provider: 'local' }
  }
})
