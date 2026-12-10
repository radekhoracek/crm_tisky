# NumberingStyle

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-NumberingStyleType"></a>

## NumberingStyleType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractStyleType`](AbstractStyle.md#complexType-AbstractStyleType)
        - **Ordered sequence** (1–1)
            - **Element** `Variants` (0–1) · type [`NumberingStyleVariantListType`](NumberingStyleVariantList.md#complexType-NumberingStyleVariantListType)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ParStyle` (1–1) · type [`ParStyleType`](ParStyle.md#complexType-ParStyleType) — Style for Par
            - **Element** `AdditionalCssClasses` (0–1) · type `xs:string`
            - **Element** `Levels` (0–1) · type [`LevelsType`](proptypes/numbering/Levels.md#complexType-LevelsType) — Container for Levels - defines numbering style properties for one or more numbering levels.
        - **Attribute** `rowindex` · type `xs:string`, use `optional`
        - **Attribute** `rowtype` · type `xs:string`, use `optional`

## Catalog dependencies

[AbstractStyle](AbstractStyle.md) · [NumberingStyleVariantList](NumberingStyleVariantList.md) · [Levels](proptypes/numbering/Levels.md) · [ParStyle](ParStyle.md)
