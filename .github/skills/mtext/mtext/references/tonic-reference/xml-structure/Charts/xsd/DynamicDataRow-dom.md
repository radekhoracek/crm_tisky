# DynamicDataRow-dom

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="group-charts.DynamicDataRow.Expression"></a>

## charts.DynamicDataRow.Expression (group)

- **Ordered sequence** (1–1)
    - **Element** `Expression` (1–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.

<a id="group-charts.DynamicDataRow.Format"></a>

## charts.DynamicDataRow.Format (group)

- **Choose one alternative** (1–1)
    - **Element** `DateValueFormat` (1–1) · type [`DateValueFormatType`](../../Data/xsd/format/DateValueFormat.md#complexType-DateValueFormatType) — Formats and parses date and time values using locale-sensitive or user-defined patterns.
    - **Element** `NumberValueFormat` (1–1) · type [`NumberValueFormatType`](../../Data/xsd/format/NumberValueFormat.md#complexType-NumberValueFormatType) — Formats and parses numbers using locale-sensitive or user-defined symbols, such as decimal separator, grouping separator or currency symbol. Allows defining number of fractional digits, leading zeroes, currency pattern, etc.
    - **Element** `TextValueFormat` (1–1) · type [`TextValueFormatType`](../../Data/xsd/format/TextValueFormat.md#complexType-TextValueFormatType) — Formats and parses boolean values. Appends defined prefix and suffix when formatting the value.
    - **Element** `AlternateValueFormat` (1–1) · type [`AlternateValueFormatType`](../../Data/xsd/format/AlternateValueFormat.md#complexType-AlternateValueFormatType) — Formats values using the given AbstractValueFormat. Allows parsing String values, using several alternative AbstractValueFormat - first successfully parsed object is returned.
    - **Element** `BooleanValueFormat` (1–1) · type [`BooleanValueFormatType`](../../Data/xsd/format/BooleanValueFormat.md#complexType-BooleanValueFormatType) — Formats and parses boolean values using given string representation of TRUE and FALSE values.

## Catalog dependencies

[Script](../../Data/xsd/Script.md) · [DateValueFormat](../../Data/xsd/format/DateValueFormat.md) · [NumberValueFormat](../../Data/xsd/format/NumberValueFormat.md) · [TextValueFormat](../../Data/xsd/format/TextValueFormat.md) · [AlternateValueFormat](../../Data/xsd/format/AlternateValueFormat.md) · [BooleanValueFormat](../../Data/xsd/format/BooleanValueFormat.md)
