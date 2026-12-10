# GuideContributionInstance

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-GuideContributionInstanceType"></a>

## GuideContributionInstanceType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `GuideContributionInstance` (1–1) · type [`GuideContributionInstanceType`](#complexType-GuideContributionInstanceType) — Instance of GuideContribution which holds information about current process state.
- **Attribute** `state` · type [`GuideContibutionStateEnumType`](GuideContibutionStateEnum.md#simpleType-GuideContibutionStateEnumType), use `optional` — Enumeration of GuideContribution process states.

## Catalog dependencies

[GuideContributionInstance]() · [GuideContibutionStateEnum](GuideContibutionStateEnum.md)
