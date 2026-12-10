# Chart Resources

Use for authoring Tonic Chart XML assets under project `Graphics/` (or equivalent).

Namespace: `urn:kwsoft:mtext:tonic:charts`.
Registered ImageLoader MIME (when present): `application/x-kw-tonic-charts`.

## Shape

Root:

```xml
<Chart xmlns="urn:kwsoft:mtext:tonic:charts"
       chartType="bar|pie|donut|xy|area"
       width="10.5cm"
       height="6cm"
       name="SampleChart">
```

Children:

- `<Style>` - plot presentation (`PlotColors`, `LegendPosition`, fonts, `TitleVisible`, axis labels, ...)
- One or more `<DataSeries name="...">` - categories and/or numeric values

Series payload:

- Categories: `<StringDataRow>` with `<String>` cells
- Values: `<NumberDataRow>` with `<Double>` cells
- Keep series lengths aligned

Minimal bar chart:

```xml
<Chart xmlns="urn:kwsoft:mtext:tonic:charts" chartType="bar" width="10.5cm" height="6cm" name="SampleChart">
  <Style>
    <TitleVisible>false</TitleVisible>
    <LegendPosition>bottom</LegendPosition>
    <PlotColors>
      <PlotColor>rgb(30,102,168)</PlotColor>
    </PlotColors>
  </Style>
  <DataSeries name="labels">
    <StringDataRow name="cat">
      <String>Prior</String>
      <String>Current</String>
    </StringDataRow>
  </DataSeries>
  <DataSeries name="Series A">
    <NumberDataRow name="a">
      <Double>1738</Double>
      <Double>450</Double>
    </NumberDataRow>
  </DataSeries>
</Chart>
```

## Placement

This skill owns the Chart XML asset. Document placement and LocalEngine embedding limits: `mtext-tonic-document` -> `references/images.md`.
