# Script_1

targetNamespace `urn:kwsoft:mtext:tonic:script-conf`, elementFormDefault `qualified`

<a id="complexType-Script_1Type"></a>

## Script_1Type (complexType)

- **Attribute** `name` · type `xs:string`, use `required` — Script resource name including the absolute path.
- **Attribute** `inBrowser` · type [`InBrowserHandlingEnumType`](InBrowserHandlingEnum.md#simpleType-InBrowserHandlingEnumType), use `optional` — Defines the handling of a script in the browser editor.

## Catalog dependencies

[InBrowserHandlingEnum](InBrowserHandlingEnum.md)

## Application metadata

&lt;xs:appinfo xmlns:ns1="http://www.kwsoft.de/xml/editor/gui" xmlns:xs="http://www.w3.org/2001/XMLSchema"&gt; &lt;ns1:gui-info label="${res:Script.name.label}" editor-id="workspacefile"&gt; &lt;ns1:editor-param name="AllowedExtensions"&gt;js&lt;/ns1:editor-param&gt; &lt;/ns1:gui-info&gt; &lt;/xs:appinfo&gt; 

&lt;xs:appinfo xmlns:ns1="http://www.kwsoft.de/xml/editor/gui" xmlns:xs="http://www.w3.org/2001/XMLSchema"&gt; &lt;ns1:gui-info label="${res:Script.inBrowser.label}" editor-id="combo"&gt; &lt;ns1:editor-param name="EntryNamesAndValues" entryDelim="^" valueDelim="~"&gt;${res:ignore}~ignore^${res:inject}~inject&lt;/ns1:editor-param&gt; &lt;/ns1:gui-info&gt; &lt;/xs:appinfo&gt;
