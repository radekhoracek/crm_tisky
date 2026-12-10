# AbstractPartInstance

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractPartInstanceType"></a>

## AbstractPartInstanceType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`AbstractElementType`](../element/AbstractElement.md#complexType-AbstractElementType)
        - **Ordered sequence** (1–1)
            - **Element** `Data` (0–1) · type [`DataContainerType`](../../../Data/xsd/DataContainer.md#complexType-DataContainerType) — A container of data. Holds a list of data nodes, and knows about the parent data container.
            - **Element** `UIContribution` (0–1) · type [`UIContributionContainerType`](../ui/UIContributionContainer.md#complexType-UIContributionContainerType) — Container of UI contribution instances.
            - **Element** `SwitchResult` (0–1) · type `xs:string`
            - **Element** `CaseResult` (0–1) · type `xs:string`
            - **Element** `FrozenValues` (0–1) · type [`FrozenValuesType`](../../../Data/xsd/expression/frozen/FrozenValues.md#complexType-FrozenValuesType) — Values returned as results of script executions, stored by the FreezingExpressionExecutor. The values are stored in a hash map, key is the expression string hash.
        - **Attribute** `partIndex` · type `xs:integer`, use `optional`
        - **Attribute** `visible` · type `xs:boolean`, use `optional` — Indicates if this part instance is visible. Top level parts (directly under RootPart), that have Part#getVisibleIf() equals false, or no iteration of Part#getForEach(), will have one instance marked as invisible - this marks the parts as instantiated, but not relevant for the formatter.
        - **Attribute** `selectedInSelector` · type `xs:boolean`, use `optional`
        - **Attribute** `publishedDataAccessed` · type `xs:boolean`, use `optional`
        - **Attribute** `addedPublishedData` · type `xs:boolean`, use `optional`

## Catalog dependencies

[AbstractElement](../element/AbstractElement.md) · [DataContainer](../../../Data/xsd/DataContainer.md) · [UIContributionContainer](../ui/UIContributionContainer.md) · [FrozenValues](../../../Data/xsd/expression/frozen/FrozenValues.md)
