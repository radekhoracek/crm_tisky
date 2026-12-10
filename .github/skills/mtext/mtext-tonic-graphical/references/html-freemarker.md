# HTML FreeMarker Accessors

Use when HTML shells or FreeMarker destinations inspect rendered Tonic markup.

## Markup Output Type

`@@nested_markup` (and similar markup accessors) return FreeMarker markup output, not a scalar string. Convert with `?markup_string` before string built-ins such as `?lower_case` or `?contains`.

- Fail shape: `html.body["#Body"][0].@@nested_markup?string`
- Fix shape: `html.body["#Body"][0].@@nested_markup?markup_string`

Prefer named regions (`html.body["#Form"]`) over positional body indexes when a responsive region name exists.

## Inline CSS Vs Shell CSS

External CSS with `handling="INLINE"` is transformed into the HTML fragment and rejects selectors such as attribute/pseudo combinations that only belong in a full stylesheet (for example `input[type="date"]:focus`). Keep focus, media, and other shell-only rules in the destination HTML `<style>` block, not in the inline-transformed fragment CSS.

## Boundary

Field/form identifier serialization belongs to `mtext-tonic-interactivity` → `references/inline-fields.md`.
