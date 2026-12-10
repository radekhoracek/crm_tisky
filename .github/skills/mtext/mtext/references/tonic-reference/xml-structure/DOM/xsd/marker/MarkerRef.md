# MarkerRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-MarkerRefType"></a>

## MarkerRefType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractMarkerRefType`](AbstractMarkerRef.md#complexType-AbstractMarkerRefType)
        - **Ordered sequence** (1–1)
            - **Element** `InputFormat` (0–1) · type [`AbstractValueFormatDerivedTypesType`](../../../Data/xsd/format/AbstractValueFormatDerivedTypes.md#complexType-AbstractValueFormatDerivedTypesType) — Common ancestor for all value format classes.
        - **Attribute** `dataType` · type [`DataTypeEnumType`](../../../Data/xsd/DataTypeEnum.md#simpleType-DataTypeEnumType), use `optional` — The type of a data node. Affects the data node formatting and validation.

## Catalog dependencies

[AbstractMarkerRef](AbstractMarkerRef.md) · [AbstractValueFormatDerivedTypes](../../../Data/xsd/format/AbstractValueFormatDerivedTypes.md) · [DataTypeEnum](../../../Data/xsd/DataTypeEnum.md)
