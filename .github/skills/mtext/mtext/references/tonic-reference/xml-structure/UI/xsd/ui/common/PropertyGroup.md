# PropertyGroup

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-PropertyGroupType"></a>

## PropertyGroupType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Toolbars` (1–1) · type [`ToolbarsType`](Toolbars.md#complexType-ToolbarsType) — As a main element, defines the toolbars at the top of the window. Multiple Toolbar child elements can be used to group some buttons and to visually split them from the others. In the property area, the Toolbars element defines a row of controls. Although it is allowed that a Toolbars element contains multiple Toolbar children, in most cases this does not work well in the property area (depending on actual controls shown by the toolbars). It is recommended to use a single Toolbar child of a Toolbars element in a property area.

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [Toolbars](Toolbars.md)
