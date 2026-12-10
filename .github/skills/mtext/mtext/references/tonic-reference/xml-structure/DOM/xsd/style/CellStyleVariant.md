# CellStyleVariant

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-CellStyleVariantType"></a>

## CellStyleVariantType (complexType)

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
            - **Element** `VerticalAlignment` (0–1) · type [`AlignmentEnumType`](proptypes/AlignmentEnum.md#simpleType-AlignmentEnumType) — Element alignment. Can be used both for horizontal or vertical alignment properties.

## Catalog dependencies

[AbstractStyleVariant](AbstractStyleVariant.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [AlignmentEnum](proptypes/AlignmentEnum.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md)
