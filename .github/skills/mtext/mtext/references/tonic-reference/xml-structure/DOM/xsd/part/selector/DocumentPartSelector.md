# DocumentPartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DocumentPartSelectorType"></a>

## DocumentPartSelectorType (complexType)

- **Complex content**
    - **Extends** · base [`PartSelectorType`](PartSelector.md#complexType-PartSelectorType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `DocumentPart` (1–1) · type [`DocumentPartType`](../DocumentPart.md#complexType-DocumentPartType) — Document part.
                    - **Element** `DocumentPartRef` (1–1) · type [`DocumentPartRefType`](../ref/DocumentPartRef.md#complexType-DocumentPartRefType) — Document part reference
                    - **Element** `DocumentPartSelector` (1–1) · type [`DocumentPartSelectorType`](#complexType-DocumentPartSelectorType)

## Catalog dependencies

[PartSelector](PartSelector.md) · [DocumentPart](../DocumentPart.md) · [DocumentPartRef](../ref/DocumentPartRef.md) · [DocumentPartSelector]()
