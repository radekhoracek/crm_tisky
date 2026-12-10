# Folder

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-FolderType"></a>

## FolderType (complexType)

- **Complex content**
    - **Extends** · base [`GuideContributionType`](GuideContribution.md#complexType-GuideContributionType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ActionLink` (1–1) · type [`ActionLinkType`](ActionLink.md#complexType-ActionLinkType) — A guide contribution representing an action. It can display input area group in modal dialog, then execute script with $context parameter - with methods to set data resp. metadata nodes and functions to close, save, print to destinations, export using destination
                    - **Element** `ContentLink` (1–1) · type [`ContentLinkType`](ContentLink.md#complexType-ContentLinkType) — Guide contribution representing a link to a content element with a given ID and/or to a field in the input connected to a given data node.
                    - **Element** `Folder` (1–1) · type [`FolderType`](#complexType-FolderType) — A guide contribution representing a folder which just groups other contributions.

## Catalog dependencies

[GuideContribution](GuideContribution.md) · [ActionLink](ActionLink.md) · [ContentLink](ContentLink.md) · [Folder]()
