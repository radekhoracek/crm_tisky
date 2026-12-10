# Workbench Testing

Use for M/Workbench preview and development-time checks.

## Surfaces

- WYSIWYG preview for visual rendering.
- Data view for current test data and data-node values.
- Errors view for syntax, reference, and build issues.
- Build and cleanup commands for refreshing Workbench's internal model.

## Workflow

1. Select the intended template and active test case.
2. Confirm the reported resource's owning Eclipse project is an intended M/TEXT project (nature `de.kwsoft.mtext.workbench.common.MTextNature` and builder `de.kwsoft.mtext.workbench.common.nature.MTextProjectBuilder`). If the project is documentation/scratch-only, remove that nature/builder rather than chasing false Errors-view markers — see `mtext-tonic-foundation` → `references/workspace-model.md`.
3. Inspect the Data view for populated nodes and mapping results.
4. Preview output in WYSIWYG.
5. Check Errors view and filter to relevant M/TEXT Tonic categories.
6. Run cleanup/build refresh when stale errors persist after correcting files.

## Limits

Workbench preview cannot fully simulate all user-editor behavior, action links, permissions, model search tree behavior, or Form.io dialogs. Use user-editor testing for those.

After cross-project reference edits, follow `references/validation-gates.md`: Workbench Errors-view success alone is incomplete without a runtime render, and a LocalEngine render alone is incomplete without Workbench.

## External Testcase Sidecar Edits

An open Workbench template editor owns a cached `.template.testcases` model. External edits to the sidecar can be overwritten when Workbench later serializes that stale cache.

Before editing `.template.testcases` outside Workbench:

1. Close the owning template editor, or reload it without saving cached testcase state.
2. Edit and parse the sidecar.
3. Let Workbench process the workspace / reopen the template.
4. Re-verify testcase count and datasource file references on disk.

A pre-save XML parse alone is not sufficient.
