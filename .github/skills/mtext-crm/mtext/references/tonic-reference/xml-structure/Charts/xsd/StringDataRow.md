# StringDataRow

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-StringDataRowType"></a>

## StringDataRowType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStaticDataRowType`](AbstractStaticDataRow.md#complexType-AbstractStaticDataRowType)
        - **Ordered sequence** (1–1)
            - **Group** (0–1) · ref [`dom:charts.StringDataRow.Format`](StringDataRow-dom.md#group-charts.StringDataRow.Format)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `String` (1–1) · type `xs:string`

## Catalog dependencies

[AbstractStaticDataRow](AbstractStaticDataRow.md) · [TextValueFormat](../../Data/xsd/format/TextValueFormat.md) · [StringDataRow-dom](StringDataRow-dom.md)
