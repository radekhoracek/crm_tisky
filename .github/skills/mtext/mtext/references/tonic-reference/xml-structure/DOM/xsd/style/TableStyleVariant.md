# TableStyleVariant

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TableStyleVariantType"></a>

## TableStyleVariantType (complexType)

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
            - **Element** `Direction` (0–1) · type [`TextDirectionEnumType`](proptypes/TextDirectionEnum.md#simpleType-TextDirectionEnumType)
            - **Element** `KeepWithNext` (0–1) · type `xs:boolean`
            - **Element** `KeepWithPrevious` (0–1) · type `xs:boolean`
            - **Element** `KeepTogether` (0–1) · type `xs:boolean`
            - **Element** `BreakBefore` (0–1) · type [`BreakTypeEnumType`](proptypes/BreakTypeEnum.md#simpleType-BreakTypeEnumType) — Type of the breakBefore/breakAfter page resp. column breaking info.
            - **Element** `BreakAfter` (0–1) · type [`BreakTypeEnumType`](proptypes/BreakTypeEnum.md#simpleType-BreakTypeEnumType) — Type of the breakBefore/breakAfter page resp. column breaking info.
            - **Element** `VerticalPosition` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `HorizontalPosition` (0–1) · type [`AlignmentInParentEnumType`](proptypes/AlignmentInParentEnum.md#simpleType-AlignmentInParentEnumType) — Element alignment within its parent.
            - **Element** `Orphans` (0–1) · type `xs:integer`
            - **Element** `Widows` (0–1) · type `xs:integer`

## Catalog dependencies

[AbstractStyleVariant](AbstractStyleVariant.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [BreakTypeEnum](proptypes/BreakTypeEnum.md) · [BreakTypeEnum](proptypes/BreakTypeEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [TextDirectionEnum](proptypes/TextDirectionEnum.md) · [AlignmentInParentEnum](proptypes/AlignmentInParentEnum.md)
