# SpanWrapEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-SpanWrapEnumType"></a>

## SpanWrapEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `true` — Wrap lines, the default
    - **Allowed value** `false` — Do not produce automatic line breaks in current element.
    - **Allowed value** `continue` — Do not produce automatic line breaks in current element. If applied on a span, avoid also a line break immediately before the span.
