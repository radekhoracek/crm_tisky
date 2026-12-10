# Region

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-RegionType"></a>

## RegionType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Left` (0–1) · type [`RegionAnchorType`](RegionAnchor.md#complexType-RegionAnchorType) — Anchor adjusting position of one of the four sides of a region. The anchor is an absolute value - position on paper, together with a side - the side defines to which paper side the distance applies. For example, when a Region has a property left = region anchor (5cm OPPOSITE), it means that the regions left side should be 5cm from the right edge of the paper.
    - **Element** `Top` (0–1) · type [`RegionAnchorType`](RegionAnchor.md#complexType-RegionAnchorType) — Anchor adjusting position of one of the four sides of a region. The anchor is an absolute value - position on paper, together with a side - the side defines to which paper side the distance applies. For example, when a Region has a property left = region anchor (5cm OPPOSITE), it means that the regions left side should be 5cm from the right edge of the paper.
    - **Element** `Right` (0–1) · type [`RegionAnchorType`](RegionAnchor.md#complexType-RegionAnchorType) — Anchor adjusting position of one of the four sides of a region. The anchor is an absolute value - position on paper, together with a side - the side defines to which paper side the distance applies. For example, when a Region has a property left = region anchor (5cm OPPOSITE), it means that the regions left side should be 5cm from the right edge of the paper.
    - **Element** `Bottom` (0–1) · type [`RegionAnchorType`](RegionAnchor.md#complexType-RegionAnchorType) — Anchor adjusting position of one of the four sides of a region. The anchor is an absolute value - position on paper, together with a side - the side defines to which paper side the distance applies. For example, when a Region has a property left = region anchor (5cm OPPOSITE), it means that the regions left side should be 5cm from the right edge of the paper.
- **Attribute** `name` · type `xs:string`, use `optional`
- **Attribute** `role` · type [`RoleTypeEnumType`](RoleTypeEnum.md#simpleType-RoleTypeEnumType), use `optional`
- **Attribute** `contentRotation` · type [`RotationEnumType`](RotationEnum.md#simpleType-RotationEnumType), use `optional` — Enumeration of the possible rotation of the region content.
- **Attribute** `produceOnLastPage` · type [`RegionProduceOnLastPageEnumType`](RegionProduceOnLastPageEnum.md#simpleType-RegionProduceOnLastPageEnumType), use `optional`
- **Attribute** `lastPageScope` · type [`PageNumberScopeEnumType`](../../marker/PageNumberScopeEnum.md#simpleType-PageNumberScopeEnumType), use `optional`

## Catalog dependencies

[RegionAnchor](RegionAnchor.md) · [RegionAnchor](RegionAnchor.md) · [RegionAnchor](RegionAnchor.md) · [RegionAnchor](RegionAnchor.md) · [RoleTypeEnum](RoleTypeEnum.md) · [RotationEnum](RotationEnum.md) · [RegionProduceOnLastPageEnum](RegionProduceOnLastPageEnum.md) · [PageNumberScopeEnum](../../marker/PageNumberScopeEnum.md)
