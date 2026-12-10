---
name: mtext-tonic-testing
description: Create, review, or run M/TEXT Tonic verification workflows: regression tests, Workbench preview, user-editor tests, Errors view, build cleanup, debugging, image inspection, and compare workflows.
---

# M/TEXT Tonic Testing

Use this skill for verification workflows and debugging.

## Required First Step

Apply `mtext-tonic-foundation` first. Use `mtext-tonic-document` for `.template.testcases` file syntax.

## Route

- Validation gate matrix (shape, static refs, Workbench, runtime): `references/validation-gates.md`.
- Regression infrastructure: `references/regression.md`.
- Workbench preview, Data view, Errors view, build cleanup: `references/workbench-testing.md`.
- Live user-editor testing: `references/user-editor-testing.md`.
- Debugger, logs, image inspector: `references/debug.md`.
- Export and compare workflows: `references/compare-workflows.md`.
- PDF visual-integrity heuristics after style/layout changes: `references/pdf-visual-integrity.md`.
- Factur-X / hybrid-invoice PDF verification: `references/factur-x-verification.md`.
- Rendered HTML form contract: `references/html-form-contract.md`.
- Direct HTML vs frozen-MFD verification: `references/frozen-mfd-html.md`.

## Boundary

This skill owns how to test. It does not own the syntax of the resource being tested.
