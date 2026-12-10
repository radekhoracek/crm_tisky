# URI And Reference Conventions

Tonic resources refer to other resources through attributes and script strings such as `uri`, `ref`, `dataMappingRef`, and `scriptResource`. Foundation owns the serialized forms below. Domain skills own which attribute a file type uses.

## Absolute Form

Absolute resource attributes use two literal leading backslashes, then single backslash separators:

- Valid: `\\Project\Folder\Resource.ext`
- Invalid: `\Project\Folder\Resource.ext` (one leading backslash — Workbench treats this as missing even when LocalEngine may resolve it)
- Invalid: `\\Project\\Folder\\Resource.ext` (doubled internal separators)

Typical absolute attributes: `ref`, `dataMappingRef`, `dataSourceDefinitionRef`, `constantDataRef`, and absolute `uri` values that must name a project.

## Relative Form

Ordinary part references that resolve through project inheritance stay project-relative: no leading backslash, single separators.

Example: `uri="DocumentControls\Message.model"`

## Same-Path Overlay Bypass

When a resource shadows another at the same relative path and must call the upstream copy, use a workspace-qualified absolute `*PartRef uri` (same absolute form as above), not a single-leading-backslash path.

Example shape: `uri="\\UpstreamProject\DocumentControls\DocumentPartTypes\Letter.model"`

## Preservation Rule

When editing an existing workspace:

1. Inspect nearby resources of the same type.
2. Reuse their path style when it already matches Absolute Form or Relative Form.
3. Do not "normalize" a valid absolute path into a single-leading-backslash spelling, and do not invent a new style when nearby files already agree.

## Cross-Project Rule

Before referencing a resource in another project, verify that the project graph makes the target visible. If visibility is unclear, state that the project reference must be checked in the workspace rather than guessing.

## Authoring Check

Reject any absolute `ref` or `uri` whose value matches a single leading backslash followed by a project segment (`\Project\...`). Rewrite it to Absolute Form before finishing.

## Domain Delegation

Foundation owns Absolute Form, Relative Form, and Same-Path Overlay Bypass. Domain skills own exact attributes for their file types and point here for serialization.
