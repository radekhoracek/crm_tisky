# AbstractSectionContainer

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractSectionContainerType"></a>

## AbstractSectionContainerType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `BorderText` (0–1) · type [`BorderTextType`](BorderText.md#complexType-BorderTextType) — Text(s) to be printed into a border of an object (Container or Image) The values are scripts which should evaluate to a string.

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [BorderText](BorderText.md)
