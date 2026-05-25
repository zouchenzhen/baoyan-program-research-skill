# Privacy And Safety

## Do Not Publish

- Names, phone numbers, email addresses, student IDs, ID numbers, addresses, WeChat IDs.
- Raw resumes, transcripts, certificates, award scans, or screenshots.
- Local absolute paths from a user's machine.
- Prior-destination files containing student names.
- Private school spreadsheets or internal lists.
- API keys, GitHub tokens, cookies, application-system session IDs.

## Safe To Publish

- Generic workflow instructions.
- Synthetic examples.
- Aggregated prior-destination counts without names.
- Official public URLs.
- Field schemas and validation scripts.

## Working With Local Files

- Extract only facts needed for fit: major, rank, GPA, English score, project keywords, degree preference.
- Keep raw file reads local to the user workspace.
- If creating an open-source repo, run `scripts/check_privacy.py` before commit.
- When reporting local prior-success evidence, use counts such as `School / College (N records)` and never list people.

## Ambiguous Fields

When employment outcomes, salaries, quotas, or exact dates are absent from official sources, write:

- `官网未公开`
- `待核验`
- `仅历史参考`

Do not fill with forum guesses.
