---
name: mtext-tonic-data
description: Create, edit, or review Tonic data artifacts: .datamodel, .datamodel.js, .mapping, .xslt, XML/JSON/CSV test data, and template/model data binding via DataDefinition and ParamDef.
---

# M/TEXT Tonic Data

Use this skill for Tonic data structures, mappings, raw data fixtures, and embedded data binding.

## Required First Step

Apply `mtext-tonic-foundation` before writing files. In particular, use its workspace placement, companion-file, reference, and validation rules.

## Route

- `.datamodel` and `.datamodel.js`: read `references/datamodel.md`.
- `.mapping` and `.xslt`: read `references/mapping.md`.
- `RootPart/DataDefinition`, `ParamDef`, `DataNodeDef`: read `references/binding.md`.
- Raw XML/JSON/CSV data fixtures: read `references/testdata.md` (includes placeholder expand-before-strip).

## Boundaries

This skill does not own `.template.testcases`; use `mtext-tonic-document` for that sidecar. Use `mtext-tonic-scripting` for detailed JavaScript safety when computed nodes or mapping helper scripts become non-trivial.
