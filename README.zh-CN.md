# Baoyan Program Research Skill

这是一个用于保研信息调查的 Codex / Agent Skill。它面向各专业通用场景，
帮助 Agent 从候选人背景出发，核验官方通知，整理高校、院系、科研院所和就业
导向项目，并输出隐私安全的 CSV。

主 README 见 [README.md](README.md)。

## 核心边界

- 官方通知优先，聚合网站和论坛只作为线索。
- 不编造名额、薪资、就业去向和日期。
- 当前年度未发布时，用近三年官网通知作时间窗口参考。
- 本校往届去向只做脱敏聚合，不输出学生姓名。
- 公开仓库不包含真实简历、证书、往届原表或本地路径。

## 适用任务

- “帮我按某个专业调查推免夏令营和预推免院校。”
- “本着海投原则，全国范围做宽覆盖。”
- “把本校往届成功去向作为希望判断字段。”
- “整理 CSV，保留官网链接、报名截止、活动时间和核验状态。”
- “发布前检查不要泄露隐私。”

## 快速安装

```powershell
Copy-Item -Recurse -Force `
  .\skills\baoyan-program-research `
  "$env:USERPROFILE\.codex\skills\baoyan-program-research"
```

新开 Codex 会话后说明：

```text
使用 baoyan-program-research skill。
```

## 许可证

Apache License 2.0。
