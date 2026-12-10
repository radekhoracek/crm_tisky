# AbstractImage

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractImageType"></a>

## AbstractImageType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`ContentElementType`](ContentElement.md#complexType-ContentElementType)
        - **Ordered sequence** (1–1)
            - **Element** `DataUri` (0–1) · type [`DataUriType`](part/ref/DataUri.md#complexType-DataUriType) — Container class for DataUri property
            - **Element** `Alt` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `InlineImageData` (0–1) · type [`ForeignNamespaceObjectType`](ForeignNamespaceObject.md#complexType-ForeignNamespaceObjectType) — The inline image data. The content of this element is defined by the image type, it may be a base64 encoded binary, or an XML in any namespace. TONIC defines two such image types and corresponding namespaces - de.kwsoft.mtext.tonic.barcode is used for barcodes and urn:kwsoft:mtext:tonic:charts is used for charts.
            - **Element** `InlineImageParams` (0–1) · type [`InlineImageParamsType`](style/proptypes/InlineImageParams.md#complexType-InlineImageParamsType) — Container for individual image parameters. Parameters can be used to e.g. pass a value to be printed to a barcode definition.
        - **Attribute** `uri` · type `xs:string`, use `optional` — The URI of the image data.
        - **Attribute** `type` · type `xs:string`, use `optional` — Optional type of the image, defining what handler classes should be used for editing and rendering the image content (for example, type="de.kwsoft.mtext.dom.Barcode").

## Catalog dependencies

[ContentElement](ContentElement.md) · [DataUri](part/ref/DataUri.md) · [Script](../../Data/xsd/Script.md) · [ForeignNamespaceObject](ForeignNamespaceObject.md) · [InlineImageParams](style/proptypes/InlineImageParams.md)
