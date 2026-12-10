# Group

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-GroupType"></a>

## GroupType (complexType)

- **Complex content**
    - **Extends** · base [`InputAreaContributionType`](InputAreaContribution.md#complexType-InputAreaContributionType)
        - **Ordered sequence** (1–1)
            - **Element** `Collapse` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Field` (1–1) · type [`FieldType`](Field.md#complexType-FieldType) — Input area field - points to a data node which will be used to provide the initial data and will be updated when the user makes a change in the input area. Depending at the target node data type and validation, a corresponding type of input field will be shown in the UI. A control for each leaf child is created if the target node has children. Buttons to add and remove items are shown in the UI if the element is repeatable (the data model has the "multiple" flag set)
                    - **Element** `Group` (1–1) · type [`GroupType`](#complexType-GroupType) — Group of fields, buttons or other groups in the input area.
        - **Attribute** `id` · type `xs:string`, use `optional`

## Catalog dependencies

[InputAreaContribution](InputAreaContribution.md) · [Script](../../../Data/xsd/Script.md) · [Field](Field.md) · [Group]()
