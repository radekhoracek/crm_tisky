# InlineRadioButton

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InlineRadioButtonType"></a>

## InlineRadioButtonType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractInlineFieldType`](AbstractInlineField.md#complexType-AbstractInlineFieldType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`InlineRadioButtonStyleType`](style/InlineRadioButtonStyle.md#complexType-InlineRadioButtonStyleType) — Style for InlineRadioButton
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Label` (1–1) · type [`LabelType`](Label.md#complexType-LabelType) — A specialized container for the Inline\* Label content.
        - **Attribute** `dataNode` · type `xs:string`, use `optional`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional` — Type of a Script.
        - **Attribute** `valueIndex` · type `xs:int`, use `optional` — Get the index of the value associated with this radio button. The associated Field is expected to have a value list validation assigned and the index picks one of the values. The button will be selected if the data node has this value.
        - **Attribute** `groupId` · type `xs:string`, use `optional` — Get the id (name) of the group this button belongs to.

## Catalog dependencies

[AbstractInlineField](AbstractInlineField.md) · [InlineRadioButtonStyle](style/InlineRadioButtonStyle.md) · [Label](Label.md) · [ScriptTypeEnum](../../Data/xsd/ScriptTypeEnum.md)
