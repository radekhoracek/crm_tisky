# TablePartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TablePartSelectorType"></a>

## TablePartSelectorType (complexType)

- **Complex content**
    - **Extends** · base [`PartSelectorType`](PartSelector.md#complexType-PartSelectorType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `TablePartRef` (1–1) · type [`TablePartRefType`](../ref/TablePartRef.md#complexType-TablePartRefType) — Table part reference
                    - **Element** `TablePartSelector` (1–1) · type [`TablePartSelectorType`](#complexType-TablePartSelectorType)
                    - **Element** `TablePart` (1–1) · type [`TablePartType`](../TablePart.md#complexType-TablePartType) — Table part.

## Catalog dependencies

[PartSelector](PartSelector.md) · [TablePartRef](../ref/TablePartRef.md) · [TablePartSelector]() · [TablePart](../TablePart.md)
