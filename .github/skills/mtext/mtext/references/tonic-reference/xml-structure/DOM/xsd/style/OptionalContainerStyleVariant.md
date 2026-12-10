# OptionalContainerStyleVariant

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-OptionalContainerStyleVariantType"></a>

## OptionalContainerStyleVariantType (complexType)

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
            - **Element** `BorderTextStyle` (0–1) · type [`BorderTextStyleType`](proptypes/BorderTextStyle.md#complexType-BorderTextStyleType) — Style property for text inside borders
            - **Element** `ColumnsDefinition` (0–1) · type [`ColumnsDefinitionType`](proptypes/ColumnsDefinition.md#complexType-ColumnsDefinitionType) — Container for an individual ColumnDefinitions.
            - **Element** `KeepWithNext` (0–1) · type `xs:boolean`
            - **Element** `KeepWithPrevious` (0–1) · type `xs:boolean`
            - **Element** `KeepTogether` (0–1) · type `xs:boolean`
            - **Element** `BreakBefore` (0–1) · type [`BreakTypeEnumType`](proptypes/BreakTypeEnum.md#simpleType-BreakTypeEnumType) — Type of the breakBefore/breakAfter page resp. column breaking info.
            - **Element** `BreakAfter` (0–1) · type [`BreakTypeEnumType`](proptypes/BreakTypeEnum.md#simpleType-BreakTypeEnumType) — Type of the breakBefore/breakAfter page resp. column breaking info.
            - **Element** `VerticalPosition` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `HorizontalPosition` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `Height` (0–1) · type `xs:string` — Element size (currently used for element height) with a few special values AUTO - act as if the element size was not set at all, i.e. use the content height FILL - fill all the available space (all that remains in a parent which has an absolute height, or all that remains in the current region if there is no such parent).
            - **Element** `VerticalOverflow` (0–1) · type [`VerticalOverflowEnumType`](proptypes/VerticalOverflowEnum.md#simpleType-VerticalOverflowEnumType) — Handling of vertical overflow
            - **Element** `HorizontalOverflow` (0–1) · type [`HorizontalOverflowEnumType`](proptypes/HorizontalOverflowEnum.md#simpleType-HorizontalOverflowEnumType) — HorizontalOverflow defines behaviour in case of a horizontal overflow of content in element with a fixed width
            - **Element** `ContentRotation` (0–1) · type [`RotationEnumType`](proptypes/RotationEnum.md#simpleType-RotationEnumType) — Enumeration of the possible rotation of the region content.
            - **Element** `VerticalAlignment` (0–1) · type [`AlignmentEnumType`](proptypes/AlignmentEnum.md#simpleType-AlignmentEnumType) — Element alignment. Can be used both for horizontal or vertical alignment properties.

## Catalog dependencies

[AbstractStyleVariant](AbstractStyleVariant.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [BreakTypeEnum](proptypes/BreakTypeEnum.md) · [BreakTypeEnum](proptypes/BreakTypeEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [ColumnsDefinition](proptypes/ColumnsDefinition.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [VerticalOverflowEnum](proptypes/VerticalOverflowEnum.md) · [HorizontalOverflowEnum](proptypes/HorizontalOverflowEnum.md) · [RotationEnum](proptypes/RotationEnum.md) · [AlignmentEnum](proptypes/AlignmentEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [BorderTextStyle](proptypes/BorderTextStyle.md)
