# ModelPreviewTypeEnum

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="simpleType-ModelPreviewTypeEnumType"></a>

## ModelPreviewTypeEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `inline` — Show model insertion preview directly in the document.
    - **Allowed value** `popup` — Show model insertion preview in a separate popup window. For bigger documents this option may be preferred due to its better performance as it does not need to reformat the complete document to show the preview.
