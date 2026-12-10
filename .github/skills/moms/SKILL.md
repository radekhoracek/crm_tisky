---
name: moms
description: Author, review, explain, and debug M/OMS configuration resources for Serie M workspaces. Use when Codex works with Configuration/moms.conf.xml, *.moms.conf.properties, M/OMS stacks, instant stacks, extension packs, stack extensions, parameters, runtime parameters, print/archive/email/fax/PDFVT channels, M/TEXT OMS output settings (*.outputSettings/*.outputsettings), AFP/PCL/PDF renderer keys, control jobs/resources, Java APIs, online erasers, momscmd operations, or Form.io dialogs wired into M/TEXT/Tonic templates and models.
---

# M/OMS Configuration

Use this skill to work safely with M/OMS configuration in Serie M workspaces. Prefer reading the real workspace files before proposing changes.

## Start Workflow

1. Locate the Serie M workspace root and the `Configuration` project.
2. Read `Configuration/moms.conf.xml` first. If the task mentions rendering or previews, also read `Configuration/mtext.conf.xml`.
3. If `moms.conf.xml` contains `config-param:*`, read all matching `*-moms.conf.properties` files before changing values or judging completeness.
4. If the task mentions M/TEXT to OMS delivery, output settings, or target media, read `references/outputsettings.md` and all relevant `*.outputSettings` / `*.outputsettings` files.
5. If the task mentions AFP, renderer keys, `.KEY`, TLE/NOP metadata, or print-file routing, read `references/afp-keys.md`, `Configuration/mtext.conf.xml`, and the renderer stacks.
6. If the task mentions MarkingExtension, OMR, QR/barcodes, output markings, page/sheet counters, or document-group markings, read `references/marking-extension.md`.
7. If the task mentions Java APIs, `JavaScriptStackExtension` scripts, stack/splitter extensions, control jobs, or resources such as `STACK_MCJ` and `STACK_PRN`, read `references/java-api.md`.
8. If the task asks which stack runs first/last, how stacks depend on each other, or how a new file moves through M/OMS, read `references/stack-dependency-analysis.md`. Include `InstantStacks` and `ExtensionPacks`, not only top-level `Stacks`.
9. If the task mentions Form.io, dialogs, templates, models, or `$mtext`, read `references/formio-mtext-integration.md` and the involved `.template`, `.model`, `.formio`, and `.datamodel` files.
10. Run `scripts/validate_moms_conf.py <workspace-or-moms-conf>` after edits or when reviewing a full workspace.

## Reference Router

- Workspace/project structure: `references/workspace.md`
- `moms.conf.xml` structure and activation risks: `references/moms-conf.md`
- Stack design and online processing: `references/stacks.md`
- Stack dependency/state-machine analysis, including `InstantStacks` and `ExtensionPacks`: `references/stack-dependency-analysis.md`
- M/OMS, runtime, indexed, select, sort, and group parameters: `references/parameters.md`
- Common stack extensions: `references/stack-extensions.md`
- MarkingExtension, QR/barcode/text markings, page/sheet commands, and marking inheritance: `references/marking-extension.md`
- Output channel patterns for archive, print, email, fax, PDF, and PDF/VT: `references/channels.md`
- M/TEXT OMS postprocessor and `*.outputSettings` target mapping: `references/outputsettings.md`
- AFP/PCL/PDF renderer keys and M/TEXT AFP metadata (`tle`, `nop`, key handlers): `references/afp-keys.md`
- M/OMS Java API, control job model and page traversal, extension resources, Rhino JavaScript pitfalls: `references/java-api.md`
- Environment-specific `*.moms.conf.properties`: `references/environment-config.md`
- Production-style stack compositions seen in customer workspaces: `references/production-stack-patterns.md`
- Runtime parameter names and safe usage: `references/runtime-parameters.md`
- Validation checklist and script behavior: `references/validation.md`
- `momscmd`, integration adapter REST endpoints (`selection-info-2`, `stack/start`, `split-doc/update3`), and reprocessing documents: `references/operations.md`

## Editing Rules

- Preserve the default M/OMS namespace `http://www.kwsoft.de/moms/conf` and existing extension namespaces.
- Treat repository synchronization and configuration activation as operational actions. Do not run them unless the user explicitly asks.
- Never print secret property values. Report only keys, presence, and missing/extra status.
- Keep customer-specific examples out of reusable skill updates. Generalize patterns into references.
- Prefer small, reviewable XML changes that match the existing ordering and formatting.
- When a stack uses a renderer destination, verify that destination exists in `mtext.conf.xml`.
- When a renderer uses `KeyConfiguration`, verify the `parameter-name`, `parameter-type`, and `key-name` mapping against declared M/OMS parameters and the M/TEXT renderer destination.
- For AFP renderer destinations, verify that keys used by M/OMS are visible in M/TEXT as `<key name="...">`, `${...}` substitutions in `renderer:metadata`, or a documented key handler.
- When M/TEXT sends documents to M/OMS, verify the `OMS` destination, `OmsPostProcessor`, and `*.outputSettings` targets.
- When a stack uses `config-param:*`, verify the key exists in every intended environment property file.
- When a Form.io dialog is launched from M/TEXT, verify both the `.formio` resource path and the data roots passed in `DataNodeList`.

## Validation

Run:

```bash
python scripts/validate_moms_conf.py <workspace-or-Configuration/moms.conf.xml>
```

Use script output as a triage aid: errors block a change, warnings require human judgment.
