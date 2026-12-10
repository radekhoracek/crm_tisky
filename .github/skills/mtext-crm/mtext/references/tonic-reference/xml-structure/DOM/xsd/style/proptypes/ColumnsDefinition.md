# ColumnsDefinition

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ColumnsDefinitionType"></a>

## ColumnsDefinitionType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `ColumnDefinition` (1–1) · type [`ColumnDefinitionType`](ColumnDefinition.md#complexType-ColumnDefinitionType) — ColumnDefinition carries column width, gap and column rule for each column. Implementation uses UnitValue fields for absolute value representation and Float fields for widths represented in percentages. By this approach can be any field (width or gap) represented by absolute value or in percentages. Using a common type interface or abstract type would be better design, but for such implementation there were generated improper (de)serializers, so finally various fields approach is used.

## Catalog dependencies

[ColumnDefinition](ColumnDefinition.md)
