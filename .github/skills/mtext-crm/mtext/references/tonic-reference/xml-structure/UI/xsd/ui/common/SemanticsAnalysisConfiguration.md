# SemanticsAnalysisConfiguration

targetNamespace `urn:kwsoft:mtext:tonic:ui`, elementFormDefault `qualified`

<a id="complexType-SemanticsAnalysisConfigurationType"></a>

## SemanticsAnalysisConfigurationType (complexType)

- **Ordered sequence** (1–1)
    - **Element** `Scores` (0–1)
        - **Complex type**
            - **Ordered sequence** (1–1)
                - **Element** `Score` (0–many) · type `xs:string`
    - **Element** `Engines` (0–1)
        - **Complex type**
            - **Ordered sequence** (1–1)
                - **Element** `Engine` (0–many) · type `xs:string`
