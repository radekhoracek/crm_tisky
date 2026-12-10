# Frozen-MFD HTML Verification

Applies only if the target stack freezes generated documents and re-evaluates them later (for example email stacks that rehydrate a generated MFD). Otherwise skip this reference.

Direct LocalEngine HTML export is a source/render check only. It does **not** prove frozen-MFD compatibility in such stacks.

## Two Phases

| Phase | What it proves |
|---|---|
| Direct HTML destination render | Template/model/HTML shell produce output from live Tonic evaluation |
| Frozen-MFD / live-stack render | Scripted virtual nodes and output-setting expressions survive freeze and late evaluation |

A green direct HTML destination render can still fail later with signatures such as:

- `Expression marked to skip freezing...`
- `No frozen value found...`

When a renderer/freeze failure precedes later `MAIL_SUBJECT` or rejected-group errors, treat those later messages as downstream unless proven independent.

## Authoring Advice

- Prefer mapped raw data in HTML shells over dereferencing scripted virtual nodes when the decision can use inbound fields.
- Models that own `OutputSettingsRef` need explicit data bindings for expressions evaluated after freeze.
- For stacks that freeze generated documents, require a frozen-MFD or live-stack test before closing the change.

## Boundary

Script dialect: `mtext-tonic-scripting`. This reference owns the verification distinction.
