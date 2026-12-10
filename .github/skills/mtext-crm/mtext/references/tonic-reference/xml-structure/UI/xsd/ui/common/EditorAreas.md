# EditorAreas

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-EditorAreasType"></a>

## EditorAreasType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `EditorArea` (1–1) · type [`EditorAreaType`](EditorArea.md#complexType-EditorAreaType)
        - **Attribute** `visible` · type `xs:boolean`, use `optional`

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [EditorArea](EditorArea.md)
