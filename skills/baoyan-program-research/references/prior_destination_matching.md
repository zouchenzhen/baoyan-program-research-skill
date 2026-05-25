# Prior Destination Matching

Local prior-destination files are useful because they show where similar students have succeeded before, but they are noisy.

## Safe Aggregation

Aggregate by:

- cohort or year,
- destination school or institute,
- destination college or department,
- destination program,
- undergraduate major or direction if present.

Do not export student names.

## Matching Rules

- Universities: match exact school names or explicit aliases only.
- Institutes: match specific institute tokens, such as `上海硅酸盐`, `宁波材料`, `长春应化`, or `深圳先进`.
- Do not match on generic department names like `材料学院`, `计算机学院`, `化学学院`, `管理学院`.
- Normalize common aliases before counting, but preserve the original names in audit notes when useful.

## Interpretation

Prior success means `worth considering`, not `likely admission`.

Use it to boost priority when:

- the destination has multiple records across years,
- the same or adjacent undergraduate major appears,
- the destination college or institute matches the planned application direction,
- current-year notices still accept similar applicants.

Use a risk note when:

- the destination is mostly direct-PhD,
- the prior records are from a different major,
- the successful route was a special programme or internal pathway,
- the current-year eligibility gate changed.
