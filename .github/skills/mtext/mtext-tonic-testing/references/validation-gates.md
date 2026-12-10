# Validation Gates

A complete Tonic resource check uses four distinct gates. Passing one does not imply the others pass. Report which gate found the failure.

| Gate | What it proves | What it does not prove |
|---|---|---|
| 1. Shape | XML/JSON well-formedness, expected root/namespace | Reference validity, Workbench acceptance, formatter behavior |
| 2. Static references | Absolute/relative URI form and that named targets exist in the project graph | Workbench build acceptance, runtime formatter quirks |
| 3. Workbench | Errors view / build for the owning M/TEXT project | Formatter output, destinations that only LocalEngine exercises |
| 4. Runtime render | LocalEngine (or equivalent) export for the chosen destination | Workbench-valid URI serialization |

## When Cross-Project References Change

After any edit to absolute or cross-project `ref` / `uri` values:

1. Run Gate 2 against Absolute Form in `mtext-tonic-foundation` → `references/references.md` (reject single-leading-backslash absolutes).
2. Require a clean Workbench build / Errors view for the owning M/TEXT project (Gate 3).
3. Require a successful runtime render for the intended destination (Gate 4).

Do not close the change on LocalEngine success alone, and do not close it on Workbench success alone.

## Reporting

State each gate checked and its result. Example: "Gate 2 failed: `\Framework\...` uses one leading backslash; rewritten to `\\Framework\...`. Gates 3–4 pending."
