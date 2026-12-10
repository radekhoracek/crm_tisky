# AttachmentSection

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AttachmentSectionType"></a>

## AttachmentSectionType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractSectionType`](AbstractSection.md#complexType-AbstractSectionType)
        - **Ordered sequence** (1–1)
            - **Element** `PDFFormFieldMapping` (0–1) · type [`PDFFormFieldMappingType`](PDFFormFieldMapping.md#complexType-PDFFormFieldMappingType) — Assigns data to form fields of a PDF attachment containing an AcroForm. When rendering the attachment, the fields will be filled-in by the data.
            - **Element** `DataUri` (0–1) · type [`DataUriType`](part/ref/DataUri.md#complexType-DataUriType) — Container class for DataUri property
            - **Element** `Style` (0–1) · type [`AttachmentSectionStyleType`](style/AttachmentSectionStyle.md#complexType-AttachmentSectionStyleType) — Style for AttachmentSection
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `SectionPartRef` (1–1) · type [`SectionPartRefType`](part/ref/SectionPartRef.md#complexType-SectionPartRefType) — Section part reference
                    - **Element** `SectionPart` (1–1) · type [`SectionPartType`](part/SectionPart.md#complexType-SectionPartType) — Document section part.
                    - **Element** `SectionPartSelector` (1–1) · type [`SectionPartSelectorType`](part/selector/SectionPartSelector.md#complexType-SectionPartSelectorType)
                    - **Element** `StaticContainer` (1–1) · type [`StaticContainerType`](StaticContainer.md#complexType-StaticContainerType) — A container of static content. When formatting for paged media, static containers are repeated on every page their parent section generates and which contain their target region. Static containers are used typically for page headers, footers or watermarks content.
        - **Attribute** `url` · type `xs:string`, use `optional`
        - **Attribute** `pageRange` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractSection](AbstractSection.md) · [PDFFormFieldMapping](PDFFormFieldMapping.md) · [DataUri](part/ref/DataUri.md) · [AttachmentSectionStyle](style/AttachmentSectionStyle.md) · [SectionPartRef](part/ref/SectionPartRef.md) · [SectionPart](part/SectionPart.md) · [SectionPartSelector](part/selector/SectionPartSelector.md) · [StaticContainer](StaticContainer.md)
