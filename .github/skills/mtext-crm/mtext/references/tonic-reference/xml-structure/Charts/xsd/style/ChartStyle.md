# ChartStyle

targetNamespace `urn:kwsoft:mtext:tonic:charts`, elementFormDefault `qualified`

<a id="complexType-ChartStyleType"></a>

## ChartStyleType (complexType)

- **Complex content**
    - **Extends** · base [`dom:AbstractStyleType`](../../../DOM/xsd/style/AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `TitleVisible` (0–1) · type `xs:boolean`
            - **Element** `DefaultFontSize` (0–1) · type `xs:string` — FontSize carries font size value.
            - **Group** (0–1) · ref [`dom:charts.ChartStyle.DefaultFontFamily`](ChartStyle-dom.md#group-charts.ChartStyle.DefaultFontFamily)
            - **Element** `DefaultFontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
            - **Element** `DefaultTextColor` (0–1) · type `xs:string`
            - **Element** `BackgroundColor` (0–1) · type `xs:string`
            - **Element** `GridColor` (0–1) · type `xs:string`
            - **Element** `PlotBorderColor` (0–1) · type `xs:string`
            - **Element** `TitleFontSize` (0–1) · type `xs:string` — FontSize carries font size value.
            - **Group** (0–1) · ref [`dom:charts.ChartStyle.TitleFontFamily`](ChartStyle-dom.md#group-charts.ChartStyle.TitleFontFamily)
            - **Element** `TitleFontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
            - **Element** `TitleColor` (0–1) · type `xs:string`
            - **Element** `PlotColors` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `PlotColor` (0–many) · type `xs:string`
            - **Element** `PlotMarkerTypes` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `PlotMarkerType` (0–many) · type `xs:string`
            - **Element** `LegendPosition` (0–1) · type [`LegendPositionEnumType`](proptypes/LegendPositionEnum.md#simpleType-LegendPositionEnumType) — Position of the chart legend
            - **Element** `LegendFontSize` (0–1) · type `xs:string` — FontSize carries font size value.
            - **Group** (0–1) · ref [`dom:charts.ChartStyle.LegendFontFamily`](ChartStyle-dom.md#group-charts.ChartStyle.LegendFontFamily)
            - **Element** `LegendFontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
            - **Element** `LegendTextColor` (0–1) · type `xs:string`
            - **Element** `LegendBackgroundColor` (0–1) · type `xs:string`
            - **Element** `LegendBorderColor` (0–1) · type `xs:string`
            - **Element** `AxisLabelVisible` (0–1) · type `xs:boolean`
            - **Element** `AxisLabelFontSize` (0–1) · type `xs:string` — FontSize carries font size value.
            - **Group** (0–1) · ref [`dom:charts.ChartStyle.AxisLabelFontFamily`](ChartStyle-dom.md#group-charts.ChartStyle.AxisLabelFontFamily)
            - **Element** `AxisLabelFontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
            - **Element** `AxisLabelTextColor` (0–1) · type `xs:string`
            - **Element** `AxisTickMarksVisible` (0–1) · type `xs:boolean`
            - **Element** `AxisTicksFontSize` (0–1) · type `xs:string` — FontSize carries font size value.
            - **Group** (0–1) · ref [`dom:charts.ChartStyle.AxisTicksFontFamily`](ChartStyle-dom.md#group-charts.ChartStyle.AxisTicksFontFamily)
            - **Element** `AxisTicksFontStyle` (0–1) · type `xs:string` — FontStyleValue carries font style in integer representation.
            - **Element** `AxisTicksTextColor` (0–1) · type `xs:string`
            - **Element** `AxisXTicksRotation` (0–1) · type `xs:integer`
            - **Element** `AxisLineColor` (0–1) · type `xs:string`
            - **Element** `AxisShowAllValues` (0–1) · type [`AxisEnumType`](proptypes/AxisEnum.md#simpleType-AxisEnumType) — Enumeration of chart axis types
            - **Element** `DonutThickness` (0–1) · type `xs:integer`

## Catalog dependencies

[AbstractStyle](../../../DOM/xsd/style/AbstractStyle.md) · [FontFamily](../../../DOM/xsd/style/proptypes/FontFamily.md) · [FontFamily](../../../DOM/xsd/style/proptypes/FontFamily.md) · [LegendPositionEnum](proptypes/LegendPositionEnum.md) · [FontFamily](../../../DOM/xsd/style/proptypes/FontFamily.md) · [FontFamily](../../../DOM/xsd/style/proptypes/FontFamily.md) · [FontFamily](../../../DOM/xsd/style/proptypes/FontFamily.md) · [AxisEnum](proptypes/AxisEnum.md) · [ChartStyle-dom](ChartStyle-dom.md)
