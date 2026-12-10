# DateDataRow

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-DateDataRowType"></a>

## DateDataRowType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStaticDataRowType`](AbstractStaticDataRow.md#complexType-AbstractStaticDataRowType)
        - **Ordered sequence** (1–1)
            - **Group** (0–1) · ref [`dom:charts.DateDataRow.Format`](DateDataRow-dom.md#group-charts.DateDataRow.Format)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Date` (1–1) · type `xs:dateTime`

## Catalog dependencies

[AbstractStaticDataRow](AbstractStaticDataRow.md) · [DateValueFormat](../../Data/xsd/format/DateValueFormat.md) · [DateDataRow-dom](DateDataRow-dom.md)
