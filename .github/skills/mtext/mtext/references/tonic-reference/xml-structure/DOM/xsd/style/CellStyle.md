# CellStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-CellStyleType"></a>

## CellStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`CellStyleVariantListType`](CellStyleVariantList.md#complexType-CellStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ContainerStyle` (1–1) · type [`ContainerStyleType`](ContainerStyle.md#complexType-ContainerStyleType) — Style for Container
            - **Element** `Role` (0–1) · type [`RoleTypeEnumType`](proptypes/RoleTypeEnum.md#simpleType-RoleTypeEnumType)
            - **Element** `BackgroundColor` (0–1) · type `xs:string`
            - **Element** `Margin` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Padding` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Border` (0–1) · type [`BordersType`](proptypes/Borders.md#complexType-BordersType) — Rectangular element border definition
            - **Element** `SpaceBefore` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `SpaceAfter` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `BackgroundThroughSpacing` (0–1) · type [`BackgroundThroughSpacingEnumType`](proptypes/BackgroundThroughSpacingEnum.md#simpleType-BackgroundThroughSpacingEnumType)
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `TopBorderAtPageBreak` (0–1) · type [`LineStyleType`](proptypes/LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
            - **Element** `BottomBorderAtPageBreak` (0–1) · type [`LineStyleType`](proptypes/LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
            - **Element** `VerticalAlignment` (0–1) · type [`AlignmentEnumType`](proptypes/AlignmentEnum.md#simpleType-AlignmentEnumType) — Element alignment. Can be used both for horizontal or vertical alignment properties.
        - **Attribute** `rowindex` · type `xs:string`, use `optional`
        - **Attribute** `rowtype` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [CellStyleVariantList](CellStyleVariantList.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [LineStyle](proptypes/LineStyle.md) · [LineStyle](proptypes/LineStyle.md) · [AlignmentEnum](proptypes/AlignmentEnum.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [ContainerStyle](ContainerStyle.md)
