# Style Semantics

Use for style resolution, dynamic styles, and box-model behavior.

## Resolution Order

Tonic resolves effective properties in this order:

1. Embedded style on the element.
2. Referenced parent style via `parentName`.
3. Child-element styles defined by a parent style.
4. Generic style of matching type, first found wins.

This is simpler than CSS. Avoid inventing selector-specific cascades.

## Scope

Styles can be:

- Project-wide in `Default.styleCollection`.
- Template-local under `RootPart`.
- Model-local or Part-local under a typed Part.
- Element-local under content elements.

Use the narrowest scope that matches real reuse. Shared named styles belong in `Default.styleCollection`; one-off local formatting can be embedded.

## Box Model

Elements render rectangular boxes with spacing, borders, padding/inner space, and content. Neighbor spacing rules determine the distance between adjacent elements. Preserve existing workspace patterns unless a visual change is requested.

## Print Corner Radius

Dynamic PDF styles expose background, border, padding, and spacing — not a verified `CornerRadius` / `BorderRadius` (or equivalent) property. Do not invent radius elements for Tonic PDF resources.

For dynamic print surfaces use a light rectangular fill with a fine border. Use fixed artwork (SVG/image) only when size and page behavior are fixed. Rounded look for HTML/responsive destinations is a separate responsive/HTML concern, not a print-style radius property.

## Dynamic Styles

`DynamicStyleRef` applies styles conditionally based on data expressions. Use it for visual conditions; use Parts and `VisibleIf` for structural conditions.

## Narrow Table Cells

In tight columns, prefer plain table cell styles. Large paragraph indent plus Alignment can push past the remaining cell width and fail LocalEngine with `The defined paragraph indentations are too big…`. Verify with a LocalEngine PDF after changing cell styles.
