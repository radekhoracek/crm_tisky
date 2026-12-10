# ModificationRights

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ModificationRightsType"></a>

## ModificationRightsType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Allowed` (0–1) · type [`ModificationRightListType`](ModificationRightList.md#complexType-ModificationRightListType) — Get the configuration of operations that are allowed. The method is mainly needed for serialization. Use #isAllowed(List, PartOperation) to resolve actual rights of a user.
    - **Element** `Denied` (0–1) · type [`ModificationRightListType`](ModificationRightList.md#complexType-ModificationRightListType) — Get the configuration of operations that are denied. The method is mainly needed for serialization. Use #isAllowed(List, PartOperation) to resolve actual rights of a user.

## Catalog dependencies

[ModificationRightList](ModificationRightList.md) · [ModificationRightList](ModificationRightList.md)
