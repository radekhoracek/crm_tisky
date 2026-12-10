# DynamicDataRow

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-DynamicDataRowType"></a>

## DynamicDataRowType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractDataRowType`](AbstractDataRow.md#complexType-AbstractDataRowType)
        - **Ordered sequence** (1–1)
            - **Group** (0–1) · ref [`dom:charts.DynamicDataRow.Expression`](DynamicDataRow-dom.md#group-charts.DynamicDataRow.Expression)
            - **Group** (0–1) · ref [`dom:charts.DynamicDataRow.Format`](DynamicDataRow-dom.md#group-charts.DynamicDataRow.Format)

## Catalog dependencies

[AbstractDataRow](AbstractDataRow.md) · [Script](../../Data/xsd/Script.md) · [DateValueFormat](../../Data/xsd/format/DateValueFormat.md) · [NumberValueFormat](../../Data/xsd/format/NumberValueFormat.md) · [TextValueFormat](../../Data/xsd/format/TextValueFormat.md) · [AlternateValueFormat](../../Data/xsd/format/AlternateValueFormat.md) · [BooleanValueFormat](../../Data/xsd/format/BooleanValueFormat.md) · [DynamicDataRow-dom](DynamicDataRow-dom.md)
