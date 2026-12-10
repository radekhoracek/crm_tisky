# Workspace Model

Tonic artifacts live in an inheriting workspace, not in an isolated folder of random files. Before creating a resource, decide which project owns it and which projects may reference it.

## Project Roles

The example workspace shows three practical project roles:

- Configuration project: server and formatter configuration, hyphenation, spellchecking, OMS, and other runtime setup.
- Framework or library project: shared styles, layouts, output settings, framework models, common scripts, and global definitions.
- Content project: customer- or document-specific templates, models, data models, mappings, test data, and per-template companions.

Use the local workspace pattern first. If a project already contains similar resources, follow that placement.

## M/TEXT Nature And Validation Scope

Workbench validates a project as live M/TEXT only when that project's `.project` carries both:

- nature: `de.kwsoft.mtext.workbench.common.MTextNature`
- build command: `de.kwsoft.mtext.workbench.common.nature.MTextProjectBuilder`

Put those only on projects that intentionally own live Tonic resources. Documentation, evidence, scratch, or notes projects that happen to contain `.model` / `.template` / style copies must omit the nature and builder so Workbench does not emit false Errors-view markers for disposable files.

When creating or reviewing an Eclipse project that should not be M/TEXT-validated, confirm `.project` has neither entry before treating Errors-view noise as real.

## Inheritance Rule

Tonic workspaces use project inheritance. Shared resources should live where downstream projects can reference them without duplication. Domain-specific resources should remain in the content project unless there is clear evidence they are shared.

Do not move a resource into a framework/library project merely because it is reusable in theory. Shared placement is a real design choice, not a cleanup reflex.

## First Placement Questions

Ask these before writing:

1. Is this global/shared or specific to one template/project?
2. Does the target project already reference the project where this dependency lives?
3. Are similar files already present nearby?
4. Does the new resource need sidecars beside it?
5. Will a relative or project-qualified reference match nearby examples?

## Domain Delegation

This reference decides project-placement principles only. Detailed folder conventions for a concrete file type belong in the matching domain skill.
