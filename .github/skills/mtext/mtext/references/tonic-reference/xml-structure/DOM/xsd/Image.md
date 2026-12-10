# Image

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ImageType"></a>

## ImageType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractImageType`](AbstractImage.md#complexType-AbstractImageType)
        - **Ordered sequence** (1–1)
            - **Element** `BorderText` (0–1) · type [`BorderTextType`](BorderText.md#complexType-BorderTextType) — Text(s) to be printed into a border of an object (Container or Image) The values are scripts which should evaluate to a string.
            - **Element** `Hyperlink` (0–1) · type [`ScriptType`](../../Data/xsd/Script.md#complexType-ScriptType) — Represents a piece of script within the document.
            - **Element** `Annotations` (0–1) · type [`AnnotationsType`](annotations/Annotations.md#complexType-AnnotationsType) — Represents lits of AnnotatedElement annotations. Contains only AnnotationStart and AnnotationEnd annotations.
            - **Element** `Style` (0–1) · type [`ImageStyleType`](style/ImageStyle.md#complexType-ImageStyleType) — Style for Image

## Catalog dependencies

[AbstractImage](AbstractImage.md) · [BorderText](BorderText.md) · [Script](../../Data/xsd/Script.md) · [Annotations](annotations/Annotations.md) · [ImageStyle](style/ImageStyle.md)
