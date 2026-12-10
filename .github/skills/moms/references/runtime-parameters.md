# Runtime Parameters

Runtime parameters exist during M/OMS processing and are not always declared under `Parameters`.

Common runtime/system names include:

- `STACK_NAME`
- `STACK_RUN_ID`
- `START_TIME`
- `START_TIME_DATE`
- `COLLECT_FOLDER_NAME`
- `TEMP_COLLECT_FOLDER_NAME`
- `DOCUMENT_COLLECTION_NO`
- `DOCUMENT_STACK_POSITION`
- `DOCUMENT_TOTAL_SHEETCOUNT_2`
- `KW_RUN_ID`
- `KW_SPLIT_ID`
- `KW_SPLIT_TIME`
- `KW_INPUT_ID`

Treat names with the `KW_` prefix and documented runtime names as likely system/runtime parameters. Verify unusual names against the product documentation or local examples before marking them invalid.

Use runtime parameters for generated values such as temporary paths, derived file names, counters, and per-stack processing state. Use indexed M/OMS parameters for durable values needed by selection, sorting, grouping, Cockpit filtering, or API clients.
