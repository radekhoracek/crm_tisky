# TablePart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TablePartType"></a>

## TablePartType (complexType)

- **Complex content**
    - **Extends** · base [`PartType`](Part.md#complexType-PartType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `TableExtensionDef` (1–1) · type [`TableExtensionDefType`](../extensions/TableExtensionDef.md#complexType-TableExtensionDefType)
                    - **Element** `TablePartRef` (1–1) · type [`TablePartRefType`](ref/TablePartRef.md#complexType-TablePartRefType) — Table part reference
                    - **Element** `TablePartSelector` (1–1) · type [`TablePartSelectorType`](selector/TablePartSelector.md#complexType-TablePartSelectorType)
                    - **Element** `TablePart` (1–1) · type [`TablePartType`](#complexType-TablePartType) — Table part.
                    - **Element** `Row` (1–1) · type [`RowType`](../Row.md#complexType-RowType) — Table row.

## Catalog dependencies

[Part](Part.md) · [TableExtensionDef](../extensions/TableExtensionDef.md) · [TablePartRef](ref/TablePartRef.md) · [TablePartSelector](selector/TablePartSelector.md) · [TablePart]() · [Row](../Row.md)
