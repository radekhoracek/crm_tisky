# SpanStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-SpanStyleType"></a>

## SpanStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`SpanStyleVariantListType`](SpanStyleVariantList.md#complexType-SpanStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `InlineImageStyle` (1–1) · type [`InlineImageStyleType`](InlineImageStyle.md#complexType-InlineImageStyleType) — Style for InlineImage
                    - **Element** `InlineFieldStyle` (1–1) · type [`InlineFieldStyleType`](InlineFieldStyle.md#complexType-InlineFieldStyleType) — Style for InlineField
                    - **Element** `InlineRadioButtonStyle` (1–1) · type [`InlineRadioButtonStyleType`](InlineRadioButtonStyle.md#complexType-InlineRadioButtonStyleType) — Style for InlineRadioButton
                    - **Element** `InlinePushButtonStyle` (1–1) · type [`InlinePushButtonStyleType`](InlinePushButtonStyle.md#complexType-InlinePushButtonStyleType) — Style for InlinePushButton
                    - **Element** `InlineSignatureStyle` (1–1) · type [`InlineSignatureStyleType`](InlineSignatureStyle.md#complexType-InlineSignatureStyleType) — Style for InlineSignature
            - **Element** `Role` (0–1) · type [`RoleTypeEnumType`](proptypes/RoleTypeEnum.md#simpleType-RoleTypeEnumType)
            - **Element** `BackgroundColor` (0–1) · type `xs:string`
            - **Element** `Margin` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Padding` (0–1) · type [`IndentsType`](proptypes/Indents.md#complexType-IndentsType) — Collection of top, right, bottom and left indents. Used as property type for an element margin and padding.
            - **Element** `Border` (0–1) · type [`BordersType`](proptypes/Borders.md#complexType-BordersType) — Rectangular element border definition
            - **Element** `SpaceBefore` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `SpaceAfter` (0–1) · type [`SpacingType`](proptypes/Spacing.md#complexType-SpacingType) — The before/after spacing of an object.
            - **Element** `BackgroundThroughSpacing` (0–1) · type [`BackgroundThroughSpacingEnumType`](proptypes/BackgroundThroughSpacingEnum.md#simpleType-BackgroundThroughSpacingEnumType)
            - **Element** `Direction` (0–1) · type [`TextDirectionEnumType`](proptypes/TextDirectionEnum.md#simpleType-TextDirectionEnumType)
            - **Element** `Bookmark` (0–1) · type [`BookmarkTypeEnumType`](proptypes/BookmarkTypeEnum.md#simpleType-BookmarkTypeEnumType) — Type of the bookmark which defines how a bookmark should be highlighted in the editor.
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `Hidden` (0–1) · type `xs:boolean`
            - **Element** `HyperlinkUnderline` (0–1) · type `xs:boolean`
            - **Element** `HyperlinkColor` (0–1) · type `xs:string`
            - **Element** `Hyphenation` (0–1) · type `xs:boolean`
            - **Element** `Spellchecking` (0–1) · type `xs:boolean`
            - **Element** `Language` (0–1) · type [`LanguageType`](../../../Data/xsd/Language.md#complexType-LanguageType) — Replacement of java.lang.Locale which is not supported by GWT. This class uses the same language/country/variant structure as java.lang.Locale.
            - **Element** `DecimalFormats` (0–1) · type [`DecimalFormatSymbolsType`](proptypes/DecimalFormatSymbols.md#complexType-DecimalFormatSymbolsType) — Decimal and thousands grouping separator character definition
            - **Element** `ReduceMultipleBlanks` (0–1) · type `xs:boolean`
            - **Element** `MarkerName` (0–1) · type `xs:string`
            - **Element** `PageNumberPattern` (0–1)
                - **Complex type**
                    - **Text content**
                        - **Extends** · base `xs:string`
                            - **Wildcard attribute** · namespace `##local`, processContents `skip`
            - **Element** `PageNumberFormat` (0–1) · type [`NumberingFormatEnumType`](proptypes/numbering/NumberingFormatEnum.md#simpleType-NumberingFormatEnumType) — Defines supported numbering formats.
            - **Element** `PageCountPattern` (0–1)
                - **Complex type**
                    - **Text content**
                        - **Extends** · base `xs:string`
                            - **Wildcard attribute** · namespace `##local`, processContents `skip`
            - **Element** `PageCountFormat` (0–1) · type [`NumberingFormatEnumType`](proptypes/numbering/NumberingFormatEnum.md#simpleType-NumberingFormatEnumType) — Defines supported numbering formats.
            - **Element** `Wrap` (0–1) · type [`SpanWrapEnumType`](proptypes/SpanWrapEnum.md#simpleType-SpanWrapEnumType) — Line wrapping enum
            - **Element** `NextCaseCorrection` (0–1) · type [`NextCaseCorrectionEnumType`](proptypes/NextCaseCorrectionEnum.md#simpleType-NextCaseCorrectionEnumType)
            - **Element** `IgnoreCaseCorrection` (0–1) · type `xs:boolean`
            - **Element** `FontSize` (0–1) · type `xs:string` — FontSize carries font size value.
            - **Element** `FontFamily` (0–1) · type [`FontFamilyType`](proptypes/FontFamily.md#complexType-FontFamilyType) — FontFamily carries font family name.
            - **Element** `FontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
            - **Element** `TextColor` (0–1) · type `xs:string`
            - **Element** `BaseFontSize` (0–1) · type `xs:string`
            - **Element** `CharHeight` (0–1) · type `xs:string`
        - **Attribute** `rowindex` · type `xs:string`, use `optional`
        - **Attribute** `rowtype` · type `xs:string`, use `optional`
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [SpanStyleVariantList](SpanStyleVariantList.md) · [Indents](proptypes/Indents.md) · [Indents](proptypes/Indents.md) · [Borders](proptypes/Borders.md) · [Spacing](proptypes/Spacing.md) · [Spacing](proptypes/Spacing.md) · [BackgroundThroughSpacingEnum](proptypes/BackgroundThroughSpacingEnum.md) · [FontFamily](proptypes/FontFamily.md) · [NextCaseCorrectionEnum](proptypes/NextCaseCorrectionEnum.md) · [Language](../../../Data/xsd/Language.md) · [DecimalFormatSymbols](proptypes/DecimalFormatSymbols.md) · [RoleTypeEnum](proptypes/RoleTypeEnum.md) · [SpanWrapEnum](proptypes/SpanWrapEnum.md) · [NumberingFormatEnum](proptypes/numbering/NumberingFormatEnum.md) · [NumberingFormatEnum](proptypes/numbering/NumberingFormatEnum.md) · [TextDirectionEnum](proptypes/TextDirectionEnum.md) · [BookmarkTypeEnum](proptypes/BookmarkTypeEnum.md) · [InlineImageStyle](InlineImageStyle.md) · [InlineFieldStyle](InlineFieldStyle.md) · [InlineRadioButtonStyle](InlineRadioButtonStyle.md) · [InlinePushButtonStyle](InlinePushButtonStyle.md) · [InlineSignatureStyle](InlineSignatureStyle.md)
