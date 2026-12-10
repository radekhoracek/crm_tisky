# ContainerPartInstance

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ContainerPartInstanceType"></a>

## ContainerPartInstanceType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractPartInstanceType`](AbstractPartInstance.md#complexType-AbstractPartInstanceType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `ContainerPartInstance` (1–1) · type [`ContainerPartInstanceType`](#complexType-ContainerPartInstanceType) — A Container part instance.
                    - **Element** `DocumentPartInstance` (1–1) · type [`DocumentPartInstanceType`](DocumentPartInstance.md#complexType-DocumentPartInstanceType) — A Document part instance.
                    - **Element** `ParPartInstance` (1–1) · type [`ParPartInstanceType`](ParPartInstance.md#complexType-ParPartInstanceType) — An instance of a Par (paragraph) part.
                    - **Element** `RootPartInstance` (1–1) · type [`RootPartInstanceType`](RootPartInstance.md#complexType-RootPartInstanceType) — A root part instance holds the document data and child part instances. The instance tree is stored separately from the content directly under the root element.
                    - **Element** `RowPartInstance` (1–1) · type [`RowPartInstanceType`](RowPartInstance.md#complexType-RowPartInstanceType) — An instance of a Row part.
                    - **Element** `SectionPartInstance` (1–1) · type [`SectionPartInstanceType`](SectionPartInstance.md#complexType-SectionPartInstanceType) — An instance of a Section part.
                    - **Element** `TablePartInstance` (1–1) · type [`TablePartInstanceType`](TablePartInstance.md#complexType-TablePartInstanceType) — An instance of a Table part.

## Catalog dependencies

[AbstractPartInstance](AbstractPartInstance.md) · [ContainerPartInstance]() · [DocumentPartInstance](DocumentPartInstance.md) · [ParPartInstance](ParPartInstance.md) · [RootPartInstance](RootPartInstance.md) · [RowPartInstance](RowPartInstance.md) · [SectionPartInstance](SectionPartInstance.md) · [TablePartInstance](TablePartInstance.md)
