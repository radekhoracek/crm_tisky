# AbstractInlineField

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractInlineFieldType"></a>

## AbstractInlineFieldType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Attribute** `fieldId` · type `xs:string`, use `optional` — Identifier of the field in PDF AcroForm. Can be used to address the field in a PDF event JavaScript. In PDF, the IDs are mandatory. The formatter (IFBuilder) will generate one if not set.
        - **Attribute** `formId` · type `xs:string`, use `optional` — ID of the form, used to attach the field to a form element in HTML output.
        - **Attribute** `description` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md)
