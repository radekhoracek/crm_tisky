# VisibleIfMarker

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-VisibleIfMarkerType"></a>

## VisibleIfMarkerType (complexType)

- **Text content**
    - **Extends** · base `xs:string`
        - **Attribute** `name` · type `xs:string`, use `optional`
        - **Attribute** `occurrence` · type [`MarkerOccurrenceEnumType`](../marker/MarkerOccurrenceEnum.md#simpleType-MarkerOccurrenceEnumType), use `optional`
        - **Attribute** `scope` · type [`ForEachMarkerScopeEnumType`](ForEachMarkerScopeEnum.md#simpleType-ForEachMarkerScopeEnumType), use `optional`
        - **Attribute** `hash` · type `xs:string`, use `optional`
        - **Attribute** `type` · type [`ScriptTypeEnumType`](../../../Data/xsd/ScriptTypeEnum.md#simpleType-ScriptTypeEnumType), use `optional`

## Catalog dependencies

[MarkerOccurrenceEnum](../marker/MarkerOccurrenceEnum.md) · [ForEachMarkerScopeEnum](ForEachMarkerScopeEnum.md) · [ScriptTypeEnum](../../../Data/xsd/ScriptTypeEnum.md)
