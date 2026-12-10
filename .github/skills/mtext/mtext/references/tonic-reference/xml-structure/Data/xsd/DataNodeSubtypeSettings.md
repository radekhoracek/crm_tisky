# DataNodeSubtypeSettings

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-DataNodeSubtypeSettingsType"></a>

## DataNodeSubtypeSettingsType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Validation` (0–1) · type [`DataNodeValidationType`](validation/DataNodeValidation.md#complexType-DataNodeValidationType) — Validation definition for one data node. Consists of validation type, validation values plus operator that defines how to compare them with the validated value, flag if the value is mandatory, and optional custom error message. In addition, input area label and and edit field type to use for input can be defined here.
    - **Element** `Format` (0–1) · type [`DataNodeSubtypeFormatsType`](DataNodeSubtypeFormats.md#complexType-DataNodeSubtypeFormatsType) — Formats of the DataNodeSubtype
    - **Element** `Description` (0–1) · type `xs:string`
    - **Element** `NamedFormats` (0–1) · type [`NamedFormatsType`](NamedFormats.md#complexType-NamedFormatsType)

## Catalog dependencies

[DataNodeValidation](validation/DataNodeValidation.md) · [DataNodeSubtypeFormats](DataNodeSubtypeFormats.md) · [NamedFormats](NamedFormats.md)
