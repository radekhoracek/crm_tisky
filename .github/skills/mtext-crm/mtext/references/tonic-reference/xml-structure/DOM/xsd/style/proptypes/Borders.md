# Borders

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-BordersType"></a>

## BordersType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Left` (0–1) · type [`LineStyleType`](LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
    - **Element** `Top` (0–1) · type [`LineStyleType`](LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
    - **Element** `Right` (0–1) · type [`LineStyleType`](LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
    - **Element** `Bottom` (0–1) · type [`LineStyleType`](LineStyle.md#complexType-LineStyleType) — Style of a (border) line - its width, color and type
    - **Element** `TopLeftRadius` (0–1) · type [`RadiusType`](Radius.md#complexType-RadiusType) — Collection of the radius in the inline progression direction (horizontal) and the radius in the block progression direction (vertical).
    - **Element** `TopRightRadius` (0–1) · type [`RadiusType`](Radius.md#complexType-RadiusType) — Collection of the radius in the inline progression direction (horizontal) and the radius in the block progression direction (vertical).
    - **Element** `BottomLeftRadius` (0–1) · type [`RadiusType`](Radius.md#complexType-RadiusType) — Collection of the radius in the inline progression direction (horizontal) and the radius in the block progression direction (vertical).
    - **Element** `BottomRightRadius` (0–1) · type [`RadiusType`](Radius.md#complexType-RadiusType) — Collection of the radius in the inline progression direction (horizontal) and the radius in the block progression direction (vertical).

## Catalog dependencies

[LineStyle](LineStyle.md) · [LineStyle](LineStyle.md) · [LineStyle](LineStyle.md) · [LineStyle](LineStyle.md) · [Radius](Radius.md) · [Radius](Radius.md) · [Radius](Radius.md) · [Radius](Radius.md)
