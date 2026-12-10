# Table

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TableType"></a>

## TableType (complexType)

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Headers` (0–1) · type [`HeaderListType`](HeaderList.md#complexType-HeaderListType) — Default ElementList implementation, uses List to store the elements.
            - **Element** `Footers` (0–1) · type [`FooterListType`](FooterList.md#complexType-FooterListType) — Default ElementList implementation, uses List to store the elements.
            - **Element** `Columns` (0–1) · type [`ColumnListType`](ColumnList.md#complexType-ColumnListType) — Immutable list of document elements.
            - **Element** `Style` (0–1) · type [`TableStyleType`](style/TableStyle.md#complexType-TableStyleType) — Style for Table
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `TableExtensionDef` (1–1) · type [`TableExtensionDefType`](extensions/TableExtensionDef.md#complexType-TableExtensionDefType)
                    - **Element** `TablePartRef` (1–1) · type [`TablePartRefType`](part/ref/TablePartRef.md#complexType-TablePartRefType) — Table part reference
                    - **Element** `TablePartSelector` (1–1) · type [`TablePartSelectorType`](part/selector/TablePartSelector.md#complexType-TablePartSelectorType)
                    - **Element** `TablePart` (1–1) · type [`TablePartType`](part/TablePart.md#complexType-TablePartType) — Table part.
                    - **Element** `Row` (1–1) · type [`RowType`](Row.md#complexType-RowType) — Table row.

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [HeaderList](HeaderList.md) · [FooterList](FooterList.md) · [ColumnList](ColumnList.md) · [TableStyle](style/TableStyle.md) · [TableExtensionDef](extensions/TableExtensionDef.md) · [TablePartRef](part/ref/TablePartRef.md) · [TablePartSelector](part/selector/TablePartSelector.md) · [TablePart](part/TablePart.md) · [Row](Row.md)
