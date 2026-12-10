# Content Extensions

Use for framework-style slots where one resource contributes content into another resource's typed extension point.

## Concept

Content extensions invert normal inclusion. In the classical pattern, a template calls models. In the framework pattern, a framework model owns macro-structure and asks templates or models to provide content for named slots.

## Authoring Rules

- Prefer the classical pattern unless the workspace already uses framework content extensions.
- Keep extension types aligned with the content they accept, such as container-level slots for container content.
- Do not introduce a framework pattern as a cleanup step for a narrow document change.

## Boundary

This reference covers the concept and caution. Exact extension syntax should be copied from existing resources in the project.
