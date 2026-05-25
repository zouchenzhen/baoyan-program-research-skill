# Baoyan Program Research Skill

A Codex / Agent Skill for researching Chinese graduate recommendation admission
opportunities, including baoyan, summer camps, science camps, pre-admission
rounds, September rounds, universities, CAS institutes, and other master's
training units.

[中文 README](README.zh-CN.md)

![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)
![Skill](https://img.shields.io/badge/skill-Codex%20%2F%20Agent-orange.svg)
![Output](https://img.shields.io/badge/output-CSV-217346.svg)

## What It Does

- Extracts only decision-relevant facts from a candidate profile.
- Searches official current-year and recent-year notices using multiple naming
  variants.
- Builds broad candidate pools across universities, departments, CAS institutes,
  research institutes, and employment-oriented regional schools.
- Aggregates local prior-destination files without publishing student names.
- Produces a CSV that separates official facts, fit judgement, historical
  success evidence, and verification gaps.
- Scans artifacts for common privacy leaks before publishing.

## Why This Skill Exists

Most existing baoyan projects are notice aggregators or discipline-specific
lists. They are useful leads, but they do not provide a reusable Agent workflow
for profile-specific research, official-source verification, prior-destination
weighting, privacy-safe output, and CSV quality gates.

This project does not copy or mirror those datasets. Aggregators should be used
as leads, then verified against official graduate school, department, or
institute pages.

## Similar Projects And Sources

- [`CS-BAOYAN/CSSummerCamp2024`](https://github.com/CS-BAOYAN/CSSummerCamp2024)
- [`jsjby/2025_jsj`](https://github.com/jsjby/2025_jsj)
- [`shenyanpai/awesome-summer-camp-2025`](https://github.com/shenyanpai/awesome-summer-camp-2025)
- Public web platforms such as Xingke Baoyan and Baoyan Zhuli

## Repository Layout

```text
skills/
└── baoyan-program-research/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── scripts/
examples/
├── sample_candidate_list.csv
└── sample_prior_destinations.csv
```

## Install

Copy the skill into your Codex skills directory:

```powershell
Copy-Item -Recurse -Force `
  .\skills\baoyan-program-research `
  "$env:USERPROFILE\.codex\skills\baoyan-program-research"
```

Start a new Codex session and ask it to use `baoyan-program-research`.

## Commands

Validate a candidate CSV:

```bash
python skills/baoyan-program-research/scripts/validate_candidate_csv.py examples/sample_candidate_list.csv
```

Aggregate synthetic prior destinations:

```bash
python skills/baoyan-program-research/scripts/aggregate_prior_destinations.py \
  examples/sample_prior_destinations.csv \
  --output outputs/prior_aggregate.csv
```

Scan before publishing:

```bash
python skills/baoyan-program-research/scripts/check_privacy.py .
```

## Privacy Boundary

Do not commit real resumes, transcripts, certificates, application screenshots,
student names, phone numbers, email addresses, student IDs, local absolute paths,
tokens, or private prior-destination spreadsheets.

All examples in this repository are synthetic.

## License

Apache License 2.0.
