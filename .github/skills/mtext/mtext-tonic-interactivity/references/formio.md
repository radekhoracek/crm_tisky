# Form.io Dialogs

Use for `.formio` JSON and `.formio.i18n` translations.

## Boundary

Form.io dialogs are editor-time data-entry dialogs. They are not rendered document fields. Use `inline-fields.md` for rendered PDF/HTML fields.

## `.formio` Output Contract

- JSON object, not array.
- Include top-level `display` and `components`.
- Use `"display": "form"` unless another display type is requested.
- Components should have stable `key` values matching data-node names when bound to a data model.

## Component Rules

- Use `textfield`, `textarea`, `number`, `datetime`, `checkbox`, `select`, `panel`, and `datagrid` as practical defaults.
- Use panels for nested structures.
- Use datagrids for repeatable groups.
- Preserve existing component keys when editing.
- Keep component types in this JSON only. Do not write `textarea` or `TEXTAREA` into `.datamodel` `Validation @dialog-field`; datamodel field types are separate Tonic enums.

## Invocation

Form.io dialogs are usually opened from action-link scripts using `$context.FormIO.createForm(...)` and `$context.showForm(...)`. Use `mtext-tonic-scripting` for the JavaScript logic.
