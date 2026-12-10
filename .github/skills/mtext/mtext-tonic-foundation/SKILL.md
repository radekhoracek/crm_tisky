---
name: mtext-tonic-foundation
description: Defines shared M/TEXT Tonic foundation rules: source-of-truth order, workspace projects, companion files, namespaces, SIMPLEDOM vocabulary, typed Parts, URI conventions, and validation policy. Use before creating, editing, or reviewing any specialized Tonic skill artifact.
---

# M/TEXT Tonic Foundation

Use this skill before any specialized M/TEXT Tonic skill produces or edits files. It owns the common rules; domain skills must link here instead of copying these rules.

## First Questions

For every Tonic artifact request, answer these before writing content:

1. Which project owns the file?
2. Which companion files are required?
3. Which namespace and root shape do existing resources in the target workspace use?
4. Which domain skill owns the detailed syntax?

## Source Order

Use this source order when facts conflict:

1. Existing resources in the target workspace win for serialized root elements, namespaces, folder placement, sidecars, and reference style.
2. Product documentation and research notes, when available, explain concepts and behavior.
3. The rules in this skill collection are defaults. When they disagree with the workspace, follow the workspace and report the deviation.

When a documentation note and an existing workspace artifact disagree about how to serialize a file, follow the workspace artifact.

## References

- Common invariants: `references/invariants.md`
- Workspace/project placement: `references/workspace-model.md`
- Companion files: `references/companion-files.md`
- SIMPLEDOM vocabulary: `references/simpledom.md`
- Typed Parts: `references/parts.md`
- URI and reference conventions: `references/references.md`
- Validation policy: `references/validation.md`

## Boundary

Do not use this skill as a replacement for domain skills. It does not own detailed `.datamodel`, `.mapping`, `.styleCollection`, `.pageLayouts`, `.template`, `.model`, `.formio`, or regression-test authoring.
