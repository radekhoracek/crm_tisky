# InputAreaContribution

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InputAreaContributionType"></a>

## InputAreaContributionType (complexType)

abstract `true`

- **Ordered sequence** (1–1)
    - **Element** `VisibleIf` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
- **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Attribute** `hint` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Attribute** `parentId` · type `xs:string`, use `optional` — The parentId attribute determines where in the input area this contribution will be planted into. If the parent cannot be found at runtime then this contribution will be shown among the top level elements in the input area. If this contribution is not a root contribution, i.e. if it is inside another contributions children in Group#getItems(), the parent id is ignored at runtime and the contribution is shown under its parent contribution.
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[Script](../../../Data/xsd/Script.md)
