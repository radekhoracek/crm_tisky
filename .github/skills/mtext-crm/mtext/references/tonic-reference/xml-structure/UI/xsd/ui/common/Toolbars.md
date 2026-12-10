# Toolbars

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-ToolbarsType"></a>

## ToolbarsType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Toolbar` (1–1) · type [`ToolbarType`](Toolbar.md#complexType-ToolbarType) — List of actions to be used in a toolbar. To create a separator, use an action with the code NULL and role SEPARATOR.
        - **Attribute** `buttonStyle` · type [`ButtonStyleEnumType`](ButtonStyleEnum.md#simpleType-ButtonStyleEnumType), use `optional`

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [Toolbar](Toolbar.md) · [ButtonStyleEnum](ButtonStyleEnum.md)
