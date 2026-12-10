# Target

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TargetType"></a>

## TargetType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `VisibleIf` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
    - **Element** `ForEach` (0–1) · type [`ForEachType`](../part/ForEach.md#complexType-ForEachType) — Container class for ForEach property - script and loop variable ('as variable')
    - **Element** `Replacements` (0–1) · type [`ReplaceListType`](ReplaceList.md#complexType-ReplaceListType)
    - **Element** `Copies` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Parameter` (1–1) · type [`ParameterType`](Parameter.md#complexType-ParameterType) — Defines one parameter bound to a Target.
- **Attribute** `instanceIdExpression` · type `xs:string`, use `optional`
- **Attribute** `medium` · type `xs:string`, use `optional`
- **Attribute** `outputPaging` · type [`OutputPagingEnumType`](OutputPagingEnum.md#simpleType-OutputPagingEnumType), use `optional` — Defines paging of the output produced via a Target.
- **Attribute** `computeAllData` · type `xs:boolean`, use `optional`

## Catalog dependencies

[Script](../../../Data/xsd/Script.md) · [ForEach](../part/ForEach.md) · [ReplaceList](ReplaceList.md) · [Script](../../../Data/xsd/Script.md) · [Parameter](Parameter.md) · [OutputPagingEnum](OutputPagingEnum.md)
