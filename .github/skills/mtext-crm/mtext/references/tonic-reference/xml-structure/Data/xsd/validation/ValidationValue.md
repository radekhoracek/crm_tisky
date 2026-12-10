# ValidationValue

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ValidationValueType"></a>

## ValidationValueType (complexType)

- **Attribute** `content` · type `xs:string`, use `optional`
- **Attribute** `description` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Attribute** `currentDateTime` · type `xs:boolean`, use `optional` — If true, the value is the current date and time and the content attribute is ignored.
- **Wildcard attribute** · namespace `##local`, processContents `skip`
