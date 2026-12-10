# Grid

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-GridType"></a>

## GridType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Columns` (0–1) · type [`GridColumnListType`](GridColumnList.md#complexType-GridColumnListType)
    - **Element** `Rows` (0–1) · type [`GridRowListType`](GridRowList.md#complexType-GridRowListType)
    - **Element** `ColumnGap` (0–1) · type `xs:string`
    - **Element** `RowGap` (0–1) · type `xs:string`
    - **Element** `Regions` (0–1) · type [`RegionRowListType`](RegionRowList.md#complexType-RegionRowListType)

## Catalog dependencies

[GridColumnList](GridColumnList.md) · [GridRowList](GridRowList.md) · [RegionRowList](RegionRowList.md)
