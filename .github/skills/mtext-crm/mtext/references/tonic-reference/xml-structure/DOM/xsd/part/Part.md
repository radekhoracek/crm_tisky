# Part

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PartType"></a>

## PartType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`PartSelectorChildType`](selector/PartSelectorChild.md#complexType-PartSelectorChildType)
        - **Ordered sequence** (1–1)
            - **Element** `DataDefinition` (0–1) · type [`AbstractDataNodeDefListType`](../../../Data/xsd/AbstractDataNodeDefList.md#complexType-AbstractDataNodeDefListType) — Immutable list of generic items.
            - **Element** `UIContribution` (0–1) · type [`UIContributionType`](../ui/UIContribution.md#complexType-UIContributionType) — Container for UI contributions a part can make
            - **Element** `Style` (0–1) · type [`StyleCollectionType`](../style/StyleCollection.md#complexType-StyleCollectionType) — A collection of styles
            - **Element** `ModificationRights` (0–1) · type [`ModificationRightsType`](ModificationRights.md#complexType-ModificationRightsType) — Container object for configuration operations that are allowed or denied on a part.
            - **Element** `Switch` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Case` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
        - **Attribute** `insertionPointRules` · type `xs:string`, use `optional` — Name of insertion point resource used for restriction of models which could be inserted in this or child part.
        - **Attribute** `resolvedUri` · type `xs:string`, use `optional`
        - **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Attribute** `description` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[PartSelectorChild](selector/PartSelectorChild.md) · [AbstractDataNodeDefList](../../../Data/xsd/AbstractDataNodeDefList.md) · [UIContribution](../ui/UIContribution.md) · [StyleCollection](../style/StyleCollection.md) · [ModificationRights](ModificationRights.md) · [Script](../../../Data/xsd/Script.md) · [Script](../../../Data/xsd/Script.md)
