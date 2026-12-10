# AbstractSection

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractSectionType"></a>

## AbstractSectionType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`NonLeafContentElementType`](NonLeafContentElement.md#complexType-NonLeafContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `OutputSettings` (0–1) · type [`OutputSettingsType`](oms/OutputSettings.md#complexType-OutputSettingsType) — Output management system related settings of a Document or Section.
            - **Element** `DynamicPageNumberStart` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `OutputSettingsRef` (0–1) · type [`OutputSettingsRefType`](OutputSettingsRef.md#complexType-OutputSettingsRefType) — Reference to reusable output settings resource

## Catalog dependencies

[NonLeafContentElement](NonLeafContentElement.md) · [OutputSettings](oms/OutputSettings.md) · [Script](../../Data/xsd/Script.md) · [OutputSettingsRef](OutputSettingsRef.md)
