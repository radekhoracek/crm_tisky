# SaveDocument

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-SaveDocumentType"></a>

## SaveDocumentType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractDocumentActionType`](AbstractDocumentAction.md#complexType-AbstractDocumentActionType)
        - **Attribute** `documentName` · type `xs:string`, use `optional` — Document name, follows the standard M/TEXT document name rules. The value can be an absolute path or just a document name to save into the home folder.

## Catalog dependencies

[AbstractDocumentAction](AbstractDocumentAction.md)
