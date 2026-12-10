# DataUri

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataUriType"></a>

## DataUriType (complexType)

- **Text content**
    - **Extends** · base `xs:string`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional`
        - **Attribute** `ifNotExist` · type [`IfNotExistEnumType`](IfNotExistEnum.md#simpleType-IfNotExistEnumType), use `optional`
        - **Attribute** `alternativeUri` · type `xs:string`, use `optional`

## Catalog dependencies

[ScriptTypeEnum](../../../../Data/xsd/ScriptTypeEnum.md) · [IfNotExistEnum](IfNotExistEnum.md)
