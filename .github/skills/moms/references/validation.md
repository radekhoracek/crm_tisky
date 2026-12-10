# Validation Checklist

Use `scripts/validate_moms_conf.py` for automated checks, then apply human review.

Automated checks include:

- `moms.conf.xml` is well-formed XML.
- Root element is `Configuration` in the M/OMS namespace.
- Stack, parameter, stack group, printer queue, print type, mail server, and mail user names are unique where applicable.
- Stack `stackGroupID` references are declared.
- Printer queues reference declared print types.
- Renderer and preview destinations exist in `mtext.conf.xml` when available.
- Renderer `KeyConfiguration` entries are summarized, M/OMS parameter sources are checked against declared parameters, and AFP key names are compared with visible M/TEXT AFP destination variables/keys where possible.
- M/TEXT AFP destinations are summarized with metadata types, `<key>` counts, and key-handler presence.
- M/TEXT output settings files are well-formed, use the `OutputSettings` root, and can be linked to the `OMS` destination/postprocessor.
- `OutputSettingsRef` references from templates/models can be resolved through project inheritance where possible.
- `Target medium` and output setting parameter names are compared with visible stack selections and declared M/OMS parameters.
- `config-param:*` keys are present in environment property files.
- `mtx://Configuration/...` resources exist.
- Form.io resources referenced from templates or models can be resolved through project inheritance where possible.
- `config-param:*` coverage distinguishes keys missing from all environment properties from keys missing only in selected environments.

Manual checks that still matter:

- Stack order and extension order match the intended business process.
- `InstantStacks` and referenced `ExtensionPacks` are included when judging whether a stack is complete or empty.
- Selection criteria do not accidentally overlap or leave gaps.
- Indexed parameter changes are planned with database/schema implications.
- AFP key semantics are agreed with the receiving print/archive system; the validator can see names and wiring, not whether a TLE/NOP record has the contractually correct field order or encoding.
- AFP key visibility warnings may be false positives when a destination uses external key handlers, renderer metadata conventions, or downstream processing that the validator cannot inspect. Treat them as review prompts unless the target destination contract says the key must be locally visible.
- Missing `config-param:*` keys in every `*-moms.conf.properties` file are blockers. Keys missing only in some files indicate environment drift and should be fixed or explicitly documented before activation in those environments.
- Secrets remain in protected environment stores, not in chat output or skill files.
- Activation and synchronization are handled by the correct operational process.

## Local Validation Is Not Server Validation

A configuration that passes local checks can still fail when the server loads it. Common causes:

- Extension or marking command classes named in manuals or schemas are not present in the deployed M/OMS version.
- JavaScript extension resource declarations (for example `ResourcesToWrite` for `STACK_MCJ`) do not match the runtime's scope schema.
- The effective `config-param:*` values come from a different property file than expected (see `environment-config.md`).

After activation, force configuration loading with `selection-info-2` (see `operations.md`) before processing business data. On failure, read the first error under the `kwsoft.MOMS.SERVER.CONFIGURATION` or `kwsoft.MOMS.SERVER.STACK` log categories.
