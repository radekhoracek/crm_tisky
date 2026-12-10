# Raw Test Data

Use for XML, JSON, and CSV files that seed mappings or runtime data sources.

## Boundary

Raw test data is not the same as `.template.testcases`.

- Raw test data is business input data consumed by a mapping or data source.
- `.template.testcases` is a Tonic sidecar that points to data files and stores test-case state. It belongs to `mtext-tonic-document`.

## Authoring Rules

- Match the format expected by the mapping or external data source.
- Keep files near existing workspace test data conventions.
- Use stable scenario folders for meaningful cases such as minimum, full, error, or edge-case data.
- Do not change production-like field names just to make generated data prettier.

## Placeholder Token Cleanup

When cleaning print text that still contains `@TOKEN.` placeholders, **expand known tokens from data first**, then strip only remaining unresolved `@...` patterns.

Example: resolve `@DIVISION.` from a known data field before a generic strip. Strip-first turns `Your @DIVISION.costs` into `Your costs`.

## Validation

Validate XML/JSON/CSV syntax with normal parsers. Then verify that the mapping consuming the file expects the same root names and fields.
