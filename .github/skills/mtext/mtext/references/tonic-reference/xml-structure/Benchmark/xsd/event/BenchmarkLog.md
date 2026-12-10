# BenchmarkLog

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-BenchmarkLogType"></a>

## BenchmarkLogType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `BenchmarkEvent` (1–1) · type [`BenchmarkEventType`](BenchmarkEvent.md#complexType-BenchmarkEventType) — An event happening while a benchmark is running. The class is serializable to be prepared for sending the event log from browser to the server, but currently we do not do it.
- **Attribute** `resourceName` · type `xs:string`, use `optional`

## Catalog dependencies

[BenchmarkEvent](BenchmarkEvent.md)
