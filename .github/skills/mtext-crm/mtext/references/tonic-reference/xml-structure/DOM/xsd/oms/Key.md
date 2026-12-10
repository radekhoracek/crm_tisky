# Key

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-KeyType"></a>

## KeyType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractOmsLogicElementType`](AbstractOmsLogicElement.md#complexType-AbstractOmsLogicElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Name` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Expression` (0–1) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
        - **Attribute** `scope` · type [`KeyScopeEnumType`](KeyScopeEnum.md#simpleType-KeyScopeEnumType), use `optional` — Enum type for Key Scope in RendererMetadata
        - **Attribute** `ignoreWhenEmpty` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractOmsLogicElement](AbstractOmsLogicElement.md) · [Script](../../../Data/xsd/Script.md) · [Script](../../../Data/xsd/Script.md) · [KeyScopeEnum](KeyScopeEnum.md)
