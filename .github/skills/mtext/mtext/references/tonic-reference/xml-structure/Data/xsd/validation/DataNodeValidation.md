# DataNodeValidation

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataNodeValidationType"></a>

## DataNodeValidationType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Values` (0–1) · type [`ValidationValueListType`](ValidationValueList.md#complexType-ValidationValueListType)
    - **Element** `ErrorMessage` (0–1) — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Complex type**
            - **Text content**
                - **Extends** · base `xs:string`
                    - **Wildcard attribute** · namespace `##local`, processContents `skip`
    - **Element** `Script` (0–1) · type [`ScriptType`](../Script.md#complexType-ScriptType) — Represents a piece of script within the document.
- **Attribute** `datamodel-node-name` · type `xs:string`, use `optional`
- **Attribute** `validation-type` · type [`ValidationTypeEnumType`](ValidationTypeEnum.md#simpleType-ValidationTypeEnumType), use `optional`
- **Attribute** `operator` · type [`ValidationOperatorEnumType`](ValidationOperatorEnum.md#simpleType-ValidationOperatorEnumType), use `optional`
- **Attribute** `allow-empty-value` · type `xs:boolean`, use `optional`
- **Attribute** `dialog-field` · type [`DataNodeFieldTypeEnumType`](DataNodeFieldTypeEnum.md#simpleType-DataNodeFieldTypeEnumType), use `optional`
- **Attribute** `label` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[ValidationValueList](ValidationValueList.md) · [Script](../Script.md) · [ValidationTypeEnum](ValidationTypeEnum.md) · [ValidationOperatorEnum](ValidationOperatorEnum.md) · [DataNodeFieldTypeEnum](DataNodeFieldTypeEnum.md)
