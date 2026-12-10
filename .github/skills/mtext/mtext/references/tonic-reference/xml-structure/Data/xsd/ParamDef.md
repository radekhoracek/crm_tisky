# ParamDef

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ParamDefType"></a>

## ParamDefType (complexType)

- **Complex content**
    - **Extends** · base [`AbstractDataNodeDefType`](AbstractDataNodeDef.md#complexType-AbstractDataNodeDefType)
        - **Ordered sequence** (1–1)
            - **Ordered sequence** (0–many)
                - **Choose one alternative** (0–1)
                    - **Element** `DataNodeDef` (1–1) · type [`DataNodeDefType`](DataNodeDef.md#complexType-DataNodeDefType) — Document data node definition. Each document data node (instance) references a data node definition, which defines its name, type, formatting and validation. Each data node definition can have children. Internal: The DataNodeDef is immutable, it can be constructed using the associated builder.
        - **Attribute** `dataSourceName` · type `xs:string`, use `optional` — For a template parameter, defines the name of the data source the parameter should be filled from.
        - **Attribute** `dataSourceDefinitionRef` · type `xs:string`, use `optional` — For a template parameter, defines an optional reference to a data source definition resource (used to associate metadata with the data source)
        - **Attribute** `dataMappingRef` · type `xs:string`, use `optional` — For a template parameter, defines the name of the data mapping resource which should be used when filling the parameter from the data source.
        - **Attribute** `provided` · type `xs:boolean`, use `optional` — Flag indicating that the parameter value will be automatically provided by the parent if not explicitly passed over in the part reference.
        - **Attribute** `optional` · type `xs:boolean`, use `optional` — For model parameters, the default is false and indicates if the parameter must be set in the corresponding PartRef, or if it can be omitted. For template parameters, the optional flag is true by default and indicates if the corresponding data source must be filled in when executing document data binding. If the parameter is optional and omitted, the corresponding DataNode is absent (has no instances), unless they have been computed by the script defined in #getScript().
        - **Attribute** `constantDataRef` · type `xs:string`, use `optional` — For a template parameter, defines an optional reference to a constant data source definition resource (used to associate metadata with the data source)

## Catalog dependencies

[AbstractDataNodeDef](AbstractDataNodeDef.md) · [DataNodeDef](DataNodeDef.md)
