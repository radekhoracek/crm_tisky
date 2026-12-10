# Column

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ColumnType"></a>

## ColumnType (complexType)

- **Complex content**
    - **Extends** · base [`ContentElementType`](ContentElement.md#complexType-ContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `VisibleIf` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Style` (0–1) · type [`ColumnStyleType`](style/ColumnStyle.md#complexType-ColumnStyleType) — Style for Column

## Catalog dependencies

[ContentElement](ContentElement.md) · [Script](../../Data/xsd/Script.md) · [ColumnStyle](style/ColumnStyle.md)
