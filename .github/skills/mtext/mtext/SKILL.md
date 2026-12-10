---
name: mtext
description: Routes broad M/TEXT and Tonic authoring, review, and debugging requests to the specialized skills in this collection. Use for M/TEXT resources, workspace placement, companion files, or when deciding which M/TEXT Tonic skill to load.
---

# M/TEXT Skill Collection

Use this umbrella for broad M/TEXT and Tonic requests. Its job is routing, not detailed authoring.

## Workflow

1. If the request touches Tonic artifacts, apply `mtext-tonic-foundation` first.
2. Read `references/collection-map.md`.
3. Choose one primary domain skill. Add a secondary skill only when the task truly crosses a boundary.
4. Do not write detailed XML/JSON from this umbrella skill alone.

## Route Quickly

- Workspace placement, sidecars, namespaces, references, or validation policy -> `mtext-tonic-foundation`
- `.datamodel`, `.mapping`, `.xslt`, data-source fixtures, or data binding -> `mtext-tonic-data`
- `Default.styleCollection`, styles, page layouts, responsive layouts, regions, or Chart XML assets -> `mtext-tonic-graphical`
- `.template`, `.model`, `.template.testcases`, Parts, model refs, markers, numbering, notes, barcode/`mtx://` images -> `mtext-tonic-document`
- Rhino/ES5, `DataNode`, computed nodes, `VisibleIf`, `ForEach`, `Switch`, validation scripts -> `mtext-tonic-scripting`
- `.formio`, `.formio.i18n`, inline fields, UIContribution, Guide/InputArea, action links, permissions -> `mtext-tonic-interactivity`
- Regression, Workbench testing, user-editor testing, Errors view, build cleanup, debugging -> `mtext-tonic-testing`

## Reference

Use `references/collection-map.md` for route tests, boundaries, and non-goals.
