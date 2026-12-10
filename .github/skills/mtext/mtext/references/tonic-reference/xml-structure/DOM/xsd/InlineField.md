# InlineField

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InlineFieldType"></a>

## InlineFieldType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractInlineFieldType`](AbstractInlineField.md#complexType-AbstractInlineFieldType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`InlineFieldStyleType`](style/InlineFieldStyle.md#complexType-InlineFieldStyleType) — Style for InlineField
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Label` (1–1) · type [`LabelType`](Label.md#complexType-LabelType) — A specialized container for the Inline\* Label content.
        - **Attribute** `dataNode` · type `xs:string`, use `optional`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional` — Type of a Script.
        - **Attribute** `spellchecking` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractInlineField](AbstractInlineField.md) · [InlineFieldStyle](style/InlineFieldStyle.md) · [Label](Label.md) · [ScriptTypeEnum](../../Data/xsd/ScriptTypeEnum.md)
