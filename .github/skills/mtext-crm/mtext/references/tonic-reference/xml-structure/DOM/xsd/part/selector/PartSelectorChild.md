# PartSelectorChild

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PartSelectorChildType"></a>

## PartSelectorChildType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`AbstractPartType`](../AbstractPart.md#complexType-AbstractPartType)
        - **Ordered sequence** (1–1)
            - **Element** `SelectorAssociatedDataNode` (0–1) · type [`ScriptType`](../../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
        - **Attribute** `selectorDefault` · type [`PartSelectorDefaultEnumType`](PartSelectorDefaultEnum.md#simpleType-PartSelectorDefaultEnumType), use `optional`

## Catalog dependencies

[AbstractPart](../AbstractPart.md) · [Script](../../../../Data/xsd/Script.md) · [PartSelectorDefaultEnum](PartSelectorDefaultEnum.md)
