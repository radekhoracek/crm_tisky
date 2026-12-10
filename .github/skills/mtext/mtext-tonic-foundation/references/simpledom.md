# SIMPLEDOM Vocabulary

SIMPLEDOM is the shared document-content vocabulary used inside Tonic document resources. In authored workspace files, this vocabulary is serialized in resources using `urn:kwsoft:mtext:tonic:dom`; the `simpledom` XSD namespace remains important as schema/tooling evidence.

## Core Content Elements

Common content vocabulary includes:

- `ContainerPart` and `ParPart` as content-capable Part roots.
- `Container` for block content groups.
- `Par` for paragraphs.
- `Span` for inline styled runs.
- `Text` for literal text.
- `Data` for data-node output.
- `Image` and inline image constructs.
- `Table`, `Row`, and `Cell` for tabular content.
- `Numbering`, notes, markers, and related inline references.

## Schema Boundary

The available XSD set covers content contributed via a model's `DataContent` property. It does not prove full resource-level schemas for `.template`, `.model`, `.datamodel`, `.styleCollection`, or sidecars.

Therefore:

- Use SIMPLEDOM/XSD notes for vocabulary and optional content checks.
- Use existing workspace files for root namespace and resource skeletons.
- Do not promise resource-level validation from SIMPLEDOM XSDs.

## Domain Delegation

This reference only names shared vocabulary. Detailed legal child order, skeletons, model composition, and template structure belong in `mtext-tonic-document`.
