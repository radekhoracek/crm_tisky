# GuideContribution

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-GuideContributionType"></a>

## GuideContributionType (complexType)

abstract `true`

- **Ordered sequence** (1–1)
    - **Element** `VisibleIf` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
    - **Element** `Collapse` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
- **Attribute** `id` · type `xs:string`, use `optional` — Get ID of this contribution as specified at design time. Contributions with the same ID are merged together at runtime.
- **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Attribute** `parentId` · type `xs:string`, use `optional` — The parentId attribute determines where in the guide area this contribution will be planted into. If the parent cannot be found at runtime, then this contribution will be shown at among the top level elements in the guide. If this guide contribution is not a root contribution, i.e. is inside another contributions children in #getItems(), the parent id is ignored at runtime, and the contribution is shown under its parent contribution.
- **Attribute** `hint` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[Script](../../../Data/xsd/Script.md) · [Script](../../../Data/xsd/Script.md)
