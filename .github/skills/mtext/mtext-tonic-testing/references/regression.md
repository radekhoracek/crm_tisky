# Regression Testing

Use for production-grade repeatable comparison checks.

## Concepts

- Regression tests use stable input data and reference output.
- Test cases may be marked for regression participation.
- Runtime date/time can be fixed during regression, so avoid scripts that defeat determinism.

## Workflow

1. Ensure the relevant `.template.testcases` exists via `mtext-tonic-document`.
2. Ensure raw test data files exist via `mtext-tonic-data`.
3. Render/export the document using the configured regression infrastructure.
4. Compare output against the stored reference.
5. Record differences as intentional or regressions.

## Review Checklist

- Is input data stable?
- Is the expected output stored and versioned?
- Are time/date and environment-dependent values controlled?
- Are differences meaningful or formatting noise?

## Cross-Project Moves

After moving a template into a project that owns a local `Default.styleCollection`, treat style/layout resolution as part of ownership (see `mtext-tonic-graphical` → `references/stylecollection.md`). Re-render the moved template and a destination-owned control template before closing the move.

## Localized LIST Enums

When a datamodel LIST is translated, keep stable mapped codes identical across locales (`mtext-tonic-data` → `references/datamodel.md`). Include at least one non-default-locale render in regression for mapped enums.
