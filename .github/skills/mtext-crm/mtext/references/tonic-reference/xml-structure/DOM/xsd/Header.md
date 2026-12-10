# Header

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-HeaderType"></a>

## HeaderType (complexType)

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`TableHeaderStyleType`](style/TableHeaderStyle.md#complexType-TableHeaderStyleType) — Style for TableHeader
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `TableExtensionDef` (1–1) · type [`TableExtensionDefType`](extensions/TableExtensionDef.md#complexType-TableExtensionDefType)
                    - **Element** `TablePartRef` (1–1) · type [`TablePartRefType`](part/ref/TablePartRef.md#complexType-TablePartRefType) — Table part reference
                    - **Element** `TablePartSelector` (1–1) · type [`TablePartSelectorType`](part/selector/TablePartSelector.md#complexType-TablePartSelectorType)
                    - **Element** `TablePart` (1–1) · type [`TablePartType`](part/TablePart.md#complexType-TablePartType) — Table part.
                    - **Element** `Row` (1–1) · type [`RowType`](Row.md#complexType-RowType) — Table row.
        - **Attribute** `occurrence` · type [`TableHeaderOccurrenceEnumType`](style/proptypes/TableHeaderOccurrenceEnum.md#simpleType-TableHeaderOccurrenceEnumType), use `optional` — Defines on which pages a table header should occur.

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [TableHeaderStyle](style/TableHeaderStyle.md) · [TableExtensionDef](extensions/TableExtensionDef.md) · [TablePartRef](part/ref/TablePartRef.md) · [TablePartSelector](part/selector/TablePartSelector.md) · [TablePart](part/TablePart.md) · [Row](Row.md) · [TableHeaderOccurrenceEnum](style/proptypes/TableHeaderOccurrenceEnum.md)
