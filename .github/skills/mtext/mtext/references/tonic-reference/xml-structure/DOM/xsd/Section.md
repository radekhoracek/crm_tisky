# Section

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-SectionType"></a>

## SectionType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractSectionType`](AbstractSection.md#complexType-AbstractSectionType)
        - **Ordered sequence** (1–1)
            - **Element** `FootnoteContainer` (0–1) · type [`FootnoteContainerType`](FootnoteContainer.md#complexType-FootnoteContainerType) — A specialized container for the footnote content.
            - **Element** `EndnoteContainer` (0–1) · type [`EndnoteContainerType`](EndnoteContainer.md#complexType-EndnoteContainerType) — A specialized container for the Endnote content.
            - **Element** `Style` (0–1) · type [`SectionStyleType`](style/SectionStyle.md#complexType-SectionStyleType) — Style for Section
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Container` (1–1) · type [`ContainerType`](Container.md#complexType-ContainerType) — A container of flowing document content. Containers can be either stacked with other content in a parent container, or positioned absolutely on the page in a predefined region, static containers can only be positioned absolutely on the page in a predefined region. When formatting for paged media, containers start on a page they first appear, and may span multiple pages.
                    - **Element** `SectionExtensionDef` (1–1) · type [`SectionExtensionDefType`](extensions/SectionExtensionDef.md#complexType-SectionExtensionDefType)
                    - **Element** `OptionalContainer` (1–1) · type [`OptionalContainerType`](OptionalContainer.md#complexType-OptionalContainerType)
                    - **Element** `SectionPartRef` (1–1) · type [`SectionPartRefType`](part/ref/SectionPartRef.md#complexType-SectionPartRefType) — Section part reference
                    - **Element** `SectionPart` (1–1) · type [`SectionPartType`](part/SectionPart.md#complexType-SectionPartType) — Document section part.
                    - **Element** `SectionPartSelector` (1–1) · type [`SectionPartSelectorType`](part/selector/SectionPartSelector.md#complexType-SectionPartSelectorType)
                    - **Element** `PDFFormEvents` (1–1) · type [`PDFFormEventsType`](pdf/PDFFormEvents.md#complexType-PDFFormEventsType) — Global AcroForm events JavaScript configuration. The formatter transparently converts the object to a view model including all its style properties. The view is then handled by the InlineFielFactory when creating the intermediate format (MFD) and produces a FormObj object in the MFD.
                    - **Element** `PDFRadioGroup` (1–1) · type [`PDFRadioGroupType`](pdf/PDFRadioGroup.md#complexType-PDFRadioGroupType)
                    - **Element** `StaticContainer` (1–1) · type [`StaticContainerType`](StaticContainer.md#complexType-StaticContainerType) — A container of static content. When formatting for paged media, static containers are repeated on every page their parent section generates and which contain their target region. Static containers are used typically for page headers, footers or watermarks content.
        - **Attribute** `title` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractSection](AbstractSection.md) · [FootnoteContainer](FootnoteContainer.md) · [EndnoteContainer](EndnoteContainer.md) · [SectionStyle](style/SectionStyle.md) · [Container](Container.md) · [SectionExtensionDef](extensions/SectionExtensionDef.md) · [OptionalContainer](OptionalContainer.md) · [SectionPartRef](part/ref/SectionPartRef.md) · [SectionPart](part/SectionPart.md) · [SectionPartSelector](part/selector/SectionPartSelector.md) · [PDFFormEvents](pdf/PDFFormEvents.md) · [PDFRadioGroup](pdf/PDFRadioGroup.md) · [StaticContainer](StaticContainer.md)
