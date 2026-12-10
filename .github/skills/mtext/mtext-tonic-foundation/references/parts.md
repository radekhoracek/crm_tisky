# Typed Parts

Parts are Tonic's shared wrapper mechanism for document behavior. A Part wraps content of a specific type and can add visibility, loops, switches, local data, permissions, validation, UI contribution, or logical-document behavior.

## Six Part Types

- `DocumentPart`: wraps `Section` content and other `DocumentPart`s.
- `SectionPart`: wraps `Container`, `StaticContainer`, `OptionalContainer`, and other `SectionPart`s.
- `ContainerPart`: wraps `Par`, `Image`, `Table`, `Note`, `Numbering`, `Container`, and other `ContainerPart`s.
- `TablePart`: wraps `Row` and other `TablePart`s.
- `RowPart`: wraps `Cell` and other `RowPart`s.
- `ParPart`: wraps `Span` and other `ParPart`s.

The Part type controls where the part can be inserted. A `.model` rooted as `SectionPart` is not interchangeable with one rooted as `ContainerPart`.

## Behavior Rule

A single Part carries one behavioral layer cleanly. Multiple behaviors usually mean nested Parts. Do not cram unrelated conditions, loops, and permissions into an unclear shape when nested typed Parts express the structure.

## Model Root Rule

Models are strongly typed by their root Part. Domain skills that create `.model` files must decide the root Part from the intended insertion site before writing content.

## Domain Delegation

Foundation owns the Part vocabulary and insertion principle. Document and scripting skills own concrete XML patterns for `VisibleIf`, `ForEach`, `Switch`, validation scripts, and model references.
