# BenchmarkEvent

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-BenchmarkEventType"></a>

## BenchmarkEventType (complexType)

- **Attribute** `level` · type [`BenchmarkEventLevelEnumType`](BenchmarkEventLevelEnum.md#simpleType-BenchmarkEventLevelEnumType), use `optional`
- **Attribute** `timestamp` · type `xs:long`, use `optional`
- **Attribute** `duration` · type `xs:long`, use `optional`
- **Attribute** `multiplier` · type `xs:int`, use `optional` — Multiplier can be specified on duration events which report an overall duration of multiple repeated steps. An average duration can be computed as duration divided by multiplier.
- **Attribute** `operation` · type `xs:string`, use `optional`
- **Attribute** `message` · type `xs:string`, use `optional`

## Catalog dependencies

[BenchmarkEventLevelEnum](BenchmarkEventLevelEnum.md)
