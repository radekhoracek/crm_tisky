# PageLayouts

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PageLayoutsType"></a>

## PageLayoutsType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `First` (0–1) · type [`PageLayoutType`](PageLayout.md#complexType-PageLayoutType) — Page layout definition. It can be referenced from a section style for each page type. Can have a parent page layout, in this case properties from the child override the values from the parent, regions are combined together, and regions with the same name in parent and child layout take their definition from the child layout.
    - **Element** `Front` (0–1) · type [`PageLayoutType`](PageLayout.md#complexType-PageLayoutType) — Page layout definition. It can be referenced from a section style for each page type. Can have a parent page layout, in this case properties from the child override the values from the parent, regions are combined together, and regions with the same name in parent and child layout take their definition from the child layout.
    - **Element** `Back` (0–1) · type [`PageLayoutType`](PageLayout.md#complexType-PageLayoutType) — Page layout definition. It can be referenced from a section style for each page type. Can have a parent page layout, in this case properties from the child override the values from the parent, regions are combined together, and regions with the same name in parent and child layout take their definition from the child layout.
    - **Element** `DefaultPageLayout` (0–1) · type [`PageLayoutType`](PageLayout.md#complexType-PageLayoutType) — Page layout definition. It can be referenced from a section style for each page type. Can have a parent page layout, in this case properties from the child override the values from the parent, regions are combined together, and regions with the same name in parent and child layout take their definition from the child layout.
- **Attribute** `parentRef` · type `xs:string`, use `optional` — Get the reference to the external layout collection resource to use a parent for this page layouts collection.

## Catalog dependencies

[PageLayout](PageLayout.md) · [PageLayout](PageLayout.md) · [PageLayout](PageLayout.md) · [PageLayout](PageLayout.md)
