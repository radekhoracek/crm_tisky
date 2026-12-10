# DataProvisioningDef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataProvisioningDefType"></a>

## DataProvisioningDefType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Parameters` (0–1) · type [`DataProvisioningParamDefListType`](DataProvisioningParamDefList.md#complexType-DataProvisioningParamDefListType)
    - **Element** `DataMappingParameters` (0–1) · type [`DataProvisioningParamDefListType`](DataProvisioningParamDefList.md#complexType-DataProvisioningParamDefListType) — Get definition of parameters to be passed over to the data mapping when executing it.
- **Attribute** `name` · type `xs:string`, use `optional`
- **Attribute** `dataMapping` · type `xs:string`, use `optional` — Get name of the data mapping resource to be executed on the result of data provisioning before returning the data back.

## Catalog dependencies

[DataProvisioningParamDefList](DataProvisioningParamDefList.md) · [DataProvisioningParamDefList](DataProvisioningParamDefList.md)
