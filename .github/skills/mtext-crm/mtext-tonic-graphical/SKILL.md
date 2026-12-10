---
name: mtext-tonic-graphical
description: Create, edit, or review Tonic graphical artifacts: Default.styleCollection, embedded styles, style resolution, .pageLayout, .pageLayouts, .responsiveLayout, regions, SVG fonts, and Chart XML assets (urn:kwsoft:mtext:tonic:charts).
---

# M/TEXT Tonic Graphical

Use this skill for visual output: styles, style resolution, page layouts, responsive layouts, regions, and Chart XML assets.

## Required First Step

Apply `mtext-tonic-foundation` before writing files.

## Route

- `Default.styleCollection`, local shadowing, constants: read `references/stylecollection.md`.
- Style resolution, box model, print corner-radius boundary, dynamic styles: read `references/styles.md`.
- `.pageLayout` and `.pageLayouts`: read `references/pagelayout.md`.
- `.responsiveLayout`: read `references/responsive-layout.md`.
- Region behavior and Body fallback: read `references/regions.md`.
- SVG `<text>` font-triplet matching: read `references/svg-fonts.md`.
- Chart XML assets (`urn:kwsoft:mtext:tonic:charts`): read `references/charts.md`.
- HTML FreeMarker markup accessors: read `references/html-freemarker.md`.

## Boundary

This skill owns styles, layouts, regions, SVG fonts, and Chart XML assets. Image / table placement in `.template` or `.model` content is `mtext-tonic-document`.
