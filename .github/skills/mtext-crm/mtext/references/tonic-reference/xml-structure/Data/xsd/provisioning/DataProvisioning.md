# DataProvisioning

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataProvisioningType"></a>

## DataProvisioningType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Parameter` (1–1) · type [`DataProvisioningParamType`](DataProvisioningParam.md#complexType-DataProvisioningParamType) — A parameter (name - value pair) passed to a data provisioning execution.

## Catalog dependencies

[DataProvisioningParam](DataProvisioningParam.md)
