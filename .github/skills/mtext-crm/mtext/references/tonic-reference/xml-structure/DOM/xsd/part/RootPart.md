# RootPart

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RootPartType"></a>

## RootPartType (complexType)

- **Complex content**
    - **Extends** · base [`PartType`](Part.md#complexType-PartType)
        - **Ordered sequence** (1–1)
            - **Element** `Fragments` (0–1)
                - **Complex type**
                    - **Ordered sequence** (1–1)
                        - **Element** `Fragment` (0–many) · type [`ScriptType`](../../../Data/xsd/Script.md#complexType-ScriptType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `Document` (1–1) · type [`DocumentType`](../Document.md#complexType-DocumentType) — One document in a document collection.
        - **Attribute** `iconUri` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Attribute** `previewImageUri` · type `xs:string`, use `optional` — A localizable string has a default value and can have translations of that default value to various languages. The object is used for UI contributions. When constructing the UI, the best match language variant is used. The default is used if there is no matching variant.
        - **Wildcard attribute** · namespace `##local`, processContents `skip`

## Catalog dependencies

[Part](Part.md) · [Document](../Document.md) · [Script](../../../Data/xsd/Script.md)
