# DataSeries

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-DataSeriesType"></a>

## DataSeriesType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `DateDataRow` (1–1) · type [`DateDataRowType`](DateDataRow.md#complexType-DateDataRowType) — A date/time data row
            - **Element** `DynamicDataRow` (1–1) · type [`DynamicDataRowType`](DynamicDataRow.md#complexType-DynamicDataRowType)
            - **Element** `NumberDataRow` (1–1) · type [`NumberDataRowType`](NumberDataRow.md#complexType-NumberDataRowType) — A data row consisting of numbers (Double or Long values)
            - **Element** `StringDataRow` (1–1) · type [`StringDataRowType`](StringDataRow.md#complexType-StringDataRowType)
- **Attribute** `name` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
- **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[DateDataRow](DateDataRow.md) · [DynamicDataRow](DynamicDataRow.md) · [NumberDataRow](NumberDataRow.md) · [StringDataRow](StringDataRow.md)
