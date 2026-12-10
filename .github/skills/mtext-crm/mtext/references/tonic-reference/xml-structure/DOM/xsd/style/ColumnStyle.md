# ColumnStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ColumnStyleType"></a>

## ColumnStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`ColumnStyleVariantListType`](ColumnStyleVariantList.md#complexType-ColumnStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `CellStyle` (1–1) · type [`CellStyleType`](CellStyle.md#complexType-CellStyleType) — Style for Cell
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
            - **Element** `ColumnWidth` (0–1) · type `xs:string` — Width of a column in a table or in a container having multiple columns.

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [ColumnStyleVariantList](ColumnStyleVariantList.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [LineStyle](proptypes/LineStyle.md) · [LineStyle](proptypes/LineStyle.md) · [CellStyle](CellStyle.md)
