# InlinePushButton

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InlinePushButtonType"></a>

## InlinePushButtonType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractInlineFieldType`](AbstractInlineField.md#complexType-AbstractInlineFieldType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`InlinePushButtonStyleType`](style/InlinePushButtonStyle.md#complexType-InlinePushButtonStyleType) — Style for InlinePushButton
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Label` (1–1) · type [`LabelType`](Label.md#complexType-LabelType) — A specialized container for the Inline\* Label content.
        - **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractInlineField](AbstractInlineField.md) · [InlinePushButtonStyle](style/InlinePushButtonStyle.md) · [Label](Label.md)
