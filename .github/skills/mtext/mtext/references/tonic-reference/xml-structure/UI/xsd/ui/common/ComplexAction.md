# ComplexAction

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-ComplexActionType"></a>

## ComplexActionType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractActionType`](../../module/AbstractAction.md#complexType-AbstractActionType)
        - **Ordered sequence** (1–1)
            - **Element** `Actions` (0–1) · type [`ActionListType`](../../module/ActionList.md#complexType-ActionListType)
            - **Element** `Script` (0–1) · type `xs:string`
        - **Attribute** `parameter` · type `xs:string`, use `optional`
        - **Attribute** `title` · type `xs:string`, use `optional` — Action title, used as caption in UIs such as menus. The value is localizable A null value indicates that the original action title should not be modified.
        - **Attribute** `description` · type `xs:string`, use `optional` — Description, used as toolbar button hint The value is localizable. A null value indicates the original action description should not be modified.
        - **Attribute** `shortcut` · type `xs:string`, use `optional` — Definition of a keyboard key combination that should trigger an action. The value is any combination of CTRL ALT SHIFT and a key value, separated by a blank. E.g. CTRL SHIFT K. Some keys have special names. Numeric keypad: NUM_0, ... NUM_9, NUM_MULTIPLY, NUM_PLUS, NUM_MINUS, NUM_PERIOD, NUM_DIVISION. Cursor movement keys: BACKSPACE, DELETE, UP, DOWN, LEFT, RIGHT, END, HOME, PAGEDOWN, PAGEUP, TAB. Function keys: ENTER, ESCAPE, F1, ... F12, PAUSE, SPACE, PRINT_SCREEN, INSERT.
        - **Attribute** `global` · type `xs:boolean`, use `optional`
        - **Attribute** `toolbarPriority` · type `xs:integer`, use `optional`
        - **Attribute** `icon` · type `xs:string`, use `optional` — A custom icon resource. The icon has to be an image file (PNG or GIF), stored in the project Configuration, in the folder ui/icons. The resource name is either just a file name or a path relative to the ui/icons folder.
        - **Attribute** `disabledIcon` · type `xs:string`, use `optional` — A custom icon resource to be used when the action is disabled. The icon has to be an image file (PNG or GIF), stored in the project Configuration, in the folder ui/icons. The resource name is either just a file name or a path relative to the ui/icons folder.
        - **Attribute** `selectedIcon` · type `xs:string`, use `optional` — An icon resource to be used when the action is selected. The icon has to be an image file (PNG or GIF), stored in the project Configuration, in the folder ui/icons. The resource name is either just a file name or a path relative to the ui/icons folder.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractAction](../../module/AbstractAction.md) · [ActionList](../../module/ActionList.md)
