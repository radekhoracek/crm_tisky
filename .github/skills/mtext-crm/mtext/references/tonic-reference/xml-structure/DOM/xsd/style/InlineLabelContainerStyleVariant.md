# InlineLabelContainerStyleVariant

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-InlineLabelContainerStyleVariantType"></a>

## InlineLabelContainerStyleVariantType (complexType)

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
            - **Element** `Position` (0–1) · type [`InlineLabelPositionEnumType`](../InlineLabelPositionEnum.md#simpleType-InlineLabelPositionEnumType) — Defines position for InlineLabel.
            - **Element** `Height` (0–1) · type `xs:string` — Element size (currently used for element height) with a few special values AUTO - act as if the element size was not set at all, i.e. use the content height FILL - fill all the available space (all that remains in a parent which has an absolute height, or all that remains in the current region if there is no such parent).
            - **Element** `VerticalOverflow` (0–1) · type [`VerticalOverflowEnumType`](proptypes/VerticalOverflowEnum.md#simpleType-VerticalOverflowEnumType) — Handling of vertical overflow
            - **Element** `HorizontalOverflow` (0–1) · type [`HorizontalOverflowEnumType`](proptypes/HorizontalOverflowEnum.md#simpleType-HorizontalOverflowEnumType) — HorizontalOverflow defines behaviour in case of a horizontal overflow of content in element with a fixed width
            - **Element** `ContentRotation` (0–1) · type [`RotationEnumType`](proptypes/RotationEnum.md#simpleType-RotationEnumType) — Enumeration of the possible rotation of the region content.
            - **Element** `VerticalAlignment` (0–1) · type [`AlignmentEnumType`](proptypes/AlignmentEnum.md#simpleType-AlignmentEnumType) — Element alignment. Can be used both for horizontal or vertical alignment properties.

## Catalog dependencies

[AbstractStyleVariant](AbstractStyleVariant.md) · [InlineLabelPositionEnum](../InlineLabelPositionEnum.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [VerticalOverflowEnum](proptypes/VerticalOverflowEnum.md) · [HorizontalOverflowEnum](proptypes/HorizontalOverflowEnum.md) · [RotationEnum](proptypes/RotationEnum.md) · [AlignmentEnum](proptypes/AlignmentEnum.md)
