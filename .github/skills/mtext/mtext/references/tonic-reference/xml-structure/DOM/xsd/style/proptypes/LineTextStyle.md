# LineTextStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-LineTextStyleType"></a>

## LineTextStyleType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `FontFamily` (0–1) · type [`FontFamilyType`](FontFamily.md#complexType-FontFamilyType) — FontFamily carries font family name.
    - **Element** `FontSize` (0–1) · type `xs:string` — FontSize carries font size value.
    - **Element** `FontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
    - **Element** `TextColor` (0–1) · type `xs:string`
    - **Element** `BackgroundColor` (0–1) · type `xs:string`
    - **Element** `TextAlignment` (0–1) · type [`TextAlignmentEnumType`](TextAlignmentEnum.md#simpleType-TextAlignmentEnumType)
    - **Element** `Orientation` (0–1) · type [`BorderTextOrientationEnumType`](BorderTextOrientationEnum.md#simpleType-BorderTextOrientationEnumType) — Border text orientation

## Catalog dependencies

[FontFamily](FontFamily.md) · [TextAlignmentEnum](TextAlignmentEnum.md) · [BorderTextOrientationEnum](BorderTextOrientationEnum.md)
