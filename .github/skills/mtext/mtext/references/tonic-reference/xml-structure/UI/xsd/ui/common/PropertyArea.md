# PropertyArea

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-PropertyAreaType"></a>

## PropertyAreaType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `PropertyGroup` (1–1) · type [`PropertyGroupType`](PropertyGroup.md#complexType-PropertyGroupType) — Group of property editing elements inside of a PropertyArea. Each property group consists of multiple rows represented by the Toolbars class. Within each row, there can be one or more Toolbar elements containing buttons, combo boxes and the like.
        - **Attribute** `category` · type [`PropertyAreaCategoryEnumType`](PropertyAreaCategoryEnum.md#simpleType-PropertyAreaCategoryEnumType), use `optional`

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [PropertyGroup](PropertyGroup.md) · [PropertyAreaCategoryEnum](PropertyAreaCategoryEnum.md)
