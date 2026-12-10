# Production-Style Patterns

Large M/OMS workspaces commonly use these patterns:

- Separate stacks per channel: archive, online print, action/batch print, email, delete/ack setters, status managers, PDF retrieval, statistics.
- Status manager stacks that observe or update processing state.
- ACK/DEL setter stacks that notify upstream systems after success or deletion.
- Archive stacks that combine PDF rendering, XML or metadata generation, DMS/API calls, and SQL status updates.
- Print stacks that combine OMR/marking, render, collect, persist, CUPS/process calls, and reset or error handling.
- Error handling stacks started by failed stacks or status transitions.
- Instant preprocessing stacks that run synchronously for selected media and set a custom status before ordinary stack selection.
- Extension packs used as reusable building blocks for audit trail, callbacks, render tests, duplicate checks, statistics, and error notification.
- Environment properties for endpoint URLs, credentials, collect folders, and printer queues.
- Form.io dialogs in M/TEXT templates/models for user-entered data that later drives M/OMS routing or rendering.

When reviewing such configurations, map the end-to-end route:

1. Which M/TEXT template/model creates the document?
2. Which parameters decide channel and stack selection?
3. Does an `InstantStack` preprocess the document and set a custom status?
4. Which ordinary stack selects that status and medium?
5. Which direct extensions and referenced `ExtensionPacks` render, call services, send mail, persist files, or update SQL/status?
6. Which status, ACK/DEL, statistics, audit, or cleanup path closes the process?

## Extension Pack Pattern

In production configurations, a top-level stack may mainly define selection, grouping, sorting, and a few pack references. Treat referenced packs as part of the stack behavior when explaining or reviewing the flow.

For each pack reference, summarize:

- extension classes in execution order;
- renderer destinations and resource names;
- `mtx://Configuration/...` script and template resources;
- SQL statements that read or update workflow state;
- mail, web service, process call, archive, print, and status-setting side effects;
- nested pack references, if present.

Report unresolved pack references as errors. Report existing but unused packs as cleanup candidates, not blockers.

## Instant Stack Pattern

Use `InstantStacks` as a preprocessing layer in dependency analysis. They often match a medium, run synchronously, execute reusable packs, and set a custom `splitDocumentStatus`.

When an instant stack exists for a medium:

- start the branch with the instant stack;
- name the custom status it produces;
- find ordinary stacks that select the produced status;
- keep error/retry behavior separate from the happy path.
