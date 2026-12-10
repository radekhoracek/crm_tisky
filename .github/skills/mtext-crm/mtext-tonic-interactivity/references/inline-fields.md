# Inline Fields

Use for rendered PDF/HTML form fields inside document content.

## Field Types

- `InlineField`: text, date, checkbox, select-like data-bound field.
- `InlineRadioButton`: option field in a radio group.
- `InlinePushButton`: rendered action button.
- `InlineSignature`: signature field.

## Rules

- Inline fields live in document content, usually inside `Span`.
- Fillable fields should bind to data model nodes.
- Mandatory behavior can be style-driven.
- Tab order follows region order first, then field order within regions.

## Comb-Field Print Width

For comb-style `InlineField` styles, configured width is `CharWidth × MaxLength`. LocalEngine does not shrink an oversized field to the available paragraph/region width; it fails hard when the configured width exceeds remaining space.

Budget the available content width before choosing a global max comb style:

1. Measure or compute the usable paragraph/region width.
2. Sum each comb field's `CharWidth × MaxLength` plus adjacent fields and whitespace in the same paragraph.
3. Prefer a bounded local `MaxLength` or a narrower named field style when the global max style is wider than the remaining space.

Example shape: two combs in one row must each fit so `width(A) + gap + width(B) ≤ available`. Verify with a LocalEngine PDF render of the owning template.

Field-style box properties live in `mtext-tonic-graphical`; this reference owns the comb width contract.

## HTML Field Identifiers

`InlineField` and `InlineSignature` authoring attributes are `fieldId` and `formId`. HTML serialization emits `name` and `form`. Strip punctuation from `fieldId`; use alphanumeric camelCase IDs so the HTML contract stays stable.

LocalEngine may emit no usable HTML widget for `InlineSignature`. Keep the PDF signature field and supply an HTML-shell fallback that writes the same payload field name.

## Boundary

Use `mtext-tonic-document` for the surrounding paragraph/table structure. Use this reference for the interactive field concept, comb sizing, and HTML identifier contract.
