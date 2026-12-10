# SectionPartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-SectionPartSelectorType"></a>

## SectionPartSelectorType (complexType)

- **Complex content**
    - **Extends** · base [`PartSelectorType`](PartSelector.md#complexType-PartSelectorType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `SectionPartRef` (1–1) · type [`SectionPartRefType`](../ref/SectionPartRef.md#complexType-SectionPartRefType) — Section part reference
                    - **Element** `SectionPart` (1–1) · type [`SectionPartType`](../SectionPart.md#complexType-SectionPartType) — Document section part.
                    - **Element** `SectionPartSelector` (1–1) · type [`SectionPartSelectorType`](#complexType-SectionPartSelectorType)

## Catalog dependencies

[PartSelector](PartSelector.md) · [SectionPartRef](../ref/SectionPartRef.md) · [SectionPart](../SectionPart.md) · [SectionPartSelector]()
