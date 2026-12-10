# ParPartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ParPartSelectorType"></a>

## ParPartSelectorType (complexType)

- **Complex content**
    - **Extends** · base [`PartSelectorType`](PartSelector.md#complexType-PartSelectorType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ParPart` (1–1) · type [`ParPartType`](../ParPart.md#complexType-ParPartType) — Paragraph part.
                    - **Element** `ParPartRef` (1–1) · type [`ParPartRefType`](../ref/ParPartRef.md#complexType-ParPartRefType) — Paragraph part reference
                    - **Element** `ParPartSelector` (1–1) · type [`ParPartSelectorType`](#complexType-ParPartSelectorType)

## Catalog dependencies

[PartSelector](PartSelector.md) · [ParPart](../ParPart.md) · [ParPartRef](../ref/ParPartRef.md) · [ParPartSelector]()
