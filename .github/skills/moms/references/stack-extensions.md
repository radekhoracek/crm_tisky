# Stack Extensions

Stack extensions implement stack behavior. Preserve their order unless the task is explicitly about changing the processing sequence.

Common extension types:

- `ParameterSetter`: derives runtime or M/OMS parameters, often using `config-param:*` and format arguments.
- `RendererExtension`: renders documents through an M/TEXT destination such as `OMS-PDF`, `OMS-HTML`, `OMS-AFP`, `OMS-PCL`, `OMS-TIFF`, or `OMS-PDFVT`.
- `Calculator`: computes derived values before rendering or output.
- `MarkingExtension`: adds OMR, barcode, QR, or other marks.
- `CollectExtension`: groups or collects rendered outputs.
- `PersistenterExtension` or file extensions: writes files to archive, print, or transfer locations.
- `EmailExtension2`: sends email with rendered bodies and attachments.
- `JavaScriptStackExtension`: calls scripts from `mtx://Configuration/...` or project resources.
- `SqlExtension`: updates status tables or external state.
- `ProcessCallExtension`: invokes an external process or print helper.
- `StatusSetterExtension`: sets M/OMS processing status.
- `StackStarterExtension`: starts follow-up stacks.
- MFD attachment extractors and other project-specific extensions.

Check extension references:

- Renderer `destination` and preview `destinationName` must exist in `mtext.conf.xml`.
- Renderer `KeyConfiguration` maps M/OMS/runtime parameters into renderer keys. Check `JobKeyParameters`, `JobKeyParametersForAllOutputs`, and `DocumentKeyParameters`; each `KeyParameter` should have a source `parameter-name`, a `parameter-type`, and the renderer-facing `key-name`.
- For AFP, `DocumentKeyParameters` are commonly used for per-document AFP metadata. Confirm the M/TEXT destination consumes the same key names through `<keys>`, `${KEY}` placeholders in `renderer:metadata`, or a key handler.
- `scriptUrl="mtx://Configuration/..."` must point to an existing resource.
- Printer queues must be declared under `PrintingParameters`.
- Mail transports must reference declared `MailServers` and, where used, `MailServerUsers`.
- `config-param:*` keys must exist in the relevant environment property files.

Rendered document groups:

- To save a rendered group, configure `RendererExtension` with `renderDocumentGroup="true"`, `groupName`, `grpResourceName` such as `STACK_GRP_PRN`, and `persistRenderedDocumentGroup="true"`.
- Persist the group output with `PersistenterExtension` at `event="EVENT_TYPE_GROUP_END"` and the same `groupName`; set `nameOfResource` to the renderer `grpResourceName` and build the output name with `FileNameRoot`.
- Do not use `CollectExtension` only to write a rendered document group. Use it for collect-file workflows, not as the persistence step for a renderer group resource.
