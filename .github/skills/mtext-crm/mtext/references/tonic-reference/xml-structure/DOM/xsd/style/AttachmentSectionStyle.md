# AttachmentSectionStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AttachmentSectionStyleType"></a>

## AttachmentSectionStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`AttachmentSectionStyleVariantListType`](AttachmentSectionStyleVariantList.md#complexType-AttachmentSectionStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `StaticContainerStyle` (1–1) · type [`StaticContainerStyleType`](StaticContainerStyle.md#complexType-StaticContainerStyleType) — Style for StaticContainer
            - **Element** `OriginalPageSizes` (0–1) · type `xs:boolean`
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `RegionRef` (0–1) · type `xs:string`
            - **Element** `Region` (0–1) · type [`RegionType`](proptypes/Region.md#complexType-RegionType) — A page region definition
            - **Element** `ResponsiveLayoutRef` (0–1) · type [`ResponsiveLayoutRefType`](proptypes/ResponsiveLayoutRef.md#complexType-ResponsiveLayoutRefType)
            - **Element** `PageLayouts` (0–1) · type [`PageLayoutsType`](proptypes/PageLayouts.md#complexType-PageLayoutsType) — Section page layouts. Contains references or inline definitions of section page layouts for each PageType.
            - **Element** `PageNumberStart` (0–1) · type `xs:string`
            - **Element** `PageSide` (0–1) · type [`PageSideEnumType`](proptypes/PageSideEnum.md#simpleType-PageSideEnumType)
            - **Element** `DuplexMode` (0–1) · type [`DuplexModeEnumType`](proptypes/DuplexModeEnum.md#simpleType-DuplexModeEnumType) — Duplex printing mode
            - **Element** `EnforceLastBackPage` (0–1) · type `xs:boolean`
            - **Element** `RelaxPaginationConstraints` (0–1) · type `xs:boolean`
            - **Element** `Width` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `Height` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `FillContainerWidth` (0–1) · type `xs:boolean`
            - **Element** `FillContainerHeight` (0–1) · type `xs:boolean`
            - **Element** `Stretch` (0–1) · type [`StretchEnumType`](proptypes/StretchEnum.md#simpleType-StretchEnumType) — Image stretch option
            - **Element** `VerticalAlignment` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `HorizontalAlignment` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
        - **Attribute** `minPageWidth` · type `xs:string`, use `optional`
        - **Attribute** `maxPageWidth` · type `xs:string`, use `optional`
        - **Attribute** `minPageHeight` · type `xs:string`, use `optional`
        - **Attribute** `maxPageHeight` · type `xs:string`, use `optional`
        - **Attribute** `pageOrientation` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [AttachmentSectionStyleVariantList](AttachmentSectionStyleVariantList.md) · [PageLayouts](proptypes/PageLayouts.md) · [PageSideEnum](proptypes/PageSideEnum.md) · [DuplexModeEnum](proptypes/DuplexModeEnum.md) · [ResponsiveLayoutRef](proptypes/ResponsiveLayoutRef.md) · [StretchEnum](proptypes/StretchEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [Region](proptypes/Region.md) · [StaticContainerStyle](StaticContainerStyle.md)
