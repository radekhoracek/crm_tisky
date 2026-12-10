# RowPart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RowPartType"></a>

## RowPartType (complexType)

- **Complex content**
    - **Extends** · base [`PartType`](Part.md#complexType-PartType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Cell` (1–1) · type [`CellType`](../Cell.md#complexType-CellType) — Table cell.
                    - **Element** `RowExtensionDef` (1–1) · type [`RowExtensionDefType`](../extensions/RowExtensionDef.md#complexType-RowExtensionDefType)
                    - **Element** `RowPartRef` (1–1) · type [`RowPartRefType`](ref/RowPartRef.md#complexType-RowPartRefType) — Table row part reference
                    - **Element** `RowPart` (1–1) · type [`RowPartType`](#complexType-RowPartType) — Table row part.
                    - **Element** `RowPartSelector` (1–1) · type [`RowPartSelectorType`](selector/RowPartSelector.md#complexType-RowPartSelectorType)

## Catalog dependencies

[Part](Part.md) · [Cell](../Cell.md) · [RowExtensionDef](../extensions/RowExtensionDef.md) · [RowPartRef](ref/RowPartRef.md) · [RowPart]() · [RowPartSelector](selector/RowPartSelector.md)
