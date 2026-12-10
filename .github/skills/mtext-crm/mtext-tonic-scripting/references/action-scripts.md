# Action Scripts

Use for Guide/action-link scripts and editor-side `$context` behavior.

## Common `$context` Uses

- Set data or metadata values.
- Save, close, print, or export the document.
- Show Form.io dialogs.
- Read document DOM state for validation.
- Access roles and users where supported.

## Rules

- Keep Promise chains ES5-compatible.
- Do not call `load()` inside Promise callbacks.
- Use `mtext-tonic-interactivity` for where the action link appears.
- Use this skill for JavaScript safety and `$context` behavior.

## Review Checklist

- Does the script save or close only when intended?
- Are metadata/data writes explicit through supported APIs?
- Does a dialog result handle cancel vs submit?
- Is browser/server availability understood?
