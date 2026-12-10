# DialogUI

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-DialogUIType"></a>

## DialogUIType (complexType)

- **Complex content**
    - **Extends** · base [`UIElementContainerType`](UIElementContainer.md#complexType-UIElementContainerType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Action` (1–1) · type [`ActionType`](../../module/Action.md#complexType-ActionType) — Configuration of an action for user interface. Provides icons, titles and other properties that should be shown in the UI.
                    - **Element** `ComplexAction` (1–1) · type [`ComplexActionType`](ComplexAction.md#complexType-ComplexActionType) — A complex action can be used to build a group of actions. Most usually, the element is used with the role 'MENU' to define the content of a drop-down menu in a toolbar.
        - **Attribute** `code` · type [`DialogCodeEnumType`](../../module/DialogCodeEnum.md#simpleType-DialogCodeEnumType), use `optional` — Codes of available dialogs.
        - **Attribute** `modal` · type `xs:boolean`, use `optional`
        - **Attribute** `resizable` · type `xs:boolean`, use `optional`
        - **Attribute** `closable` · type `xs:boolean`, use `optional`

## Catalog dependencies

[UIElementContainer](UIElementContainer.md) · [Action](../../module/Action.md) · [ComplexAction](ComplexAction.md) · [DialogCodeEnum](../../module/DialogCodeEnum.md)
