# AbstractAction

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-AbstractActionType"></a>

## AbstractActionType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`UIElementType`](../ui/common/UIElement.md#complexType-UIElementType)
        - **Attribute** `code` · type [`ActionCodeEnumType`](ActionCodeEnum.md#simpleType-ActionCodeEnumType), use `optional` — Action codes
        - **Attribute** `role` · type [`RoleEnumType`](RoleEnum.md#simpleType-RoleEnumType), use `optional` — Role of the action in the UI. Default is BUTTON.
        - **Attribute** `enabled` · type `xs:boolean`, use `optional`
        - **Attribute** `visible` · type `xs:boolean`, use `optional`

## Catalog dependencies

[UIElement](../ui/common/UIElement.md) · [ActionCodeEnum](ActionCodeEnum.md) · [RoleEnum](RoleEnum.md)
