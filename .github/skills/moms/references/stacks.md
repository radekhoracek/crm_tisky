# Stack Design

A stack selects and processes document collections. A stack usually defines:

- `name`: stable stack identifier.
- Selection criteria in `Select`.
- Optional `SortParameters`.
- Optional grouping.
- `StackExtensions`: ordered processing steps.
- Runtime and online processing settings.
- Optional `stackGroupID`.
- Optional persistence and cleanup behavior.

Online stacks reload relevant configuration after the configured timeout. Treat online stack changes as runtime-impacting.

Common stack flow:

1. Select documents by M/OMS parameters such as medium, status, action code, recipient, or channel.
2. Set runtime parameters with a parameter setter.
3. Render output via an M/TEXT destination.
4. Collect or group output documents.
5. Persist, send, print, archive, call a process, or update status.
6. Reset or mark processed documents.

Selection, sorting, and grouping are fragile. Parameters used here should be indexed unless they are standard system/runtime parameters. Group sort parameters should also appear in stack sort parameters when the configuration uses grouped processing.
