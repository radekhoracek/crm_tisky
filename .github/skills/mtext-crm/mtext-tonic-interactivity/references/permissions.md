# Modification Rights

Use for editor permissions on Tonic Parts and document content.

## Operations

Common editor operations include:

- `INPUT`: enter or change data fields.
- `EDIT`: edit document content.
- `ANNOTATE`: create or modify annotations.
- `REMOVE`: remove parts or inserted models where allowed.

## Rules

- Put permissions at the Part level that owns the editable behavior.
- Prefer explicit allowed/denied structure matching nearby files.
- Do not use permissions to hide content; use visibility/Parts for content conditions.
- Check roles against project/user conventions before inventing role names.

## Boundary

Use `mtext-tonic-document` for Part structure and `mtext-tonic-scripting` for permission-related action scripts.
