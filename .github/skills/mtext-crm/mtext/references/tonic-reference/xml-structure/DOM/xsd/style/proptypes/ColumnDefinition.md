# ColumnDefinition

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ColumnDefinitionType"></a>

## ColumnDefinitionType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Rule` (0–1) · type [`LineStyleType`](LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
- **Attribute** `width` · type `xs:string`, use `optional` — Stores a distance together with its unit.
- **Attribute** `gap` · type `xs:string`, use `optional` — Stores a distance together with its unit.

## Catalog dependencies

[LineStyle](LineStyle.md)
