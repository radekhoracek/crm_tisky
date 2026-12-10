---
name: mtext-tonic-document
description: Create, edit, or review Tonic .template, .model, and .template.testcases XML, SIMPLEDOM document content, typed Parts, model refs, parameters, content extensions, markers, numbering, notes, and attachments.
---

# M/TEXT Tonic Document

Use this skill for Tonic document entry points, reusable content models, and per-template testcase sidecars.

## Required First Step

Apply `mtext-tonic-foundation` before writing files.

## Route

- `.template`: read `references/template.md`.
- `.model`: read `references/model.md`.
- `.template.testcases`: read `references/testcases.md`.
- Content vocabulary usage: read `references/content.md`.
- Images, barcodes, and LocalEngine chart-embedding limits: read `references/images.md`.
- Model refs and parameters: read `references/model-composition.md`.
- Content extensions/framework pattern: read `references/extensions.md`.
- Markers, numbering, notes: read `references/markers-numbering-notes.md`.
- `<Validation>` / `validationError(node, message)`: read `references/validation.md`.

## Boundary

Use `mtext-tonic-data` for data model and mapping details, `mtext-tonic-graphical` for style/layout definitions, and `mtext-tonic-scripting` for non-trivial script semantics.
