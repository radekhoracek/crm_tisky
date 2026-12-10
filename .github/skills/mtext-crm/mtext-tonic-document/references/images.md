# Images And Barcodes

Use for placing `Image` / `InlineImage` in `.template` and `.model` content.

Chart XML assets themselves belong to `mtext-tonic-graphical` -> `references/charts.md`.

## LocalEngine Image Types

### Barcodes

LocalEngine special-cases barcode images:

- `Image/@type` = `de.kwsoft.mtext.tonic.barcode`
- `InlineImageData` CDATA holds a `<Barcode>...</Barcode>` payload
- Set `Width` / `Height` (and optional hyperlink / params) on the Image

Working QR pattern:

```xml
<Image type="de.kwsoft.mtext.tonic.barcode">
  <Alt>...</Alt>
  <InlineImageData><![CDATA[<Barcode>
<Input>$MAIN...</Input>
<TilesizeX>1</TilesizeX>
<TilesizeY>1</TilesizeY>
<Code>QR</Code>
</Barcode>]]></InlineImageData>
  <InlineImageParams>
    <InlineImageParam name="url"><![CDATA[$MAIN...]]></InlineImageParam>
  </InlineImageParams>
  <Hyperlink><![CDATA[$MAIN...]]></Hyperlink>
  <Style>
    <Width>1.55cm</Width>
    <Height>1.55cm</Height>
    <Stretch>keep_aspect_ratio</Stretch>
  </Style>
</Image>
```

Use `de.kwsoft.mtext.tonic.barcode` for barcodes; chart namespace / `application/x-kw-tonic-charts` are not barcode types.

### Charts

Charts are not barcodes. Chart XML cannot be embedded as an image type in LocalEngine (observed up to 1.0.1; re-verify on newer versions): typical result is `Unknown image type '...'` or no usable plot.

Unless the project already contains a working chart-embedding example exported from Workbench:

1. Keep Chart XML under project `Graphics/`
2. Render plots as **tables + legend text** from the same numbers

## Graphics URIs

Prefer Workbench/LocalEngine resource URIs:

```xml
<InlineImage uri="mtx://ProjectName/Graphics/logo.svg">
```

or `.png` under the same `Graphics/` tree. Match the form used by sibling Framework models in the workspace. Relative filesystem paths are not the Workbench/LocalEngine reference idiom for project graphics.
