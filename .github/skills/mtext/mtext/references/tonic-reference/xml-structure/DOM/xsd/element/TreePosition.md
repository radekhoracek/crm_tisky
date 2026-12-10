# TreePosition

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-TreePositionType"></a>

## TreePositionType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `SpanItemId` (0–1) · type `xs:integer`
    - **Element** `Parent` (0–1) · type [`TreePositionType`](#complexType-TreePositionType) — Position in the DOM tree. Immutable to the outer world, can be changed only when crawling the tree in operations.
- **Attribute** `offset` · type `xs:int`, use `optional`
- **Attribute** `inclusive` · type `xs:boolean`, use `optional` — Get the flag that indicates which view to choose when text in span is broken to two views on current offset by the formatter.
- **Attribute** `behindSpanItem` · type `xs:boolean`, use `optional`
- **Attribute** `lastChildIndex` · type `xs:int`, use `optional`

## Catalog dependencies

[TreePosition]()
