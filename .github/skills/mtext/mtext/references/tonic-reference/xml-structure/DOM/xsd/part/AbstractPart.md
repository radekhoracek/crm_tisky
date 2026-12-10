# AbstractPart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractPartType"></a>

## AbstractPartType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`AbstractElementType`](../element/AbstractElement.md#complexType-AbstractElementType)
        - **Ordered sequence** (1–1)
            - **Element** `VisibleIf` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `ForEach` (0–1) · type [`ForEachType`](ForEach.md#complexType-ForEachType) — Container class for ForEach property - script and loop variable ('as variable')
            - **Element** `ResolvedForEach` (0–1) · type [`ResolvedForEachType`](ResolvedForEach.md#complexType-ResolvedForEachType) — Resolved ForEach, used to create the data node reference to the right instance of the loop node in the resolved ForEach loop.
            - **Element** `ForEachMarker` (0–1) · type [`ForEachMarkerType`](ForEachMarker.md#complexType-ForEachMarkerType)
            - **Element** `Validation` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `VisibleIfMarker` (0–1) · type [`VisibleIfMarkerType`](VisibleIfMarker.md#complexType-VisibleIfMarkerType)
        - **Attribute** `scriptResource` · type `xs:string`, use `optional`
        - **Attribute** `resolveLoopOnEdit` · type `xs:boolean`, use `optional` — Check if loop will be resolved into document on edit
        - **Attribute** `shareUserInput` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractElement](../element/AbstractElement.md) · [Script](../../../Data/xsd/Script.md) · [ForEach](ForEach.md) · [ResolvedForEach](ResolvedForEach.md) · [ForEachMarker](ForEachMarker.md) · [Script](../../../Data/xsd/Script.md) · [VisibleIfMarker](VisibleIfMarker.md)
