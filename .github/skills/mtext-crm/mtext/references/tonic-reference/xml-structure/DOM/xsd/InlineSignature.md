# InlineSignature

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InlineSignatureType"></a>

## InlineSignatureType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractInlineFieldType`](AbstractInlineField.md#complexType-AbstractInlineFieldType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`InlineSignatureStyleType`](style/InlineSignatureStyle.md#complexType-InlineSignatureStyleType) — Style for InlineSignature
            - **Element** `Reasons` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `Reason` (0–many)
                            - **Complex type**
                                - **Text content**
                                    - **Extends** · base `xs:string`
                                        - **Wildcard attribute** · namespace `##local`, processContents `skip`
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Label` (1–1) · type [`LabelType`](Label.md#complexType-LabelType) — A specialized container for the Inline\* Label content.
        - **Attribute** `reasonOptional` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractInlineField](AbstractInlineField.md) · [InlineSignatureStyle](style/InlineSignatureStyle.md) · [Label](Label.md)
