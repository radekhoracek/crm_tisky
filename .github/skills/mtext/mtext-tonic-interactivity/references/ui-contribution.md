# UIContribution

Use for Guide and Data Input Area authoring.

## Surfaces

- `GuideArea`: editing steps, content links, and action links.
- `InputArea`: groups and fields for user-entered data.

## Common Elements

- `ContentLink`: focuses a data field or document element.
- `Group`: groups fields in the input area.
- `Field`: binds to a data node.

## Rules

- Fields bind to data model nodes.
- If multiple fields bind the same data node, only the first may be shown.
- Layout of InputArea fields is mostly vertical and definition-order driven.
- Use `VisibleIf` for conditional UI contribution when supported by context.

## Boundary

Use `mtext-tonic-document` for where `UIContribution` sits in the XML. Use this reference for editor-surface intent.
