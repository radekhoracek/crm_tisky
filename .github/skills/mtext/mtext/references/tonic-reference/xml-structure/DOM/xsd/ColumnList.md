# ColumnList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ColumnListType"></a>

## ColumnListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `Column` (0–many) · type [`ColumnType`](Column.md#complexType-ColumnType) — Table column definition. Itself, the column definition does not contain any content, it is just useful for table column styling.

## Catalog dependencies

[Column](Column.md)
