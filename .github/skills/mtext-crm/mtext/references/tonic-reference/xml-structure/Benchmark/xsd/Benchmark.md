# Benchmark

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-BenchmarkType"></a>

## BenchmarkType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `AbstractOpenDocumentAction` (1–1) · type [`AbstractOpenDocumentActionType`](AbstractOpenDocumentAction.md#complexType-AbstractOpenDocumentActionType)
            - **Element** `OpenDocument` (1–1) · type [`OpenDocumentType`](OpenDocument.md#complexType-OpenDocumentType)
            - **Element** `OpenTemplate` (1–1) · type [`OpenTemplateType`](OpenTemplate.md#complexType-OpenTemplateType)
- **Attribute** `name` · type `xs:string`, use `optional`
- **Attribute** `logLevel` · type [`BenchmarkEventLevelEnumType`](event/BenchmarkEventLevelEnum.md#simpleType-BenchmarkEventLevelEnumType), use `optional`
- **Attribute** `keepLog` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractOpenDocumentAction](AbstractOpenDocumentAction.md) · [OpenDocument](OpenDocument.md) · [OpenTemplate](OpenTemplate.md) · [BenchmarkEventLevelEnum](event/BenchmarkEventLevelEnum.md)
