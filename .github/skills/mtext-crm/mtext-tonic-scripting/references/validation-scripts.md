# Validation Scripts

Use for JavaScript validation attached to data nodes, Parts, groups, or editor actions.

## Rules

- Make validation deterministic and side-effect light.
- Use `validationError(node, message)` — first argument is the offending `DataNode`, second is the user-facing message. Document resources: see `mtext-tonic-document` → `references/validation.md`.
- Compare `DataNode` values with `.valueOf()`.
- Keep messages user-facing and localizable where the surrounding resource supports localization.

## Review Checklist

- Does the validation run in the expected scope?
- Are all data paths defined or guarded?
- Does it distinguish missing input from invalid input?
- Does it avoid modern JavaScript syntax?
