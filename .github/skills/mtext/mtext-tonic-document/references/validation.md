# Document Validation Blocks

Use when a `.template` or `.model` carries a `<Validation>` script that must fail closed with a user-facing message.

## `validationError` Signature

Call `validationError(node, message)` and throw its result. The first argument is the offending `DataNode`; the second is the user-facing message.

```javascript
throw validationError($CustomerAgreement.Status,
  "Welcome documents require an active customer agreement.");
```

A message-only call is invalid. LocalEngine then fails while resolving a null data-node path, so the author never sees the intended validation text.

## Authoring Rules

- Attach the error to a concrete node that the editor/runtime can highlight.
- Keep the message user-facing; localize through the project's normal message mechanism when one exists.
- Script dialect rules live in `mtext-tonic-scripting`; this reference owns the `validationError` argument contract for document resources.
