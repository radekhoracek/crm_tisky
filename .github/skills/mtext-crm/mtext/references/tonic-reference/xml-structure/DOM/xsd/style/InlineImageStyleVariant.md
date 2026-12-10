# InlineImageStyleVariant

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InlineImageStyleVariantType"></a>

## InlineImageStyleVariantType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleVariantType`](AbstractStyleVariant.md#complexType-AbstractStyleVariantType)
        - **Ordered sequence** (1–1)
            - **Element** `Role` (0–1) · type [`RoleTypeEnumType`](proptypes/RoleTypeEnum.md#simpleType-RoleTypeEnumType)
            - **Element** `BackgroundColor` (0–1) · type `xs:string`
            - **Element** `Margin` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Padding` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Border` (0–1) · type [`BordersType`](proptypes/Borders.md#complexType-BordersType) — Rectangular element border definition
            - **Element** `SpaceBefore` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `SpaceAfter` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `BackgroundThroughSpacing` (0–1) · type [`BackgroundThroughSpacingEnumType`](proptypes/BackgroundThroughSpacingEnum.md#simpleType-BackgroundThroughSpacingEnumType)
            - **Element** `WrapText` (0–1) · type [`WrapTextEnumType`](proptypes/WrapTextEnum.md#simpleType-WrapTextEnumType) — Determines whether text is wrapped around or through an image.
            - **Element** `ShiftX` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `ShiftY` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `Hidden` (0–1) · type `xs:boolean`
            - **Element** `Width` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `Height` (0–1) · type `xs:string` — Stores a distance together with its unit.
            - **Element** `FillContainerWidth` (0–1) · type `xs:boolean`
            - **Element** `FillContainerHeight` (0–1) · type `xs:boolean`
            - **Element** `Stretch` (0–1) · type [`StretchEnumType`](proptypes/StretchEnum.md#simpleType-StretchEnumType) — Image stretch option
            - **Element** `VerticalAlignment` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `HorizontalAlignment` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.

## Catalog dependencies

[AbstractStyleVariant](AbstractStyleVariant.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [StretchEnum](proptypes/StretchEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [WrapTextEnum](proptypes/WrapTextEnum.md)
