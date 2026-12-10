# Annotations

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AnnotationsType"></a>

## AnnotationsType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `AnnotationEnd` (1–1) · type [`AnnotationEndType`](AnnotationEnd.md#complexType-AnnotationEndType) — Represents end of annotation for given ID.
            - **Element** `AnnotationStart` (1–1) · type [`AnnotationStartType`](AnnotationStart.md#complexType-AnnotationStartType) — Represents begin of annotation for given ID. Stores Messages and AnnotationType

## Catalog dependencies

[AnnotationEnd](AnnotationEnd.md) · [AnnotationStart](AnnotationStart.md)
