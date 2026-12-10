# PageLayout

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-PageLayoutType"></a>

## PageLayoutType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `PageSize` (0–1) · type [`PageSizeType`](PageSize.md#complexType-PageSizeType) — Named page size definition. Includes constants for commonly used paper sizes.
    - **Element** `Landscape` (0–1) · type `xs:boolean` — Page orientation, true for landscape, false for portrait (the default), defined in this layout (not considering parent layouts).
    - **Element** `PaperSource` (0–1) · type `xs:string` — Paper source (feeder) to be used for pages having this layout, defined in this layout (not considering parent layouts). In duplex mode, only front page paper source will be used
    - **Element** `OutputTray` (0–1) · type `xs:string` — Output tray to be used for pages having this layout, defined in this layout (not considering parent layouts). In duplex mode, only front page output tray will be used
    - **Element** `RendererMetadata` (0–1) · type [`KeyListType`](../../oms/KeyList.md#complexType-KeyListType) — Renderer metadata keys to be used for pages having this layout, defined in this layout (not considering parent layouts).
    - **Element** `RegionOrder` (0–1)
        - **Complex type**
            - **Ordered sequence** (1–1)
                - **Element** `RegionRef` (0–many) · type `xs:string`
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Region` (1–1) · type [`RegionType`](Region.md#complexType-RegionType) — A page region definition
- **Attribute** `parentRef` · type `xs:string`, use `optional` — Reference to the parent layout resource.

## Catalog dependencies

[PageSize](PageSize.md) · [KeyList](../../oms/KeyList.md) · [Region](Region.md)
