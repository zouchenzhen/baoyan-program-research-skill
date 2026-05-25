# Contributing Guide

Thanks for your interest in baoyan-program-research-skill. This is a Codex /
Agent Skill for privacy-safe 推免/保研 information research across majors. It is
not a notice database and does not try to mirror every university announcement.

## Project Scope

- Welcome: better source-verification workflows, broader coverage checklists,
  safer prior-destination aggregation, CSV validation improvements, privacy
  checks, and synthetic examples.
- Welcome: discipline-specific reference notes that remain generic and do not
  include private student data.
- Not welcome: scraping private application systems, publishing raw student
  resumes, dumping prior-destination spreadsheets with names, or claiming
  admission probabilities without evidence.

## Issue Reports

Please include:

1. Operating system and Python version.
2. The command you ran.
3. A small synthetic sample if the bug involves CSV/Excel parsing.
4. Expected behavior vs actual behavior.

Do not attach real resumes, transcripts, certificates, personal contact details,
or internal school spreadsheets. Redact examples before posting.

## Local Development

Minimum Python version: 3.10.

Optional dependencies for Excel aggregation:

```bash
pip install pandas openpyxl xlrd
```

Run checks:

```bash
python -m py_compile skills/baoyan-program-research/scripts/*.py
python skills/baoyan-program-research/scripts/check_privacy.py .
python skills/baoyan-program-research/scripts/validate_candidate_csv.py examples/sample_candidate_list.csv
python skills/baoyan-program-research/scripts/aggregate_prior_destinations.py examples/sample_prior_destinations.csv --output outputs/prior_aggregate.csv
```

## Pull Request Checklist

- [ ] No real student names, phone numbers, emails, IDs, or local absolute paths.
- [ ] No raw `.pdf`, `.docx`, `.xlsx`, `.xls`, images, or screenshots from real applications.
- [ ] New examples are synthetic and clearly marked.
- [ ] Python scripts pass `py_compile`.
- [ ] `check_privacy.py .` passes before commit.
- [ ] README and `SKILL.md` stay aligned.

## Coding Style

- Keep scripts small and dependency-light.
- Use `argparse` for CLI tools.
- Do not make network requests from helper scripts.
- CSV output should use UTF-8 with BOM when aimed at Excel/WPS users.
- Prefer explicit `待核验` / `官网未公开` states over guessed values.

## License

By contributing, you agree that your contribution is licensed under the Apache
License 2.0.
