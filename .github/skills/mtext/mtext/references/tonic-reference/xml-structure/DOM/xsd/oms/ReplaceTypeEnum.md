# ReplaceTypeEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-ReplaceTypeEnumType"></a>

## ReplaceTypeEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `insert` — This type of replace only inserts new text instead of the old one
    - **Allowed value** `overwrite` — This type of replace overwrites the old text with the new text. Content after the old text in the document can be overwritten.
    - **Allowed value** `eq_length` — This type of replace writes new text in the place of the old text, but the written text will have exactly the same length as the old one.
