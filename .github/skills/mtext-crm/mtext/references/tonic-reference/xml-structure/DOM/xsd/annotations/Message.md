# Message

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-MessageType"></a>

## MessageType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Text` (0–1) · type `xs:string` — Returns text of message.
    - **Element** `Replies` (0–1) · type [`RepliesType`](Replies.md#complexType-RepliesType) — Represents set of Messages, which are created as replies to parent Message
- **Attribute** `authorId` · type `xs:string`, use `optional` — Returns author ID.
- **Attribute** `authorName` · type `xs:string`, use `optional` — Returns author name.
- **Attribute** `date` · type `xs:dateTime`, use `optional` — Returns time and date of creation.
- **Attribute** `completionAuthorId` · type `xs:string`, use `optional` — Returns completion author ID.
- **Attribute** `completionAuthorName` · type `xs:string`, use `optional` — Returns completion author name.
- **Attribute** `completionDate` · type `xs:dateTime`, use `optional` — Returns time and date of completion.

## Catalog dependencies

[Replies](Replies.md)
