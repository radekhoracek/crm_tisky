# Rendered HTML Form Contract

Use after rendering an HTML form destination. Verify the contract rather than assuming Workbench field authoring maps 1:1 to HTML widgets.

## Checks

1. Named responsive region is present (prefer `html.body["#Form"]` or the project's named region over a positional body index).
2. `fieldId` / `formId` values serialize to stable alphanumeric camelCase `name` / `form` attributes (see `mtext-tonic-interactivity` → `references/inline-fields.md`).
3. If the project uses `InlineSignature`: an HTML-shell fallback writes the same payload field when LocalEngine emits no usable signature widget.
4. Fragment CSS (inline-transformed) stays free of shell-only selectors; focus/media rules live in the shell `<style>` (`mtext-tonic-graphical` → `references/html-freemarker.md`).
5. Shell JavaScript is syntactically valid and does not depend on widgets the renderer did not emit.

Record the destination, region name, and field name list in evidence.
