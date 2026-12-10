# Model

Use for `.model` reusable document content.

## Output Contract

- Root element: one typed Part: `DocumentPart`, `SectionPart`, `ContainerPart`, `TablePart`, `RowPart`, or `ParPart`.
- Namespace: `urn:kwsoft:mtext:tonic:dom`.
- Typical location: content project `Models/` or shared framework/library folders.

## Root Decision

Pick the root Part from the intended insertion site:

- Use `DocumentPart` for document/section groups.
- Use `SectionPart` for section-level content such as containers.
- Use `ContainerPart` for paragraphs, tables, images, notes, numbering, and nested containers.
- Use `TablePart`, `RowPart`, or `ParPart` only for those specific insertion contexts.

## Authoring Rules

- Declare consumed data in `DataDefinition` with `ParamDef` when needed.
- Use existing style names via `Style parentName`.
- Keep table cell content wrapped in `Container`.
- Keep root type stable; changing it breaks insertion references.

## Validation

Check XML well-formedness, DOM namespace, allowed typed-Part root, style names, and called data parameters.
