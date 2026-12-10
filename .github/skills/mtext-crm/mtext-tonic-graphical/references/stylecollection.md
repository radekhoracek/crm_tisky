# Style Collection

Use for `Default.styleCollection`, the shared project style resource.

## Output Contract

- Root element: `StyleCollection`.
- Namespace: `urn:kwsoft:mtext:tonic:dom`.
- Common filename: `Default.styleCollection`.
- Typical location: shared framework/library project.

## Style Types

Common style elements include:

- `SectionStyle`
- `ContainerStyle`
- `ParStyle`
- `SpanStyle`
- `TableStyle`
- `RowStyle`
- `CellStyle`
- `NumberingStyle`

## Local Shadowing

A project-local `Default.styleCollection` wins for same-named styles used by resources in that project. This includes `SectionStyle` page-layout bindings and fixed-region styles.

Moving a template into another project is therefore also a style-resolution change whenever the destination owns its own default collection. Before or after a cross-project move:

1. Diff same-named styles between the source inheritance chain and the destination `Default.styleCollection`.
2. Pay special attention to `SectionStyle` page-layout refs and shared region styles (headers, footers, contact blocks).
3. Re-render every moved template plus at least one representative template already owned by the destination project.

Do not assume Framework styles still apply once a leaf `Default.styleCollection` defines the same name.

## Authoring Rules

- Prefer extending existing styles and `parentName` relationships.
- Do not invent a new style collection in a leaf project without workspace evidence.
- Keep units consistent with nearby files, such as `pt`, `cm`, and `mpt`.
- Local-only styles may be embedded in document resources, but shared styles belong here.
- Centralize repeated palette values as style constants (see Constants) instead of copying RGB literals.

## Constants

Declare reusable colors under `StyleCollection`:

```xml
<Constants>
  <ColorConstant name="brand-primary">rgb(180,0,0)</ColorConstant>
</Constants>
```

Consume with `const(brand-primary)` in element text such as `<TextColor>` / background and in border `color` attributes. Prefer semantic palette names. Other Workbench constant types may exist beside `ColorConstant`; copy the type from nearby workspace evidence rather than inventing one.

## Validation

Check XML well-formedness, root `StyleCollection`, DOM namespace, and referenced style names from document resources.
