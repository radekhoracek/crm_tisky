# AbstractDocumentActionList

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-AbstractDocumentActionListType"></a>

## AbstractDocumentActionListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `FormatDocument` (0–many) · type [`FormatDocumentType`](FormatDocument.md#complexType-FormatDocumentType)
        - **Element** `InsertText` (0–many) · type [`InsertTextType`](InsertText.md#complexType-InsertTextType)
        - **Element** `InstantiateDocument` (0–many) · type [`InstantiateDocumentType`](InstantiateDocument.md#complexType-InstantiateDocumentType) — Re-instantiate document with the option to re-compute all data models.
        - **Element** `SaveDocument` (0–many) · type [`SaveDocumentType`](SaveDocument.md#complexType-SaveDocumentType) — Save a copy of the document to the server.

## Catalog dependencies

[FormatDocument](FormatDocument.md) · [InsertText](InsertText.md) · [InstantiateDocument](InstantiateDocument.md) · [SaveDocument](SaveDocument.md)
