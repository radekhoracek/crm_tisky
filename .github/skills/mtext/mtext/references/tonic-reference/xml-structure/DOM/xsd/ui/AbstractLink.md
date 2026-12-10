# AbstractLink

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-AbstractLinkType"></a>

## AbstractLinkType (complexType)

abstract `true`

- **Complex content**
    - **Extends** · base [`GuideContributionType`](GuideContribution.md#complexType-GuideContributionType)
        - **Attribute** `mandatory` · type `xs:boolean`, use `optional` — When true resulting Content Link or Action link will be highlighted in Guide Area.
        - **Attribute** `runOnOpen` · type [`ExecutionStrategyEnumType`](ExecutionStrategyEnum.md#simpleType-ExecutionStrategyEnumType), use `optional` — Execution strategy for action links - determines whether action link is executed automatically by editor opening/closing

## Catalog dependencies

[GuideContribution](GuideContribution.md) · [ExecutionStrategyEnum](ExecutionStrategyEnum.md)
