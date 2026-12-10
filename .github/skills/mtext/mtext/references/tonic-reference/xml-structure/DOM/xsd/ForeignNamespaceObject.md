# ForeignNamespaceObject

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="complexType-ForeignNamespaceObjectType"></a>

## ForeignNamespaceObjectType (complexType)

mixed `true`

Either text (CDATA), e.g. the base64 encoded image data, or a single element of another namespace, e.g. a charts:Chart.

- **Ordered sequence** (1–1)
    - **Wildcard element** (0–1) · namespace `##other`, processContents `lax`
