# SectionStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-SectionStyleType"></a>

## SectionStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `EndnoteContainerStyle` (1–1) · type [`EndnoteContainerStyleType`](EndnoteContainerStyle.md#complexType-EndnoteContainerStyleType) — Style for EndnoteContainer
                    - **Element** `FootnoteContainerStyle` (1–1) · type [`FootnoteContainerStyleType`](FootnoteContainerStyle.md#complexType-FootnoteContainerStyleType) — Style for FootnoteContainer
                    - **Element** `ContainerStyle` (1–1) · type [`ContainerStyleType`](ContainerStyle.md#complexType-ContainerStyleType) — Style for Container
                    - **Element** `OptionalContainerStyle` (1–1) · type [`OptionalContainerStyleType`](OptionalContainerStyle.md#complexType-OptionalContainerStyleType) — Style for OptionalContainer
                    - **Element** `PDFFormEventsStyle` (1–1) · type [`PDFFormEventsStyleType`](PDFFormEventsStyle.md#complexType-PDFFormEventsStyleType) — Style for PDFFormEvents
                    - **Element** `PDFRadioGroupStyle` (1–1) · type [`PDFRadioGroupStyleType`](PDFRadioGroupStyle.md#complexType-PDFRadioGroupStyleType) — Style for PDFRadioGroup
                    - **Element** `StaticContainerStyle` (1–1) · type [`StaticContainerStyleType`](StaticContainerStyle.md#complexType-StaticContainerStyleType) — Style for StaticContainer
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `ResponsiveLayoutRef` (0–1) · type [`ResponsiveLayoutRefType`](proptypes/ResponsiveLayoutRef.md#complexType-ResponsiveLayoutRefType)
            - **Element** `PageLayouts` (0–1) · type [`PageLayoutsType`](proptypes/PageLayouts.md#complexType-PageLayoutsType) — Section page layouts. Contains references or inline definitions of section page layouts for each PageType.
            - **Element** `PageNumberStart` (0–1) · type `xs:string`
            - **Element** `PageSide` (0–1) · type [`PageSideEnumType`](proptypes/PageSideEnum.md#simpleType-PageSideEnumType)
            - **Element** `DuplexMode` (0–1) · type [`DuplexModeEnumType`](proptypes/DuplexModeEnum.md#simpleType-DuplexModeEnumType) — Duplex printing mode
            - **Element** `EnforceLastBackPage` (0–1) · type `xs:boolean`
            - **Element** `RelaxPaginationConstraints` (0–1) · type `xs:boolean`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [PageLayouts](proptypes/PageLayouts.md) · [PageSideEnum](proptypes/PageSideEnum.md) · [DuplexModeEnum](proptypes/DuplexModeEnum.md) · [ResponsiveLayoutRef](proptypes/ResponsiveLayoutRef.md) · [EndnoteContainerStyle](EndnoteContainerStyle.md) · [FootnoteContainerStyle](FootnoteContainerStyle.md) · [ContainerStyle](ContainerStyle.md) · [OptionalContainerStyle](OptionalContainerStyle.md) · [PDFFormEventsStyle](PDFFormEventsStyle.md) · [PDFRadioGroupStyle](PDFRadioGroupStyle.md) · [StaticContainerStyle](StaticContainerStyle.md)
