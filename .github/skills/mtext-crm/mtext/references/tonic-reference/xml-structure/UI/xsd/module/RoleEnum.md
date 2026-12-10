# RoleEnum

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="simpleType-RoleEnumType"></a>

## RoleEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `BUTTON` — A simple button. A click on it will invoke the action.
    - **Allowed value** `TOGGLE` — A toggle button which indicates the action SELECTED state by being pressed or depressed.
    - **Allowed value** `CHECKBOX` — A checkbox which indicates the action SELECTED state by being checked or unchecked.
    - **Allowed value** `LIST` — A list where the user can pick a value from, e.g. in a form of a combo box. The values to be used are to be stored in the VALUES property.
    - **Allowed value** `NUMBER` — A number selection entry field, usually in a form of a spinner. VALUES is supposed to contain three numbers denoting minimum, maximum and number of decimal places.
    - **Allowed value** `UNIT_VALUE` — An edit field or spinner suitable for entering lengths values (like "5 cm").
    - **Allowed value** `UNIT_VALUE_AND_RELATIVE` — An edit field or spinner for cases when UnitValues and relative percentages should be supported via single UI field.
    - **Allowed value** `TABLE_INSERTION_TOOL` — Table insertion drop down tool
    - **Allowed value** `STYLE_BUTTON` — (Big) button to select a style. The style is being shown using a preview on the button.
    - **Allowed value** `COLOR_PICKER` — Color selection button
    - **Allowed value** `IMAGE_PICKER` — Image selection button
    - **Allowed value** `TEXTFIELD_SINGLE_LINE` — A single line text field.
    - **Allowed value** `TEXTFIELD_MULTI_LINE` — A multiple line text field.
    - **Allowed value** `SEPARATOR` — A toolbar separator
    - **Allowed value** `GRID` — Editable grid (or table) with rows that contains editable values of some property (Tab, Column, etc.).
    - **Allowed value** `DROPDOWN_BUTTON` — Button which shows some options to choose from. (e.g. selecting numbering style from predefined options)
    - **Allowed value** `MENU` — Button which shows menu.
    - **Allowed value** `TABLE_HEADER_MENU` — Panel which enables changing setting of multiple table headers or footers.
    - **Allowed value** `BORDER_EDITOR` — Complex border/padding/margin editor
    - **Allowed value** `TREE` — Tree which shows some data (e.g. document metadata).
    - **Allowed value** `LABEL` — A toolbar label, the text is being modified to reflect current state
    - **Allowed value** `INDENTS` — A group of unit value spinners to define indentation from each side.
    - **Allowed value** `LOCALIZABLE_TEXTFIELD` — Text field and button for editing Localizable translations.
