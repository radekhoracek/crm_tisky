# Responsive Layouts

Use for `.responsiveLayout` resources used by responsive HTML output.

## Output Contract

`.responsiveLayout` files use:

- Root element: `ResponsiveLayouts`.
- Namespace: `urn:kwsoft:mtext:tonic:dom`.

## Authoring Rules

- Use responsive layouts for HTML/responsive output, not normal PDF pagination.
- Keep responsive grids consistent with existing workspace layouts.
- Style variants may apply to responsive output and may be ignored by page-layout rendering.
- Do not create responsive layouts for a print-only change unless requested.

## Boundary

Page layouts for PDF/print belong in `pagelayout.md`. Content assigned to regions belongs in `mtext-tonic-document`. FreeMarker markup accessors and inline-vs-shell CSS rules for HTML destinations belong in `html-freemarker.md`.
