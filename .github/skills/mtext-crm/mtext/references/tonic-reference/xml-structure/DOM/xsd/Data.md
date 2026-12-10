# Data

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataType"></a>

## DataType (complexType)

- **Text content**
    - **Extends** · base `xs:string`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional`
        - **Attribute** `editable` · type `xs:boolean`, use `optional`
        - **Attribute** `spellchecking` · type `xs:boolean`, use `optional`
        - **Attribute** `resolve` · type `xs:boolean`, use `optional`
        - **Attribute** `hint` · type `xs:string`, use `optional`
        - **Attribute** `outputFormatName` · type `xs:string`, use `optional`
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[ScriptTypeEnum](../../Data/xsd/ScriptTypeEnum.md)
