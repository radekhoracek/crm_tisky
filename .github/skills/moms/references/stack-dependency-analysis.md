# Stack Dependency Analysis

Use this reference when a user asks how M/OMS stacks depend on each other, which stack runs first for a new document, which stack runs last, or how documents move through a workflow.

## Core Idea

Do not expect a stack workflow to be a simple list or explicit `StackStarterExtension` chain. In production-style M/OMS configurations, dependencies are often implicit and state-driven:

- `KW_MEDIUM` selects the processing branch.
- `KW_STATUS` selects the current lifecycle stage.
- custom status values declared in `SplitDocumentStates` map numeric database values to semantic names.
- auxiliary parameters such as `ablauf_status`, `aktionscode`, alias flags, job-status parameters, and timestamps gate retries or branch completion.
- `SQL` select conditions may express cross-document or cross-medium readiness that is not visible from simple `<Equal>` nodes.
- explicit `StackStarterExtension` is usually only one dependency mechanism and may appear mainly for technical or error stacks.
- `InstantStacks` can act as synchronous preprocessors that transform a newly arrived document into a custom status before ordinary stacks select it.
- `ExtensionPacks` can hold most of the real behavior; a top-level stack with few direct extensions may still render, call APIs, update status, or send mail through referenced packs.

## Recommended Workflow

1. Locate `Configuration/moms.conf.xml`. If the configuration is inside a ZIP, inspect or extract only the needed entries first.
2. List all `<Stack>` elements with:
   - `name`
   - `stackGroupID`
   - `splitDocumentStatus`
   - `oStackProcNewDocs`
   - `onlineStackCronPattern`
   - description
3. List all `<InstantStack>` elements with:
   - `name`
   - `Condition` parameters such as `KW_MEDIUM`
   - `splitDocumentStatus`
   - referenced `ExtensionPacks`
4. Build a status dictionary from `<SplitDocumentStates>`.
5. Build an extension pack dictionary from `<ExtensionPacks>`:
   - direct extension classes;
   - nested `ExtensionPackReference` values;
   - renderer destinations, script URLs, format URLs, web service calls, SQL updates, status setters, and mail extensions.
6. For each stack, summarize `<Select>` using:
   - `KW_MEDIUM`
   - `KW_STATUS`
   - `ablauf_status`
   - `aktionscode`
   - alias parameters
   - embedded `SQL` predicates, especially status numbers and media names.
7. Read direct `StackExtensions` and referenced `ExtensionPacks` in order and record:
   - `StatusSetterExtension` target status.
   - `SqlExtension` updates to `MOMS_SPLIT_DOC`, especially `KW_STATUS`.
   - `ParameterSetter` writes to status-like workflow parameters.
   - `StackStarterExtension` target stacks.
   - renderer, email, archive, print, API-callback, and delete extensions that represent terminal actions.
8. Convert numeric SQL status values back to state names using the declared `SplitDocumentStates`.
9. Build dependencies from matching outputs to selects:
   - instant stack `splitDocumentStatus` -> ordinary stack select conditions;
   - stack `splitDocumentStatus` or SQL-updated `KW_STATUS` -> other stack select conditions;
   - external/script callbacks -> states selected by later technical stacks;
   - `StackStarterExtension` -> explicitly started stack, with event and synchronous/asynchronous behavior;
   - cron-only cleanup stacks -> final lifecycle cleanup, not immediate processing.
10. Report branches, not just a single chain, when `KW_MEDIUM` creates separate first stacks.

## First Stack Heuristics

For a newly arrived split document, the first stack is normally the stack whose select matches:

- the initial `KW_STATUS`, commonly `WAIT_FOR_STACK_PROCESSING`;
- the document's `KW_MEDIUM`;
- optional branch parameters such as `aktionscode`;
- required alias flags or readiness conditions.

Before naming the first ordinary stack, check whether an `InstantStack` matches the same `KW_MEDIUM`. If it does, describe it as preprocessing and use its `splitDocumentStatus` as the input state for the first ordinary stack.

If several stacks can select `WAIT_FOR_STACK_PROCESSING`, group the answer by `KW_MEDIUM` and branch condition. Do not claim one universal first stack unless the configuration really has only one matching branch.

## Last Stack Heuristics

Define the last stack precisely:

- Last immediate business-processing stack: often an ACK/statistics/API callback stack after archive, print, email, or PDF retrieval is complete.
- Last cleanup stack: a scheduled eraser/delete stack that runs after TTL, `TODELETE`, or a retention condition.
- Last error path stack: an error notification stack that sets an error-info-sent status.

If a stack has `onlineStackCronPattern`, treat it as scheduled cleanup or maintenance unless the select shows it participates in immediate document flow.

## Interpreting SQL Selects

SQL selects often encode the most important dependencies. Inspect them for:

- `KW_STATUS=<number>` and `KW_STATUS <> <number>`;
- `kw_medium='<name>'`;
- grouped `kw_input_id` conditions that require all split documents of an input to reach a state;
- exclusions such as `kw_input_id NOT IN (...)`;
- callback states such as `PDF_ABRUF_DONE`, `ACK`, or `ACK_STATISTICS_DONE`;
- retry states such as `WIEDERANLAUF` paired with `ablauf_status`.

When SQL uses numeric states, translate them through `<SplitDocumentStates>` before explaining the workflow.

## Reporting Pattern

Use a concise state-machine summary:

```text
new split document: KW_STATUS = WAIT_FOR_STACK_PROCESSING

<medium/branch>:
  <first stack> -> <status>
  <follow-up stack> -> <status>
  ...
```

Then add a table:

```text
Stack | Selected when | Produces / next dependency
```

Call out explicit `StackStarterExtension` separately from implicit `KW_STATUS` dependencies. This distinction prevents over-reading the configuration as a direct call graph.

When `ExtensionPacks` are used, add a compact "Referenced behavior" note so the report does not imply that a stack is empty just because the work is hidden behind pack references.
