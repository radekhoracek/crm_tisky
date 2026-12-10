# ActionModification

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-ActionModificationType"></a>

## ActionModificationType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractUIModificationType`](AbstractUIModification.md#complexType-AbstractUIModificationType)
        - **Ordered sequence** (1–1)
            - **Element** `Script` (0–1) · type `xs:string`
        - **Attribute** `code` · type [`ActionCodeEnumType`](../../module/ActionCodeEnum.md#simpleType-ActionCodeEnumType), use `optional` — Action codes
        - **Attribute** `parameter` · type `xs:string`, use `optional` — Parameter of the action to which this modification applies.
        - **Attribute** `shortcut` · type `xs:string`, use `optional` — Keyboard key combination that should trigger the action. The value is a javascript returning a serialized Shortcut.
        - **Attribute** `global` · type `xs:string`, use `optional` — Determines the scope of the Action. If the editor is embedded as a panel into a custom application, global actions can be invoked via a shortcut even if the editor panel does not have focus. The value is a JavaScript returning a boolean, in simplest case the boolean value itself (i.e. true or false).
        - **Attribute** `title` · type `xs:string`, use `optional` — Action title, used as caption in UIs such as menus. The value is a javascript returning a String, in simplest case it is the string itself enclosed in quotes or double quotes. A null value indicates that the original action title should not be modified.
        - **Attribute** `description` · type `xs:string`, use `optional` — Description, used as toolbar button hint. The value is localizable. A null value indicates the original action description should not be modified.
        - **Attribute** `enabledIf` · type `xs:string`, use `optional` — Enablement of the UI element connected to the Action. The value is a JavaScript returning a boolean, in simplest case the boolean value itself (i.e. true or false). A null value indicates the original action enablement should not be modified.
        - **Attribute** `icon` · type `xs:string`, use `optional` — A custom icon resource. The icon has to be an image file (PNG or GIF), stored in the project Configuration, in the folder ui/icons. The resource name is either just a file name or a path relative to the ui/icons folder.
        - **Attribute** `disabledIcon` · type `xs:string`, use `optional` — A custom icon resource to be used when the action is disabled. The icon has to be an image file (PNG or GIF), stored in the project Configuration, in the folder ui/icons. The resource name is either just a file name or a path relative to the ui/icons folder.
        - **Attribute** `selectedIcon` · type `xs:string`, use `optional` — An icon resource to be used when the action is selected. The icon has to be an image file (PNG or GIF), stored in the project Configuration, in the folder ui/icons. The resource name is either just a file name or a path relative to the ui/icons folder.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractUIModification](AbstractUIModification.md) · [ActionCodeEnum](../../module/ActionCodeEnum.md)
