# PropertyPages

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-PropertyPagesType"></a>

## PropertyPagesType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `PropertyArea` (1–1) · type [`PropertyAreaType`](PropertyArea.md#complexType-PropertyAreaType) — UI represented as a panel containing groups of elements, which can be used to modify various properties of the DOM. The content is context sensitive, e.g. table properties in document editor are only available if the selection is inside of a table.
        - **Attribute** `visible` · type `xs:boolean`, use `optional`

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [PropertyArea](PropertyArea.md)
