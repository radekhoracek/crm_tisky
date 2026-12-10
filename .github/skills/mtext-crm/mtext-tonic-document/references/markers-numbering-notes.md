# Markers, Numbering, And Notes

Use for cross-references, generated numbering, footnotes, and endnotes.

## Markers

Markers capture positions or values for later references such as tables of contents, subtotals, and page references.

Authoring rules:

- Use markers when content must be referenced after formatting.
- Keep marker names stable and descriptive.
- Account for forward-reference limitations and placeholder behavior in output review.

## Numbering

Numbering definitions live in document content and are referenced from paragraphs.

Authoring rules:

- Define numbering once per scope.
- Reference numbering by stable id and level.
- Keep style defaults aligned with `ParStyle` and `NumberingStyle`.

## Notes

Footnotes and endnotes use note definitions and note references.

Authoring rules:

- Keep note ids unique in their scope.
- Use footnotes for page-scoped notes and endnotes for section-level note collection.
- Use explicit containers/styles when nearby files do.
