# InstantiateDocument

targetNamespace `urn:kwsoft:mtext:tonic:benchmark`, elementFormDefault `qualified`

<a id="complexType-InstantiateDocumentType"></a>

## InstantiateDocumentType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractDocumentActionType`](AbstractDocumentAction.md#complexType-AbstractDocumentActionType)
        - **Attribute** `recompute` · type `xs:boolean`, use `optional` — Option to re-compute all computed data models, the default is true
        - **Attribute** `changedDataNode` · type `xs:string`, use `optional` — Option to simulate a change of the data node with the given qualified name (path with '.' as separator). The data node must be accessible from root part instance. The default is null, which means recompute either all or no data, depending on the recompute flag.

## Catalog dependencies

[AbstractDocumentAction](AbstractDocumentAction.md)
