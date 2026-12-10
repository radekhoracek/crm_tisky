# AbstractValueFormatList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractValueFormatListType"></a>

## AbstractValueFormatListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `AlternateValueFormat` (0–many) · type [`AlternateValueFormatType`](AlternateValueFormat.md#complexType-AlternateValueFormatType) — Formats values using the given AbstractValueFormat. Allows parsing String values, using several alternative AbstractValueFormat - first successfully parsed object is returned.
        - **Element** `BooleanValueFormat` (0–many) · type [`BooleanValueFormatType`](BooleanValueFormat.md#complexType-BooleanValueFormatType) — Formats and parses boolean values using given string representation of TRUE and FALSE values.
        - **Element** `DateValueFormat` (0–many) · type [`DateValueFormatType`](DateValueFormat.md#complexType-DateValueFormatType) — Formats and parses date and time values using locale-sensitive or user-defined patterns.
        - **Element** `NumberValueFormat` (0–many) · type [`NumberValueFormatType`](NumberValueFormat.md#complexType-NumberValueFormatType) — Formats and parses numbers using locale-sensitive or user-defined symbols, such as decimal separator, grouping separator or currency symbol. Allows defining number of fractional digits, leading zeroes, currency pattern, etc.
        - **Element** `TextValueFormat` (0–many) · type [`TextValueFormatType`](TextValueFormat.md#complexType-TextValueFormatType) — Formats and parses boolean values. Appends defined prefix and suffix when formatting the value.

## Catalog dependencies

[AlternateValueFormat](AlternateValueFormat.md) · [BooleanValueFormat](BooleanValueFormat.md) · [DateValueFormat](DateValueFormat.md) · [NumberValueFormat](NumberValueFormat.md) · [TextValueFormat](TextValueFormat.md)
