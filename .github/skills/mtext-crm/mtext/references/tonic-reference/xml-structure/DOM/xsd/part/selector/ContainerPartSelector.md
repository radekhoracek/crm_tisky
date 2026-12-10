# ContainerPartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ContainerPartSelectorType"></a>

## ContainerPartSelectorType (complexType)

- **Complex content**
    - **Extends** · base [`PartSelectorType`](PartSelector.md#complexType-PartSelectorType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ContainerPart` (1–1) · type [`ContainerPartType`](../ContainerPart.md#complexType-ContainerPartType) — Container part.
                    - **Element** `ContainerPartRef` (1–1) · type [`ContainerPartRefType`](../ref/ContainerPartRef.md#complexType-ContainerPartRefType) — Container part reference
                    - **Element** `ContainerPartSelector` (1–1) · type [`ContainerPartSelectorType`](#complexType-ContainerPartSelectorType)

## Catalog dependencies

[PartSelector](PartSelector.md) · [ContainerPart](../ContainerPart.md) · [ContainerPartRef](../ref/ContainerPartRef.md) · [ContainerPartSelector]()
