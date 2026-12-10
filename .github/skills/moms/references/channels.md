# Output Channels

M/OMS workspaces often separate stacks by output channel.

The M/TEXT-side channel source is usually `*.outputSettings`: each `Target medium="..."` creates a M/OMS target with parameters. The M/OMS-side channel handling then starts in stack `Select` conditions.

Archive:

- Select archive medium/status.
- Set archive path and file name from environment config and document parameters.
- Render to PDF or XML-specific destination.
- Persist files or call a repository/API extension.
- Update archive status.

Local or central printing:

- Select print medium/status and sometimes recipient country or action code.
- Render PS, PCL, AFP, PDF, or PDF/VT.
- Apply OMR/marking when required.
- Collect by country, printer, cost center, recipient, or batch.
- Send to a printer queue, CUPS process, or external command.

Email:

- Render HTML/plain text body and one or more attachments.
- Derive subject from an M/TEXT destination or resource.
- Send through a configured mail server and optional mail user.
- Keep recipient, sender, reply-to, subject, and attachment parameters explicit.

Fax:

- Render TIFF or another fax-compatible format.
- Derive sender and recipient data.
- Hand off to a fax server, mail gateway, or external process.

PDF retrieval and PDF/VT:

- Render through dedicated destinations.
- Preserve key parameters for deterministic file names and retrieval labels.
- Validate output profile and color/profile resources when used.
