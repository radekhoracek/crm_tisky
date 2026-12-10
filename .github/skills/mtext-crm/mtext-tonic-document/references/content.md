# Document Content

Use for SIMPLEDOM-style content inside `.template` and `.model` resources.

## Core Nesting

Common nesting patterns:

- `ContainerPart` contains `Par`, `Image`, `Table`, `Note`, `Numbering`, `Container`, and nested `ContainerPart`.
- `Container` contains block content.
- `Par` contains `Span`.
- `Span` contains inline output such as `Text`, `Data`, inline images, page numbers, markers, fields, and hyperlinks.
- `Table` contains rows and cells.
- `Cell` contains `Container`, not raw `Par`.

## Authoring Rules

- Use `Text` for literals and `Data` for data-node output.
- Keep paragraph and span structure explicit even for short text.
- Use tables for real tabular data or form layout grids.
- Use existing style names instead of inline property sprawl.

## Table Width

Column widths must sum to at most the **parent available width**, not page width. A body region beside a sidebar is often much narrower than the page. LocalEngine error: `Table width ... exceeds parent's available width ...` — shrink columns or use fewer columns, then re-render.

## Flat ForEach Rows

When each logical row is a flat sibling instance (or a coalesced virtual row), emit **one Table with one Row per instance** inside `ForEach`, gated by `VisibleIf` on a kind discriminator — not one multi-row Table over a missing child collection.

## Boundary

Foundation defines the vocabulary. This reference defines document-authoring usage. Scripting expressions inside content belong to `mtext-tonic-scripting`.
