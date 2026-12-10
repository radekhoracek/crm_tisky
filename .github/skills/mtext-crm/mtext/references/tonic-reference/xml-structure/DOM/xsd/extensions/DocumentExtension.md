# DocumentExtension

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DocumentExtensionType"></a>

## DocumentExtensionType (complexType)

- **Complex content**
    - **Extends** · base [`ExtensionType`](Extension.md#complexType-ExtensionType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `AttachmentSection` (1–1) · type [`AttachmentSectionType`](../AttachmentSection.md#complexType-AttachmentSectionType) — AttachmentSection allows to include external attachments into document.
                    - **Element** `DocumentExtensionDef` (1–1) · type [`DocumentExtensionDefType`](DocumentExtensionDef.md#complexType-DocumentExtensionDefType)
                    - **Element** `DocumentPart` (1–1) · type [`DocumentPartType`](../part/DocumentPart.md#complexType-DocumentPartType) — Document part.
                    - **Element** `DocumentPartRef` (1–1) · type [`DocumentPartRefType`](../part/ref/DocumentPartRef.md#complexType-DocumentPartRefType) — Document part reference
                    - **Element** `DocumentPartSelector` (1–1) · type [`DocumentPartSelectorType`](../part/selector/DocumentPartSelector.md#complexType-DocumentPartSelectorType)
                    - **Element** `Section` (1–1) · type [`SectionType`](../Section.md#complexType-SectionType) — A logical section of the document. When formatting for paged media, generates one or more pages, each section always starts a new page. Defines layout (paper size, headers, footers, regions, watermarks, paper source...) of the pages it generates.

## Catalog dependencies

[Extension](Extension.md) · [AttachmentSection](../AttachmentSection.md) · [DocumentExtensionDef](DocumentExtensionDef.md) · [DocumentPart](../part/DocumentPart.md) · [DocumentPartRef](../part/ref/DocumentPartRef.md) · [DocumentPartSelector](../part/selector/DocumentPartSelector.md) · [Section](../Section.md)
