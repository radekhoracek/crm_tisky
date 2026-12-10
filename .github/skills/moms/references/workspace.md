# Serie M Workspace Layout

M/OMS configuration normally lives in the `Configuration` project of a Serie M workspace.

Typical projects:

- `Configuration`: M/OMS and M/TEXT configuration, environment property files, scripts, shared integration resources.
- Framework projects: reusable models, templates, Form.io dialogs, data models, actions, and shared scripts.
- Content projects: business templates/models that inherit from framework projects.
- `Fonts`: font assets referenced by M/TEXT rendering configuration.

Project references are defined in `.project` files. A content project can usually reference resources from inherited projects, but not from arbitrary sibling projects.

When resolving a resource:

1. Check the current project.
2. Follow project references recursively.
3. For configuration resources, check the `Configuration` project explicitly when paths use `mtx://Configuration/...` or `\\Configuration\\...`.

Do not copy customer project exports into this skill. Capture only generalized patterns.
