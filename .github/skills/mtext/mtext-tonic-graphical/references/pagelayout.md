# Page Layouts

Use for `.pageLayout` and `.pageLayouts` resources for paginated output.

## Concepts

- `.pageLayouts`: layout package covering page types.
- `.pageLayout`: reusable base layout that may be referenced by a package.
- Page-type matching: first page, front pages, back pages, default.

## Output Contract

`.pageLayouts` files use:

- Root element: `PageLayouts`.
- Namespace: `urn:kwsoft:mtext:tonic:dom`.

Follow nearby workspace examples for standalone `.pageLayout` structure where present.

## Authoring Rules

- At least one default page layout is needed for normal paginated output.
- Use base layouts for shared regions such as logos, board bars, or shared page geometry.
- A section style binds content to a page-layout package; templates do not usually point at layouts directly.
- Do not place rendered content outside regions.

## Validation

Check XML well-formedness, DOM namespace, expected root, and region names referenced by document content.
