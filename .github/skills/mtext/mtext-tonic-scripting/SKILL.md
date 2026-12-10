---
name: mtext-tonic-scripting
description: Write or review Tonic JavaScript for Rhino/ES5, data-model computed nodes, Part scripts, VisibleIf, ForEach, Switch, validation, action scripts, and DataNode.valueOf() safety.
---

# M/TEXT Tonic Scripting

Use this skill for JavaScript semantics and safety across Tonic data, document, and editor contexts.

## Required First Step

Apply `mtext-tonic-foundation` first. Use the owning domain skill for file placement.

## Route

- Engine and browser/server constraints: `references/rhino-es5.md`.
- `DataNode`, `$current`, `$root`, `.valueOf()`: `references/datanode.md`.
- Computed data model nodes: `references/computed-nodes.md`.
- Part scripts, `VisibleIf`, `ForEach`, `Switch`: `references/part-scripts.md`.
- Action link scripts and `$context`: `references/action-scripts.md`.
- Validation scripts: `references/validation-scripts.md`.

## Boundary

This skill does not decide where a script resource lives. Use data, document, or interactivity skills for the owning artifact.
