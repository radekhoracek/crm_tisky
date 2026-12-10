# ParStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ParStyleType"></a>

## ParStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`ParStyleVariantListType`](ParStyleVariantList.md#complexType-ParStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `SpanStyle` (1–1) · type [`SpanStyleType`](SpanStyle.md#complexType-SpanStyleType) — Style for Span
            - **Element** `Role` (0–1) · type [`RoleTypeEnumType`](proptypes/RoleTypeEnum.md#simpleType-RoleTypeEnumType)
            - **Element** `Align` (0–1) · type [`AlignEnumType`](proptypes/AlignEnum.md#simpleType-AlignEnumType) — Text alignment
            - **Element** `LeftIndent` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `RightIndent` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `FirstIndent` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `LineSpacing` (0–1) · type [`LineSpacingType`](proptypes/LineSpacing.md#complexType-LineSpacingType) — LineSpacing allows to adjust line height based on selected LineSpacingType.
            - **Element** `Tabs` (0–1) · type [`TabsType`](proptypes/Tabs.md#complexType-TabsType) — List of tab stops
            - **Element** `NextStyle` (0–1) · type `xs:string`
            - **Element** `AllowVerticalTruncation` (0–1) · type `xs:integer`
            - **Element** `Wrap` (0–1) · type `xs:boolean`
            - **Element** `BackgroundColor` (0–1) · type `xs:string`
            - **Element** `Margin` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Padding` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Border` (0–1) · type [`BordersType`](proptypes/Borders.md#complexType-BordersType) — Rectangular element border definition
            - **Element** `SpaceBefore` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `SpaceAfter` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `BackgroundThroughSpacing` (0–1) · type [`BackgroundThroughSpacingEnumType`](proptypes/BackgroundThroughSpacingEnum.md#simpleType-BackgroundThroughSpacingEnumType)
            - **Element** `Direction` (0–1) · type [`TextDirectionEnumType`](proptypes/TextDirectionEnum.md#simpleType-TextDirectionEnumType)
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `KeepWithNext` (0–1) · type `xs:boolean`
            - **Element** `KeepWithPrevious` (0–1) · type `xs:boolean`
            - **Element** `KeepTogether` (0–1) · type `xs:boolean`
            - **Element** `BreakBefore` (0–1) · type [`BreakTypeEnumType`](proptypes/BreakTypeEnum.md#simpleType-BreakTypeEnumType) — Type of the breakBefore/breakAfter page resp. column breaking info.
            - **Element** `BreakAfter` (0–1) · type [`BreakTypeEnumType`](proptypes/BreakTypeEnum.md#simpleType-BreakTypeEnumType) — Type of the breakBefore/breakAfter page resp. column breaking info.
            - **Element** `VerticalPosition` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `DefaultNumberingStyleName` (0–1) · type `xs:string`
            - **Element** `DefaultNumberingLevel` (0–1) · type `xs:integer`
            - **Element** `Orphans` (0–1) · type `xs:integer`
            - **Element** `Widows` (0–1) · type `xs:integer`
            - **Element** `TopBorderAtPageBreak` (0–1) · type [`LineStyleType`](proptypes/LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
            - **Element** `BottomBorderAtPageBreak` (0–1) · type [`LineStyleType`](proptypes/LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
            - **Element** `NextCaseCorrection` (0–1) · type [`NextCaseCorrectionEnumType`](proptypes/NextCaseCorrectionEnum.md#simpleType-NextCaseCorrectionEnumType)
            - **Element** `IgnoreCaseCorrection` (0–1) · type `xs:boolean`
        - **Attribute** `rowindex` · type `xs:string`, use `optional`
        - **Attribute** `rowtype` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [ParStyleVariantList](ParStyleVariantList.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [LineStyle](proptypes/LineStyle.md) · [LineStyle](proptypes/LineStyle.md) · [BreakTypeEnum](proptypes/BreakTypeEnum.md) · [BreakTypeEnum](proptypes/BreakTypeEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [NextCaseCorrectionEnum](proptypes/NextCaseCorrectionEnum.md) · [AlignEnum](proptypes/AlignEnum.md) · [LineSpacing](proptypes/LineSpacing.md) · [Tabs](proptypes/Tabs.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [TextDirectionEnum](proptypes/TextDirectionEnum.md) · [SpanStyle](SpanStyle.md)
