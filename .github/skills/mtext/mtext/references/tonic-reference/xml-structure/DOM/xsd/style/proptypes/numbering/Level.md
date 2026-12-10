# Level

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-LevelType"></a>

## LevelType (complexType)

- **Ordered sequence** (1–1)
    - **Choose one alternative** (0–1)
        - **Element** `Image` (0–1) · type [`ImageDefinitionType`](ImageDefinition.md#complexType-ImageDefinitionType) — LevelDefinition implementation for numbering levels represented by an image.
        - **Element** `Symbol` (0–1) · type [`SymbolType`](Symbol.md#complexType-SymbolType) — LevelDefinition implementation for numbering levels with a bullet symbol.
        - **Element** `Text` (0–1) · type [`TextDefinitionType`](TextDefinition.md#complexType-TextDefinitionType) — LevelDefinition implementation, that represents numbering where the unique numbering text should be used for every element participating in numbering collection. There can be used more numerals style (Arabic numerals, Roman numerals,...) for numbering text.
    - **Element** `Separator` (0–1) · type [`SeparatorTypeEnumType`](SeparatorTypeEnum.md#simpleType-SeparatorTypeEnumType) — Separator between the bullet and the text of the first line of the paragraph.
    - **Element** `Tab` (0–1) · type [`TabType`](../Tab.md#complexType-TabType) — A tab stop definition
    - **Element** `FontSize` (0–1) · type `xs:string` — FontSize carries font size value.
    - **Element** `FontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
    - **Element** `FontFamily` (0–1) · type [`FontFamilyType`](../FontFamily.md#complexType-FontFamilyType) — FontFamily carries font family name.
    - **Element** `TextColor` (0–1) · type `xs:string`
- **Attribute** `number` · type `xs:int`, use `optional`
- **Attribute** `firstLineIndent` · type `xs:string`, use `optional` — Stores a distance together with its unit.
- **Attribute** `indent` · type `xs:string`, use `optional` — Stores a distance together with its unit.

## Catalog dependencies

[ImageDefinition](ImageDefinition.md) · [Symbol](Symbol.md) · [TextDefinition](TextDefinition.md) · [SeparatorTypeEnum](SeparatorTypeEnum.md) · [Tab](../Tab.md) · [FontFamily](../FontFamily.md)
