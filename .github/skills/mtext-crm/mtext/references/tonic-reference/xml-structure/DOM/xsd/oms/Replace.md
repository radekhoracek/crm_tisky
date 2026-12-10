# Replace

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ReplaceType"></a>

## ReplaceType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `From` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
    - **Element** `To` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
    - **Element** `ForEach` (0–1) · type [`ForEachType`](../part/ForEach.md#complexType-ForEachType) — Container class for ForEach property - script and loop variable ('as variable')
- **Attribute** `type` · type [`ReplaceTypeEnumType`](ReplaceTypeEnum.md#simpleType-ReplaceTypeEnumType), use `optional`
- **Attribute** `scope` · type [`ReplaceScopeEnumType`](ReplaceScopeEnum.md#simpleType-ReplaceScopeEnumType), use `optional`
- **Attribute** `replaceToParameter` · type `xs:boolean`, use `optional` — Indicates if the result of the evaluation of the "To" script should be interpreted as M/OMS split target parameter name, and the replace operation should use the parameter value as text to replace to.

## Catalog dependencies

[Script](../../../Data/xsd/Script.md) · [Script](../../../Data/xsd/Script.md) · [ForEach](../part/ForEach.md) · [ReplaceTypeEnum](ReplaceTypeEnum.md) · [ReplaceScopeEnum](ReplaceScopeEnum.md)
