# PDFRadioGroup

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PDFRadioGroupType"></a>

## PDFRadioGroupType (complexType)

- **Complex content**
    - **Extends** · base [`ContentElementType`](../ContentElement.md#complexType-ContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`PDFRadioGroupStyleType`](../style/PDFRadioGroupStyle.md#complexType-PDFRadioGroupStyleType) — Style for PDFRadioGroup
        - **Attribute** `name` · type `xs:string`, use `optional`
        - **Attribute** `description` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[ContentElement](../ContentElement.md) · [PDFRadioGroupStyle](../style/PDFRadioGroupStyle.md)
