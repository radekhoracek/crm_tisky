# InBrowserHandlingEnum

targetNamespace `urn:kwsoft:mtext:tonic:script-conf`, elementFormDefault `qualified`

<a id="simpleType-InBrowserHandlingEnumType"></a>

## InBrowserHandlingEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `ignore` — Ignore the script in browser - useful for scripts that depend on the JVM.
    - **Allowed value** `inject` — Inject the script globally into the editor page - useful for scripts that depend on browser JS API.
