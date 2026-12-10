# Chart

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-ChartType"></a>

## ChartType (complexType)

- **Complex content**
    - **Extends** · base [`dom:ContentElementType`](../../DOM/xsd/ContentElement.md#complexType-ContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Style` (0–1) · type [`ChartStyleType`](style/ChartStyle.md#complexType-ChartStyleType) — Style for Chart
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `DataSeries` (1–1) · type [`DataSeriesType`](DataSeries.md#complexType-DataSeriesType)
        - **Attribute** `width` · type `xs:string`, use `optional` — Stores a distance together with its unit.
        - **Attribute** `height` · type `xs:string`, use `optional` — Stores a distance together with its unit.
        - **Attribute** `chartType` · type [`ChartTypeEnumType`](ChartTypeEnum.md#simpleType-ChartTypeEnumType), use `optional`
        - **Attribute** `name` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Attribute** `language` · type `xs:string`, use `optional` — Replacement of java.lang.Locale which is not supported by GWT. This class uses the same language/country/variant structure as java.lang.Locale.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[ContentElement](../../DOM/xsd/ContentElement.md) · [ChartStyle](style/ChartStyle.md) · [DataSeries](DataSeries.md) · [ChartTypeEnum](ChartTypeEnum.md)
