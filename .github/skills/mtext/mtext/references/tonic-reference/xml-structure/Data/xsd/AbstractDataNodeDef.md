# AbstractDataNodeDef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractDataNodeDefType"></a>

## AbstractDataNodeDefType (complexType)

abstract `true`

- **Ordered sequence** (1–1)
    - **Element** `Description` (0–1) · type `xs:string` — Description of the data nodes with this definition.
    - **Element** `Input` (0–1) · type [`AbstractValueFormatDerivedTypesType`](format/AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
    - **Element** `Output` (0–1) · type [`AbstractValueFormatDerivedTypesType`](format/AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
    - **Element** `NamedFormats` (0–1) · type [`NamedFormatsType`](NamedFormats.md#complexType-NamedFormatsType) — Direct access to the named output formats used for serialization. Use #getNamedFormats() in code instead.
    - **Element** `Edit` (0–1) · type [`AbstractValueFormatDerivedTypesType`](format/AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
    - **Element** `Subtype` (0–1) · type `xs:string`
    - **Element** `Script` (0–1) · type [`ScriptType`](Script.md#complexType-ScriptType) — Represents a piece of script within the document.
    - **Element** `Validation` (0–1) · type [`DataNodeValidationType`](validation/DataNodeValidation.md#complexType-DataNodeValidationType) — Validation definition for one data node. Consists of validation type, validation values plus operator that defines how to compare them with the validated value, flag if the value is mandatory, and optional custom error message. In addition, input area label and and edit field type to use for input can be defined here.
    - **Element** `Provisioning` (0–1) · type [`DataProvisioningDefType`](provisioning/DataProvisioningDef.md#complexType-DataProvisioningDefType) — Definition of pull data provisioning.
- **Attribute** `name` · type `xs:string`, use `optional` — Name of the data nodes with this definition.
- **Attribute** `multiple` · type `xs:boolean`, use `optional` — Defines if the data nodes with this definition can occur multiple times in the document data.
- **Attribute** `searchable` · type `xs:boolean`, use `optional` — Defines if the data of data nodes with this definition should be available in the document or resource searches.
- **Attribute** `data-type` · type [`DataTypeEnumType`](DataTypeEnum.md#simpleType-DataTypeEnumType), use `optional` — The type of a data node. Affects the data node formatting and validation.
- **Attribute** `hidden` · type `xs:boolean`, use `optional` — Determines if the data nodes with this definition should be hidden in the editor of the documents and templates.
- **Attribute** `ref` · type `xs:string`, use `optional` — Referenced data model resource. If defined, the child definitions of the root data node definition in the specified data model resource are added to this data node definition.
- **Attribute** `requires-jvm` · type `xs:boolean`, use `optional` — For a computed node, marks if the script requires to be run on the JVM.
- **Attribute** `hierarchical` · type [`HierarchicalEnumType`](HierarchicalEnum.md#simpleType-HierarchicalEnumType), use `optional`

## Catalog dependencies

[AbstractValueFormatDerivedTypes](format/AbstractValueFormatDerivedTypes.md) · [AbstractValueFormatDerivedTypes](format/AbstractValueFormatDerivedTypes.md) · [NamedFormats](NamedFormats.md) · [AbstractValueFormatDerivedTypes](format/AbstractValueFormatDerivedTypes.md) · [Script](Script.md) · [DataNodeValidation](validation/DataNodeValidation.md) · [DataProvisioningDef](provisioning/DataProvisioningDef.md) · [DataTypeEnum](DataTypeEnum.md) · [HierarchicalEnum](HierarchicalEnum.md)
