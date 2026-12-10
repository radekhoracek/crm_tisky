# RowPartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RowPartSelectorType"></a>

## RowPartSelectorType (complexType)

- **Complex content**
    - **Extends** · base [`PartSelectorType`](PartSelector.md#complexType-PartSelectorType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `RowPartRef` (1–1) · type [`RowPartRefType`](../ref/RowPartRef.md#complexType-RowPartRefType) — Table row part reference
                    - **Element** `RowPart` (1–1) · type [`RowPartType`](../RowPart.md#complexType-RowPartType) — Table row part.
                    - **Element** `RowPartSelector` (1–1) · type [`RowPartSelectorType`](#complexType-RowPartSelectorType)

## Catalog dependencies

[PartSelector](PartSelector.md) · [RowPartRef](../ref/RowPartRef.md) · [RowPart](../RowPart.md) · [RowPartSelector]()
