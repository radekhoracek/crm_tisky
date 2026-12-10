# AbstractStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractStyleType"></a>

## AbstractStyleType (complexType)

abstract `true`

- **Attribute** `name` · type `xs:string`, use `optional`
- **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Attribute** `parentName` · type `xs:string`, use `optional`
- **Attribute** `hideInEditor` · type `xs:boolean`, use `optional` — Do not show the style in the style selection in the end-users editor.
- **Attribute** `index` · type `xs:string`, use `optional`
- **Attribute** `id` · type `xs:string`, use `optional`
- **Attribute** `numberingLevel` · type `xs:string`, use `optional`
- **Wildcard attribute** · namespace `##local`, processContents `skip`
