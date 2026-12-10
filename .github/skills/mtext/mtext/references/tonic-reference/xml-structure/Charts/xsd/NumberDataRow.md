# NumberDataRow

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-NumberDataRowType"></a>

## NumberDataRowType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStaticDataRowType`](AbstractStaticDataRow.md#complexType-AbstractStaticDataRowType)
        - **Ordered sequence** (1–1)
            - **Group** (0–1) · ref [`dom:charts.NumberDataRow.Format`](NumberDataRow-dom.md#group-charts.NumberDataRow.Format)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Double` (1–1) · type `xs:double`
                    - **Element** `Float` (1–1) · type `xs:float`
                    - **Element** `Integer` (1–1)
                    - **Element** `Long` (1–1)

## Catalog dependencies

[AbstractStaticDataRow](AbstractStaticDataRow.md) · [NumberValueFormat](../../Data/xsd/format/NumberValueFormat.md) · [NumberDataRow-dom](NumberDataRow-dom.md)
