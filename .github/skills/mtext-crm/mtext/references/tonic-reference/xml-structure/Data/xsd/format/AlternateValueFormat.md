# AlternateValueFormat

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AlternateValueFormatType"></a>

## AlternateValueFormatType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractValueFormatType`](AbstractValueFormat.md#complexType-AbstractValueFormatType)
        - **Ordered sequence** (1–1)
            - **Element** `DefaultFormat` (0–1) · type [`AbstractValueFormatDerivedTypesType`](AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
            - **Element** `FormattingFormat` (0–1) · type [`AbstractValueFormatDerivedTypesType`](AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
            - **Element** `AbstractValueFormats` (0–1) · type [`AbstractValueFormatListType`](AbstractValueFormatList.md#complexType-AbstractValueFormatListType)

## Catalog dependencies

[AbstractValueFormat](AbstractValueFormat.md) · [AbstractValueFormatDerivedTypes](AbstractValueFormatDerivedTypes.md) · [AbstractValueFormatDerivedTypes](AbstractValueFormatDerivedTypes.md) · [AbstractValueFormatList](AbstractValueFormatList.md)
