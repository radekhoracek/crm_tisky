# RowExtension

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RowExtensionType"></a>

## RowExtensionType (complexType)

- **Complex content**
    - **Extends** · base [`ExtensionType`](Extension.md#complexType-ExtensionType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Cell` (1–1) · type [`CellType`](../Cell.md#complexType-CellType) — Table cell.
                    - **Element** `RowExtensionDef` (1–1) · type [`RowExtensionDefType`](RowExtensionDef.md#complexType-RowExtensionDefType)
                    - **Element** `RowPartRef` (1–1) · type [`RowPartRefType`](../part/ref/RowPartRef.md#complexType-RowPartRefType) — Table row part reference
                    - **Element** `RowPart` (1–1) · type [`RowPartType`](../part/RowPart.md#complexType-RowPartType) — Table row part.
                    - **Element** `RowPartSelector` (1–1) · type [`RowPartSelectorType`](../part/selector/RowPartSelector.md#complexType-RowPartSelectorType)

## Catalog dependencies

[Extension](Extension.md) · [Cell](../Cell.md) · [RowExtensionDef](RowExtensionDef.md) · [RowPartRef](../part/ref/RowPartRef.md) · [RowPart](../part/RowPart.md) · [RowPartSelector](../part/selector/RowPartSelector.md)
