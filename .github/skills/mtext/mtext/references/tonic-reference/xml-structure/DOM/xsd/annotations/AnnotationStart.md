# AnnotationStart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AnnotationStartType"></a>

## AnnotationStartType (complexType)

- **Complex content**
    - **Extends** · base [`AnnotationType`](Annotation.md#complexType-AnnotationType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Message` (1–1) · type [`MessageType`](Message.md#complexType-MessageType) — Represents single message in Annotation or Replies. Message contains text, additional informations about origin and list of replies.
        - **Attribute** `type` · type [`AnnotationTypeEnumType`](AnnotationTypeEnum.md#simpleType-AnnotationTypeEnumType), use `optional` — Used to distinguish between annotations made to documents and annotations made to resources. Resource annotations are ignored in the editor.

## Catalog dependencies

[Annotation](Annotation.md) · [Message](Message.md) · [AnnotationTypeEnum](AnnotationTypeEnum.md)
