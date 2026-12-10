# Operations

M/OMS operational commands are commonly handled with `momscmd` or the REST endpoints of the M/OMS integration adapter.

Typical operation classes:

- Activate or inspect configuration.
- Start or stop stacks.
- Start or stop online erasers.
- Split, send, export, delete, or inspect documents.
- Query configuration or runtime information.

Do not run operational commands unless the user explicitly asks. They can affect running systems.

Before suggesting an operational step:

1. Identify the environment.
2. Confirm whether the workspace is DEV/TEST/QS/PROD.
3. Validate `moms.conf.xml` and relevant properties.
4. State whether the action can update database schema, stack runtime state, documents, or external systems.

## REST Endpoints

Repository synchronization is covered by the `mtext-repository-synchronization` skills. The M/OMS integration adapter authenticates with `user` and `passwordplain` query parameters; pass credentials at runtime, never in files.

`POST {base}/moms-integration-adapter/stack/selection-info-2` with `{"stackName": "<STACK>"}` forces the server to load the stack configuration and returns how many split documents the stack would select. Use it after activation as a configuration check and before starting a stack.

`POST {base}/moms-integration-adapter/stack/start` with `{"name": "<STACK>", "runSynchronously": true, "runOnlineStackOnlyOneTime": true}` runs a stack once and returns the run status. Use synchronous runs for controlled tests.

`POST {base}/moms-integration-adapter/split-doc/update3` updates parameters of selected split documents:

```json
{
  "splitDocumentUpdateParameters": [
    {
      "select": [
        { "equal": { "logicalOperator": "AND", "parameterName": "KW_RUN_ID", "value": "<RUN_ID>" } }
      ],
      "updateParameters": [
        { "propertyType": "Number", "name": "KW_STATUS", "value": 1 }
      ]
    }
  ]
}
```

`GET {base}/adminFileAgent/showFileList?path=<url-encoded-path>` lists files on the server host. It usually uses HTTP Basic authentication.

## Reprocessing Documents

Stacks select by `KW_STATUS`. After a run, processed split documents no longer match a stack that selects `WAIT_FOR_STACK_PROCESSING` (commonly numeric `1`), so `selection-info-2` reports zero. To reprocess the same data, reset `KW_STATUS` with `update3` to the status the stack selects, narrowing the selection (for example by `KW_RUN_ID`). Check the returned update count, then confirm with `selection-info-2`. Resetting status in shared environments reprocesses real documents; treat it as an operational action.
