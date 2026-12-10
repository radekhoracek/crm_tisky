# Parameters

M/OMS parameters are declared under `Parameters`. Common attributes include:

- `name`
- `type`
- `length`
- `nullable`
- `editable`
- `indexed`
- `description`

Indexed parameters are used for database-backed selection, sorting, grouping, Cockpit filtering, API access, and visibility. Adding, removing, or changing indexed parameters can require schema updates at activation time.

Common categories:

- Channel routing: medium, status, print/email/archive/fax flags.
- Recipient and address data.
- Template/model/document identifiers.
- Mail sender, recipient, subject, and attachments.
- Printer and queue names.
- Archive path and metadata.
- Runtime-only values generated during stack execution.

Validation rules:

- Parameter names should be unique.
- Parameters referenced in `Select`, `SortParameters`, groups, or extension configuration should either be declared or be a known system/runtime parameter.
- Parameters used for sorting or grouping should be indexed when they are persistent M/OMS parameters.
- Prefer runtime parameters for values derived during processing and persistent M/OMS parameters for values that need selection, filtering, or API visibility.
