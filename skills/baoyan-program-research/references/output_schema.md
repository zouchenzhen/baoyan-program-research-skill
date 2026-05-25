# Output Schema

Use UTF-8 with BOM for Chinese CSV files when the user is likely to open them in Excel/WPS.

## Recommended CSV Columns

- `推荐优先级`: `主投A`, `冲刺A`, `主投B`, `冲刺B`, `保底B`, `保底C`, `待筛C`.
- `覆盖类型`: `985全覆盖`, `211/双一流/强学科`, `中科院/科研院所`, `行业院所`, `区域强校`, `本校/兜底`, `补充候选`.
- `城市`
- `单位`: university, institute, or academy.
- `院系或培养单位`
- `报名项目类型`: summer camp, science camp, pre-admission, September round, open day, etc.
- `可报专业方向`
- `匹配度`: `强`, `中强`, `中`, `低-中`, `低`, `待核验`.
- `就业导向评分`: score city, industry access, professional master's options, and alumni employment fit.
- `学院或单位优势`: discipline and platform evidence, not generic prestige.
- `适合候选人的理由与风险`: include hard gates and degree-type risk.
- `当前年度通知状态`: `已发布`, `未发布`, `仅历史参考`, `待核验`.
- `当前年度通知日期`
- `当前年度报名开始`
- `当前年度报名截止`
- `当前年度活动时间`
- `当前年度官网链接`
- `近三年通知时间参考`: compact text or separate yearly columns if needed.
- `近三年招生或营员名额公开口径`: use exact official wording where available.
- `往届就业去向或薪资公开口径`: mark `官网未公开` when unavailable.
- `本校往届成功去向`: yes/no, based on local aggregate if provided.
- `本校往届成功人数`
- `本校往届成功级数`
- `本校往届院系专业摘要`: no student names.
- `希望判断_结合往届去向`
- `行动建议`
- `信息核验状态`
- `备注`

## Required Quality Signals

Every row should answer:

- What can the student apply to?
- Why does it fit or not fit?
- What is the original official source?
- What date must not be missed?
- What remains unverified?

If a field is not official, make that clear in the field itself.
