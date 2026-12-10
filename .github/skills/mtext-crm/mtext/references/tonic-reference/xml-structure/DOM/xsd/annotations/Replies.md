# Replies

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RepliesType"></a>

## RepliesType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Message` (1–1) · type [`MessageType`](Message.md#complexType-MessageType) — Represents single message in Annotation or Replies. Message contains text, additional informations about origin and list of replies.

## Catalog dependencies

[Message](Message.md)
