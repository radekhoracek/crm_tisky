# PartRef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PartRefType"></a>

## PartRefType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`PartSelectorChildType`](../selector/PartSelectorChild.md#complexType-PartSelectorChildType)
        - **Ordered sequence** (1–1)
            - **Element** `DataUri` (0–1) · type [`DataUriType`](DataUri.md#complexType-DataUriType) — Container class for DataUri property
            - **Element** `FallbackContent` (0–1) · type [`FallbackContentType`](FallbackContent.md#complexType-FallbackContentType)
            - **Element** `Extensions` (0–1) · type [`ExtensionListType`](../../extensions/ExtensionList.md#complexType-ExtensionListType) — Immutable list of generic items.
            - **Element** `Annotations` (0–1) · type [`AnnotationsType`](../../annotations/Annotations.md#complexType-AnnotationsType) — Represents lits of AnnotatedElement annotations. Contains only AnnotationStart and AnnotationEnd annotations.
        - **Attribute** `uri` · type `xs:string`, use `optional` — The URI of the referenced part resource.
        - **Attribute** `modelEditingTarget` · type `xs:string`, use `optional` — The modelEditingTarget parameter contains a regular expression filtering the models being insertable to test template.

## Catalog dependencies

[PartSelectorChild](../selector/PartSelectorChild.md) · [DataUri](DataUri.md) · [FallbackContent](FallbackContent.md) · [ExtensionList](../../extensions/ExtensionList.md) · [Annotations](../../annotations/Annotations.md)
