# AbstractMarkerRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractMarkerRefType"></a>

## AbstractMarkerRefType (complexType)

abstract `true`

- **Ordered sequence** (1–1)
    - **Element** `Placeholder` (0–1) · type `xs:string` — The placeholder text to use during document formatting to reserve space for the final computed marker reference value. It is also printed in case no valid marker is found for this reference (in such case a formatting error is raised also)
    - **Element** `OutputFormat` (0–1) · type [`AbstractValueFormatDerivedTypesType`](../../../Data/xsd/format/AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
    - **Element** `Script` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
- **Attribute** `occurrence` · type [`MarkerOccurrenceEnumType`](MarkerOccurrenceEnum.md#simpleType-MarkerOccurrenceEnumType), use `optional` — MarkerOccurrence defines required occurrence in relevant scope.
- **Attribute** `scope` · type [`MarkerScopeEnumType`](MarkerScopeEnum.md#simpleType-MarkerScopeEnumType), use `optional` — MarkerScope defines range of evaluated markers.
- **Attribute** `operation` · type [`MarkerOperationEnumType`](MarkerOperationEnum.md#simpleType-MarkerOperationEnumType), use `optional` — Marker operation defines how the markers found using one of the "ALL" marker positions should be concatenated. There are some built-in operations and one which sends the markers to a user defined script.
- **Attribute** `name` · type `xs:string`, use `optional`
- **Attribute** `produceHyperlink` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractValueFormatDerivedTypes](../../../Data/xsd/format/AbstractValueFormatDerivedTypes.md) · [Script](../../../Data/xsd/Script.md) · [MarkerOccurrenceEnum](MarkerOccurrenceEnum.md) · [MarkerScopeEnum](MarkerScopeEnum.md) · [MarkerOperationEnum](MarkerOperationEnum.md)
