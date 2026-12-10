---
name: mtext-tonic-interactivity
description: Create, edit, or review Tonic editor interaction and forms: .formio, .formio.i18n, inline PDF/HTML fields, UIContribution, Guide/InputArea, action links, and ModificationRights.
---

# M/TEXT Tonic Interactivity

Use this skill for editor interaction, Form.io dialogs, rendered form fields, UI contribution, action links, and permissions.

## Required First Step

Apply `mtext-tonic-foundation` first. Use `mtext-tonic-scripting` for non-trivial JavaScript.

## Route

- Inline PDF/HTML fields: `references/inline-fields.md`.
- `.formio` and `.formio.i18n`: `references/formio.md`.
- Guide and InputArea: `references/ui-contribution.md`.
- Action links and `$context` integration: `references/action-links.md`.
- Modification rights: `references/permissions.md`.

## Boundary

This skill owns interaction surfaces. Document content structure belongs to `mtext-tonic-document`; JavaScript semantics belong to `mtext-tonic-scripting`.
