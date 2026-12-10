# TableExtension

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TableExtensionType"></a>

## TableExtensionType (complexType)

- **Complex content**
    - **Extends** · base [`ExtensionType`](Extension.md#complexType-ExtensionType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `TableExtensionDef` (1–1) · type [`TableExtensionDefType`](TableExtensionDef.md#complexType-TableExtensionDefType)
                    - **Element** `TablePartRef` (1–1) · type [`TablePartRefType`](../part/ref/TablePartRef.md#complexType-TablePartRefType) — Table part reference
                    - **Element** `TablePartSelector` (1–1) · type [`TablePartSelectorType`](../part/selector/TablePartSelector.md#complexType-TablePartSelectorType)
                    - **Element** `TablePart` (1–1) · type [`TablePartType`](../part/TablePart.md#complexType-TablePartType) — Table part.
                    - **Element** `Row` (1–1) · type [`RowType`](../Row.md#complexType-RowType) — Table row.

## Catalog dependencies

[Extension](Extension.md) · [TableExtensionDef](TableExtensionDef.md) · [TablePartRef](../part/ref/TablePartRef.md) · [TablePartSelector](../part/selector/TablePartSelector.md) · [TablePart](../part/TablePart.md) · [Row](../Row.md)
