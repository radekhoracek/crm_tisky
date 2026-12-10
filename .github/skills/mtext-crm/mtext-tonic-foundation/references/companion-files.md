# Companion Files

Many Tonic resources are not complete as a single visible main file. The example workspace uses sidecar files heavily. Always inspect nearby resources before creating a new one.

## Common Sidecar Patterns

- Dot-prefixed metadata beside a resource, for example `.Name.model.metadata`.
- Per-template test cases, for example `.<TemplateName>.template.testcases`.
- Translation sidecars: `.X.metadata_<locale>.translation` (and similar locale-suffixed companions) tied to the resource and the project's configured languages.
- Properties sidecars, for example dot-prefixed `.properties` files.
- `.#scripts/` mirror trees for generated or associated script content.

The exact sidecars depend on resource type and local workspace practice. Domain skills must document the sidecars they own.

## Translation Sidecar States

Treat locale translation sidecars as three distinct states:

| State | Meaning |
|---|---|
| Absent | Path not present. Workbench encoding/structure checks fail if the project languages expect that locale sidecar. |
| Empty | File exists with zero bytes. Still a structural marker — emptiness does not mean disposable. |
| Populated | File exists with translation content. |

Preserve tracked empty locale sidecars. Do not delete them to "clean up" unused translations. Necessity follows the resource plus configured project languages, not file size.

## Completeness Rule

If a nearby resource type always has a sidecar in the same folder, creating only the main file is probably incomplete. Either create the required sidecar or explicitly report that the sidecar shape is unknown.

Before removing any locale translation sidecar, confirm it is not required by project language configuration. Prefer a missing-sidecar diagnostic over opening Workbench after a structural delete.

## Ownership

Foundation owns the sidecar habit, naming pattern, and translation-sidecar states. Domain skills own the contents:

- Document skill owns `.template.testcases` and links here for metadata/translation sidecars.
- Data and scripting skills own script sidecars when tied to data or computed-node behavior.
- Interactivity skill owns `.formio.i18n` and form-related companions.
- Testing skill owns regression workflow, not the `.template.testcases` resource format.
