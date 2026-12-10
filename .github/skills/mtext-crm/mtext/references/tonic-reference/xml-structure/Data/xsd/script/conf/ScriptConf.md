# ScriptConf

targetNamespace `urn:kwsoft:mtext:tonic:script-conf`, elementFormDefault `qualified`

<a id="complexType-ScriptConfType"></a>

## ScriptConfType (complexType)

- **Ordered sequence** (1–1)
    - **Ordered sequence** (0–many)
        - **Choose one alternative** (0–1)
            - **Element** `Script` (1–1) · type [`Script_1Type`](Script_1.md#complexType-Script_1Type)

## Catalog dependencies

[Script_1](Script_1.md)

## Application metadata

&lt;xs:appinfo xmlns:ns1="http://www.kwsoft.de/xml/editor/gui" xmlns:xs="http://www.w3.org/2001/XMLSchema"&gt; &lt;ns1:gui-info contextLabel="${attr:name}" label="${res:Script.label}" showInTree="true" /&gt; &lt;/xs:appinfo&gt;
