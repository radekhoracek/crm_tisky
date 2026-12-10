# Field

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-FieldType"></a>

## FieldType (complexType)

- **Complex content**
    - **Extends** · base [`InputAreaContributionType`](InputAreaContribution.md#complexType-InputAreaContributionType)
        - **Attribute** `dataNode` · type `xs:string`, use `optional`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional` — Type of a Script.
        - **Attribute** `spellchecking` · type `xs:boolean`, use `optional`

## Catalog dependencies

[InputAreaContribution](InputAreaContribution.md) · [ScriptTypeEnum](../../../Data/xsd/ScriptTypeEnum.md)
