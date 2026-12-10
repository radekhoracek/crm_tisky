# ImageDetails

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ImageDetailsType"></a>

## ImageDetailsType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Dimensions` (0–1) · type [`ImageMetadataType`](ImageMetadata.md#complexType-ImageMetadataType) — Metadata contains information necessary for the formatter to actually format the image without having to download its content. Formatter has to get it by looking at the image source. In the Web Client scenario, this means an asynchronous roundtrip to the server.
    - **Element** `PageNumber` (0–1) · type `xs:integer`

## Catalog dependencies

[ImageMetadata](ImageMetadata.md)
