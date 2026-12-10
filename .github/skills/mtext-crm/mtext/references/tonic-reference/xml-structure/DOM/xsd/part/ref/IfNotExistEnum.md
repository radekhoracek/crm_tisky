# IfNotExistEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-IfNotExistEnumType"></a>

## IfNotExistEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `error` — raise a formatting error, is the default
    - **Allowed value** `omit` — do not produce the element (model call, image, attachment) containing the missing DataUri
    - **Allowed value** `use_alternative` — instead of the missing DataUri use the alternative Uri specified in the alternativeUri attribute
