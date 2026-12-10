# DocumentPart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DocumentPartType"></a>

## DocumentPartType (complexType)

- **Complex content**
    - **Extends** · base [`PartType`](Part.md#complexType-PartType)
        - **Ordered sequence** (1–1)
            - **Element** `OutputSettings` (0–1) · type [`OutputSettingsType`](../oms/OutputSettings.md#complexType-OutputSettingsType) — Output management system related settings of a Document or Section.
            - **Element** `OutputSettingsRef` (0–1) · type [`OutputSettingsRefType`](../OutputSettingsRef.md#complexType-OutputSettingsRefType) — Reference to reusable output settings resource
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `AttachmentSection` (1–1) · type [`AttachmentSectionType`](../AttachmentSection.md#complexType-AttachmentSectionType) — AttachmentSection allows to include external attachments into document.
                    - **Element** `DocumentExtensionDef` (1–1) · type [`DocumentExtensionDefType`](../extensions/DocumentExtensionDef.md#complexType-DocumentExtensionDefType)
                    - **Element** `DocumentPart` (1–1) · type [`DocumentPartType`](#complexType-DocumentPartType) — Document part.
                    - **Element** `DocumentPartRef` (1–1) · type [`DocumentPartRefType`](ref/DocumentPartRef.md#complexType-DocumentPartRefType) — Document part reference
                    - **Element** `DocumentPartSelector` (1–1) · type [`DocumentPartSelectorType`](selector/DocumentPartSelector.md#complexType-DocumentPartSelectorType)
                    - **Element** `Section` (1–1) · type [`SectionType`](../Section.md#complexType-SectionType) — A logical section of the document. When formatting for paged media, generates one or more pages, each section always starts a new page. Defines layout (paper size, headers, footers, regions, watermarks, paper source...) of the pages it generates.
        - **Attribute** `logicalDocument` · type `xs:boolean`, use `optional` — Indicates that this document part forms a "logical document", i.e. a part of the document which has its own page numbering etc.

## Catalog dependencies

[Part](Part.md) · [OutputSettings](../oms/OutputSettings.md) · [OutputSettingsRef](../OutputSettingsRef.md) · [AttachmentSection](../AttachmentSection.md) · [DocumentExtensionDef](../extensions/DocumentExtensionDef.md) · [DocumentPart]() · [DocumentPartRef](ref/DocumentPartRef.md) · [DocumentPartSelector](selector/DocumentPartSelector.md) · [Section](../Section.md)
