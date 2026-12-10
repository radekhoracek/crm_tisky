# Action Links

Use for editor actions exposed through the Guide or toolbar-like interaction surfaces.

## Concept

An action link is a user-visible editor command that executes JavaScript against the current document context.

## Rules

- Use action links for document workflow actions, data loading, dialog opening, save/print/export, and guided editing steps.
- Keep visibility conditions separate from action side effects.
- Use `mtext-tonic-scripting` for `$context` JavaScript behavior.
- Use Form.io only when a custom dialog is needed; simple input can use InputArea groups.

## Review Checklist

- Is the action visible only in the correct state?
- Does it handle cancel/error paths?
- Does it mutate data through supported APIs?
- Does it save/close/print only when intended?
