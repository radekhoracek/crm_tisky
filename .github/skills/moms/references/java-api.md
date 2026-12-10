# M/OMS Java API and Resources

Use the public APIs documented in the shipped Java API/Javadoc. Prefer classes from JARs marked `Public`; avoid relying on internal classes that are not in the public Javadoc.

## M/TEXT to M/OMS Postprocessor

`de.kwsoft.moms.client.postprocessor.OmsPostProcessor` is the M/TEXT postprocessor that sends the rendered document and a serialized control job to M/OMS.

Important points:

- `Configuration/mtext.conf.xml` destination `OMS` should use `de.kwsoft.moms.client.ocl.converter.OCLCommandHandler` and `de.kwsoft.moms.client.postprocessor.OmsPostProcessor`.
- A control job can be built directly through the model classes or generated from `.OCL` commands.
- After postprocessing, the new input id is available in the extension result map under `InputId`.

## Control Job Model

The public control-job model in `momsMtextPostprocessorAPI` is centered on:

- `ControlJob`: contains `List<Target>` and `List<Page>`.
- `Target`: has `targetId`, `controlElements`, `Metadata`, page-group metadata, and archive information.
- `Metadata`: contains `List<Parameter>`.
- `Parameter`: holds a parameter name and string value.
- `Page`, `Sheet`, `PageReference`, `OutputMarking`, `Barcode`, and `DrawImage`: describe rendered page and marking behavior.

When a splitter or stack extension changes a control job, keep target/page structure intact and update only the intended metadata or control elements.

## Extension Resource Access

Stack and splitter extensions access documents, control jobs, and rendered output through `ResourceAccess`.

Common resource names seen in workspaces and API documentation:

- `ORIG_DOC`: original input document.
- `ORIG_MCJ`: original control job.
- `STACK_MCJ`: target control job for the stack; use `putResource()` after in-memory changes so later extensions see the modified job.
- `STACK_PRN`: rendered output such as PDF, PS, PCL, or AFP.
- `STACK_GROUP_PRN` and `STACK_GROUP_PRN_PDF`: grouped rendered outputs in collection/collect stacks.
- Custom resource names such as `OMS_PARAM_LIST`, `OMS_PARAM_JSON`, `RES_ATTACHS`, or project-specific output names are normal; verify producer and consumer extensions.

Do not use `storeResource()` as a substitute for `putResource()` when modifying `STACK_MCJ` during stack processing. The API documentation notes that persistence of the stack control job is governed by stack configuration; use `putResource()` to make the changed in-memory resource available to later extensions.

Some server versions reject a `JavaScriptStackExtension` that declares `STACK_MCJ` in `ResourcesToWrite` unless the resource validity scope matches the runtime schema exactly. If configuration loading fails with a resource-scope error, check the deployed extension schema for the scope declaration. When the script runs directly before the renderer, in-place mutation of the control job returned by `getResourceNotNull("STACK_MCJ", true)` can be sufficient; confirm it in the rendered output.

## Traversing Control-Job Pages

To add per-page control elements such as `Barcode` or `OutputMarking` to every output page, including generated blank back pages, traverse in sheet order:

1. Build a page-id map from `controlJob.getPages()`.
2. Iterate `controlJob.getTargets()` and their control elements.
3. For a `Sheet`, process the front page reference, then the back page reference. Process a bare `PageReference` directly.
4. Track processed page ids to avoid duplicates.
5. Fall back to `controlJob.getPages()` for pages not reached through sheets.

Add the new elements to `Page.getControlElements()`. Run such a script after extensions that generate pages or sheets (for example markings that create back pages) and before the renderer.

## JavaScript Extensions (Rhino)

`JavaScriptStackExtension` scripts run on Rhino, not a modern JavaScript engine.

- Use ES5 syntax. A `node --check` pass does not prove Rhino compatibility.
- `SomeJavaClass.class.isInstance(obj)` fails ("no public instance field or method named `class`"). Compare class names instead: `String(obj.getClass().getName()) == "de.kwsoft.moms.controljob.model.Sheet"`.
- Convert Java strings with `String(...)` before comparing them with `==`.
- Script state persists across documents within a run; reset per-group state explicitly (for example when `KW_GROUP_POS <= 1`), not per document.

## Parameters and Events

- Splitter `START_DOCUMENT` sees the target control job before M/OMS parameter setting and text substitution.
- Splitter `END_DOCUMENT` runs after M/OMS parameters have been set from the control job and substitutions have been applied; extensions can still overwrite M/OMS parameter values.
- Stack extensions can access parameter values through read-only or read-write parameter access objects from the context.
- Additional-sheet calculations can only access indexed M/OMS parameters, so every value needed there must be stored in an indexed parameter.

## Review Checklist

- If JavaScript or Java extensions read a resource, find the extension that creates it.
- If a script reads `STACK_PRN` or `STACK_GROUP_PRN`, verify the preceding renderer or collect extension produces that resource.
- If an extension reads or writes parameters used by selects, sorting, grouping, or additional-sheet calculations, verify declaration and indexing.
- If a control job is modified, use the public model classes and resource access flow; avoid treating serialized MCJ bytes as opaque text.
