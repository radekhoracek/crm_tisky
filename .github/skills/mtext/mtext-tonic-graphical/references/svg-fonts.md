# SVG Text Fonts

Use when SVG assets contain `<text>` (or equivalent) and LocalEngine resolves fonts against `Configuration/mtext.conf.xml`.

## Triplet Matching

The SVG renderer matches configured `<font-triplet>` entries literally: family, style, and weight. Numeric CSS weights do not auto-map onto a registered TTF.

- Fail shape: `font-family="Open Sans"` with `font-weight="800"` against a triplet registered only as ExtraBold/normal.
- Fix shape: use the registered semantic family (for example `Open Sans ExtraBold`) with `font-weight="normal"` when that is how the triplet is declared.

Inspect the workspace font-triplet table before authoring SVG text. Validate every text-bearing SVG through LocalEngine; missing-font errors name the unresolved family/style/weight triple.

## Boundary

Font registration itself lives in engine configuration. This reference owns how SVG text attributes must match those registrations.
