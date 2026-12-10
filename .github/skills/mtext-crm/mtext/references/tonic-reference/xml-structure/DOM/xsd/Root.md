# Root

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RootType"></a>

## RootType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractElementType`](element/AbstractElement.md#complexType-AbstractElementType)
        - **Ordered sequence** (1–1)
            - **Element** `DocumentDescription` (0–1) · type `xs:string`
            - **Element** `DocumentDescriptionChanged` (0–1) · type `xs:boolean`
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `RootPart` (1–1) · type [`RootPartType`](part/RootPart.md#complexType-RootPartType) — Template of the document content. Like all Parts, can contain data definition, input area and guide contribution.
                    - **Element** `RootPartInstance` (1–1) · type [`RootPartInstanceType`](part/RootPartInstance.md#complexType-RootPartInstanceType) — A root part instance holds the document data and child part instances. The instance tree is stored separately from the content directly under the root element.
        - **Attribute** `base` · type `xs:string`, use `optional`
        - **Attribute** `frozenResourceHash` · type `xs:string`, use `optional` — For a frozen document, returns the resource hash of the root .list resource, identifying the fixed version of resources referenced by this document.
        - **Attribute** `frozen` · type `xs:boolean`, use `optional` — Check if this document is frozen -- i.e. has fixed version of referenced resources and cached results of all scripts. Instantiating or formatting of frozen document never executes any scripts.

## Catalog dependencies

[AbstractElement](element/AbstractElement.md) · [RootPart](part/RootPart.md) · [RootPartInstance](part/RootPartInstance.md)
