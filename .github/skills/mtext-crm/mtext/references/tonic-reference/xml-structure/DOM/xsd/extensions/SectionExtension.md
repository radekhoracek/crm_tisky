# SectionExtension

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-SectionExtensionType"></a>

## SectionExtensionType (complexType)

- **Complex content**
    - **Extends** · base [`ExtensionType`](Extension.md#complexType-ExtensionType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Container` (1–1) · type [`ContainerType`](../Container.md#complexType-ContainerType) — A container of flowing document content. Containers can be either stacked with other content in a parent container, or positioned absolutely on the page in a predefined region, static containers can only be positioned absolutely on the page in a predefined region. When formatting for paged media, containers start on a page they first appear, and may span multiple pages.
                    - **Element** `SectionExtensionDef` (1–1) · type [`SectionExtensionDefType`](SectionExtensionDef.md#complexType-SectionExtensionDefType)
                    - **Element** `OptionalContainer` (1–1) · type [`OptionalContainerType`](../OptionalContainer.md#complexType-OptionalContainerType)
                    - **Element** `SectionPartRef` (1–1) · type [`SectionPartRefType`](../part/ref/SectionPartRef.md#complexType-SectionPartRefType) — Section part reference
                    - **Element** `SectionPart` (1–1) · type [`SectionPartType`](../part/SectionPart.md#complexType-SectionPartType) — Document section part.
                    - **Element** `SectionPartSelector` (1–1) · type [`SectionPartSelectorType`](../part/selector/SectionPartSelector.md#complexType-SectionPartSelectorType)
                    - **Element** `PDFFormEvents` (1–1) · type [`PDFFormEventsType`](../pdf/PDFFormEvents.md#complexType-PDFFormEventsType) — Global AcroForm events JavaScript configuration. The formatter transparently converts the object to a view model including all its style properties. The view is then handled by the InlineFielFactory when creating the intermediate format (MFD) and produces a FormObj object in the MFD.
                    - **Element** `PDFRadioGroup` (1–1) · type [`PDFRadioGroupType`](../pdf/PDFRadioGroup.md#complexType-PDFRadioGroupType)
                    - **Element** `StaticContainer` (1–1) · type [`StaticContainerType`](../StaticContainer.md#complexType-StaticContainerType) — A container of static content. When formatting for paged media, static containers are repeated on every page their parent section generates and which contain their target region. Static containers are used typically for page headers, footers or watermarks content.

## Catalog dependencies

[Extension](Extension.md) · [Container](../Container.md) · [SectionExtensionDef](SectionExtensionDef.md) · [OptionalContainer](../OptionalContainer.md) · [SectionPartRef](../part/ref/SectionPartRef.md) · [SectionPart](../part/SectionPart.md) · [SectionPartSelector](../part/selector/SectionPartSelector.md) · [PDFFormEvents](../pdf/PDFFormEvents.md) · [PDFRadioGroup](../pdf/PDFRadioGroup.md) · [StaticContainer](../StaticContainer.md)
