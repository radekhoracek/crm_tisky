# TextDefinition

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TextDefinitionType"></a>

## TextDefinitionType (complexType)

- **Attribute** `startValue` · type `xs:int`, use `optional`
- **Attribute** `restartValue` · type `xs:int`, use `optional`
- **Attribute** `format` · type [`NumberingFormatEnumType`](NumberingFormatEnum.md#simpleType-NumberingFormatEnumType), use `optional` — Defines supported numbering formats.
- **Attribute** `pattern` · type `xs:string`, use `optional`
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[NumberingFormatEnum](NumberingFormatEnum.md)
