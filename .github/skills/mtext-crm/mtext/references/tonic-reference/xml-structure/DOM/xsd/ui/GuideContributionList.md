# GuideContributionList

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-GuideContributionListType"></a>

## GuideContributionListType (complexType)

- **Ordered sequence** (0–many)
    - **Choose one alternative** (1–1)
        - **Element** `ActionLink` (0–many) · type [`ActionLinkType`](ActionLink.md#complexType-ActionLinkType) — A guide contribution representing an action. It can display input area group in modal dialog, then execute script with $context parameter - with methods to set data resp. metadata nodes and functions to close, save, print to destinations, export using destination
        - **Element** `ContentLink` (0–many) · type [`ContentLinkType`](ContentLink.md#complexType-ContentLinkType) — Guide contribution representing a link to a content element with a given ID and/or to a field in the input connected to a given data node.
        - **Element** `Folder` (0–many) · type [`FolderType`](Folder.md#complexType-FolderType) — A guide contribution representing a folder which just groups other contributions.

## Catalog dependencies

[ActionLink](ActionLink.md) · [ContentLink](ContentLink.md) · [Folder](Folder.md)
