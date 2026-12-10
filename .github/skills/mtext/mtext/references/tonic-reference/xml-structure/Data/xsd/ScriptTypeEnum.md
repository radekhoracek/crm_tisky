# ScriptTypeEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-ScriptTypeEnumType"></a>

## ScriptTypeEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `default` — The default, non-restricted JavaScript, executed by ExpressionExecutor
    - **Allowed value** `datanoderef` — Simple data node reference, in the form $\[.\]\*\[.instance()\], executed by DataNodeExpressionExecutor
    - **Allowed value** `string` — Just a string which will be used as is as the result of the "script evaluation"
