# InputAreaContributionList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InputAreaContributionListType"></a>

## InputAreaContributionListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `Field` (0–many) · type [`FieldType`](Field.md#complexType-FieldType) — Input area field - points to a data node which will be used to provide the initial data and will be updated when the user makes a change in the input area. Depending at the target node data type and validation, a corresponding type of input field will be shown in the UI. A control for each leaf child is created if the target node has children. Buttons to add and remove items are shown in the UI if the element is repeatable (the data model has the "multiple" flag set)
        - **Element** `Group` (0–many) · type [`GroupType`](Group.md#complexType-GroupType) — Group of fields, buttons or other groups in the input area.

## Catalog dependencies

[Field](Field.md) · [Group](Group.md)
