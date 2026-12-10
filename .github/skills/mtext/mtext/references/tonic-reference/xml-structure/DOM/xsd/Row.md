# Row

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RowType"></a>

## RowType (complexType)

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`RowStyleType`](style/RowStyle.md#complexType-RowStyleType) — Style for Row
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Cell` (1–1) · type [`CellType`](Cell.md#complexType-CellType) — Table cell.
                    - **Element** `RowExtensionDef` (1–1) · type [`RowExtensionDefType`](extensions/RowExtensionDef.md#complexType-RowExtensionDefType)
                    - **Element** `RowPartRef` (1–1) · type [`RowPartRefType`](part/ref/RowPartRef.md#complexType-RowPartRefType) — Table row part reference
                    - **Element** `RowPart` (1–1) · type [`RowPartType`](part/RowPart.md#complexType-RowPartType) — Table row part.
                    - **Element** `RowPartSelector` (1–1) · type [`RowPartSelectorType`](part/selector/RowPartSelector.md#complexType-RowPartSelectorType)

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [RowStyle](style/RowStyle.md) · [Cell](Cell.md) · [RowExtensionDef](extensions/RowExtensionDef.md) · [RowPartRef](part/ref/RowPartRef.md) · [RowPart](part/RowPart.md) · [RowPartSelector](part/selector/RowPartSelector.md)
