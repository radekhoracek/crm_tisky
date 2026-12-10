# AbstractElement

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractElementType"></a>

## AbstractElementType (complexType)

abstract `true`

- **Ordered sequence** (1–1)
    - **Element** `Comments` (0–1) · type [`CommentListType`](../CommentList.md#complexType-CommentListType) — Immutable list of generic items.
- **Attribute** `id` · type `xs:string`, use `optional` — An optional element ID, used in scripting and for defining child styles

## Catalog dependencies

[CommentList](../CommentList.md)
