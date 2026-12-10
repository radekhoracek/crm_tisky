# PartSelector

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PartSelectorType"></a>

## PartSelectorType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`PartSelectorChildType`](PartSelectorChild.md#complexType-PartSelectorChildType)
        - **Attribute** `constraint` · type [`PartSelectorConstraintEnumType`](PartSelectorConstraintEnum.md#simpleType-PartSelectorConstraintEnumType), use `optional`
        - **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Attribute** `optional` · type `xs:boolean`, use `optional`
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[PartSelectorChild](PartSelectorChild.md) · [PartSelectorConstraintEnum](PartSelectorConstraintEnum.md)
