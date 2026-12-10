<a id="chapter_pqw_dt5_nhb"></a>

# Reference

This chapter contains an overview of the properties and style characteristics of the TONIC DOM elements.

<a id="section_vr4_5tw_xqb"></a>

## Properties description

The following tables explain the properties of M/TEXT TONIC elements, organized thematically. The designation given in brackets refers to the designation in the code. The column *Property of* indicates to which elements of the DOM the respective property is assigned.

If you want to know which properties you can assign to a specific element, open a template and focus on the element in the structure tree. You will then find all the associated configuration options in the *Properties* view.

<a id="section_yxx_s3c_lvb"></a>

### General

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Bezeichnung"></a><br>Title (Title) | Contains the title of an element. The labels are partially displayed in the user editor.<br>The labels of the following elements can also be specified dynamically via data model nodes: Section, Elements in the Guide Area, and Data Entry Area, where a trailing space is interpreted as the end of the data model node and is not output. To display a $ character, double-enter $$. The value displayed in the user editor changes dynamically when the user changes the data model node value. | Section, Action Link, Selection, Diagram, Document, Case, Switch,Field (user interaction), Field Group (user interaction), For Each, For Each in marker, Content Link, Logical Document, Part, Button, Else, If, If Marker |
| <a id="Eigenschaft_Beschreibung"></a><br>Description | Contains the description of an element. This is displayed for some elements in the user editor and can be read aloud by a screen reader.<br>**The following applies to radio buttons:** The description is displayed as a note in PDF viewers and read out by screen readers if no field ID is specified. | Document, Input field, For Each, For Each in marker, Logical document, Case, Switch, Option field, Part, PDF option field group, Button, Else, Signature field, If, If Marker |
| <a id="Eigenschaft_Elementtyp"></a><br>Element type | Specifies the element type. | Paragraph, Paragraph Part, Section, Attachment, Annotation, Annotation Reference, Output Control, Output Target, Selection, Barcode, Model, Container, Data, Diagram, Document, Case, Switch, Input Field, Endnote Container, For Each, For Each in marker, Footnote Container, Graphic, Content Extension, Inline Graphic, Comment, Logical Document, Marker, Marker Reference, Marker Reference (Numbering), Marker Reference (Page Number), Numbering, Optional Container, Option Field, Part, PDF Form Events, PDF Option Field Group, Button, Page Number, Page Number, Else, Static Container, Table, Column, Table Footer, Table Header, Row, Cell, Signature Field, Translation, Translations, If, If Marker |
| <a id="Seitennummer_erste_Seite"></a><br>First page number (DynamicPageNumberStart) | Sets the page number for the initial page generated within the section.<br>The section property is a script or a data node reference.<br>Its value must be an Integer or a String which can be converted to an integer. If the value is zero or negative then the section's page numbering continues from the previous section, or starts at 1 if no previous section exists. A `null` value or an empty string is ignored, reverting to the default behavior as if the property were not set.<br>As with the *PageNumberStart* section style property, *DynamicPageNumberStart* only affects *PageNumber* and *PageCount* when their scope is *Section*, or when no scope is specified since *Section* is the default. | Section |
| <a id="Eigenschaft_ID"></a><br>ID (id) | Here an ID can be defined by which the element can be referenced by other elements (e.g. by a content link).<br>For some elements a dynamic ID can be specified via a data model node: *Field group (user interaction)*, *Part* | Paragraph, Paragraph part, Section, Action link, Attachment, Note, Note reference, Selection, Barcode, Model, Case, Switch, Container, Diagram, Document, Input field, Endnote container, Field group (user interaction), For Each, For Each in marker, Footnote container, Graphic, Content extension, Inline graphic, Logical Document, Numbering, Optional Container, Option Field, Part, PDF Form Events, PDF Option Field Group, Button, Else, Static Container, Table, Column, Table Footer, Table Header, Row, Cell, Signature Field, Translation, Translations, If, If Marker |
| <a id="Seitenumbruchbeschraenkungen_lockern"></a><br>Relax pagination constraints (RelaxPagination Constraints) | The formatter's style property constraints<br>Keep together<br>Keep together with next<br>Keep together with previous | Section |
| <a id="Eigenschaft_Sprache"></a><br>Language | Specifies the language in which hyphenation and spell checking are performed for the element. Values can be as JavaLocale (e.g. 'de_DE') or M/TEXT internal 3-letter code ('GER'). Values can be specified directly, as data model nodes, or via a JavaScript expression. | paragraph, paragraph part, section, attachment, annotation, container, document, endnote container, footnote container, optional container, static container, table, table footer, table header, row, cell |

<a id="section_zxx_s3c_lvb"></a>

### Attachments

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Auszugebende_Seiten"></a><br>Pages to use (n,m-n,...) (pageRange) | Comma-separated list of integers. Specifies which pages of a multi-page document are to be output as an attachment. The value can be specified statically or dynamically via a data model node. The $ syntax applies to dynamic values. A subsequent space is interpreted as the end of the data model node.<br>**Example.**<br>For example, use two fixed values that contain the first and last page of the pages to be output: `$StartPage -$EndPage`<br>Or reference a data model node that already contains all pages, e.g. the content `1,3-4` | Attachment |
| <a id="Eigenschaft_PDF-Formularfeldbelegung"></a><br>PDF form field assignment (PDFFormFieldMapping) | Specifies default values for PDF form fields. Data model nodes or JavaScript expressions can be specified as values. | Attachment |
| <a id="Eigenschaft_URL_Anlage"></a><br>URL (url) | URL for referencing attachment data | attachment |

<a id="section_ayx_s3c_lvb"></a>

### Notes

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Anmerkungstyp"></a><br>Note type | Specifies the type of the annotation. Possible values: footnote, endnote | Annotation |

<a id="section_byx_s3c_lvb"></a>

### Output control

| Properties | Description | Property of |
| --- | --- | --- |
| <a id="Eigenschaft_OMSOptionen"></a><br>OMS Options (UserData) | Here the parameters SPLIT_SYNC, CONFIDENTIAL, ISTACK_THROW_EXCEPTION can be assigned values. These are forwarded to the OMS Post Processor when documents are sent to the OMS. For a detailed description of each value, see | Output control |
| <a id="Eigenschaft_Heften"></a><br>Staple | Specifies whether the pages to which the output control applies should be stapled. | Output control |
| <a id="Eigenschaft_Parameter"></a><br>Parameters | Output destination parameters for M/OMS are specified here.<br>In the output destination parameter dialog, the *name of* the parameter and its *value* are specified. These can be specified as a string or dynamically via a data model node. For complete dynamization, a multiple data node can be selected in the *Loop* field, via which a loop is formed. | Output control, output target |
| <a id="Eigenschaft_RendererMetadata-Ausgabesteuerung"></a><br>Renderer metadata | Renderer metadata is specified here.<br>In the renderer metadata dialog, the *name of* the parameter, its *scope* and *value* are specified. *Name* and *value*can be specified as a string or dynamically via a data model node. For complete dynamization, a multiple data node can be selected in the *Loop* field, over which a loop is formed.<br>It is also specified whether the renderer metadatum should be ignored and not transferred to the MFD if the value is *empty (Ignore if empty*). | Output control |
| <a id="Eigenschaft_BenutzerdefinierteInstanzID"></a><br>User-defined instance ID (instanceIdExpression) | Specifying multiple output targets with the same medium but different User Defined Instance ID will create multiple split targets in M/OMS that have the same medium. | Output target |
| <a id="Eigenschaft_Ersetzungen"></a><br>Replacements | This is where text replacements are made for the output target, specifying the string to replace, the string to insert as a JavaScript expression, the replacement type (Insert, Overwrite, Same Length), and the range (All, Original, Copies). | Output target |
| <a id="Eigenschaft_Kopien"></a><br>Copies (Copies) | This specifies the number of copies for the output target. A numeric value is expected, which can also come from a data model node or a JavaScript expression. | Output target |
| <a id="Eigenschaft_Medium"></a><br>Medium (medium) | Specifies a medium for continued processing in M/OMS. | Output target |
| <a id="Eigenschaft_SeitenbindungDesInhalts"></a><br>Page binding of the content (outputPaging) | Specifies whether the content of the output target is page bound. Possible values: unknown, page bound, pageless. | Output target |
| <a id="Eigenschaft_AlleDokumentdatenUebernehmen"></a><br>Transfer all document data (computeAllData) | Specifies whether all virtual data model nodes are computed and thus also available in the TONIC HTML Renderer and TONIC Scriptable Renderer. It is sufficient that at least one active output target is set to *true*. Possible values:<br>*true* (All virtual nodes are calculated and are available in the TONIC HTML Renderer and TONIC Scriptable Renderer.),<br>*false* (Only the calculated data model nodes used in the document are available in the renderers. Attempting to access an unused node will result in an exception). | Output target |

<a id="section_p5h_1yc_w1c"></a>

### Models

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Editierplatzhalter"></a><br>Editing placeholder (name pattern) (modelEditingTarget) | Here you specify a name pattern to select which models use this position in this editing template when they are opened from the project explorer in M/Workbench or in Content Hub.<br>Please note that the data provision of the model should be correct for all models that are included via the name pattern and for which there is no more specific editing placeholder that takes effect first.<br>The value entered here is automatically transferred to the nearest editing template assignment *model-editing-templates.met*. If no editing template assignment exists in the project or in referenced projects, an editing template assignment is automatically created in the *Configuration* project. | Model |

<a id="section_cyx_s3c_lvb"></a>

### Barcodes and 2D codes

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Aufloesung"></a><br>Resolution | Specifies the resolution in PPI. | Barcode |
| <a id="Eigenschaft_Ausrichtung"></a><br>Orientation (Ori) | Specifies the orientation of the barcode. Possible values are rotation by 0°, 90°, 180° and 270°. | Barcode |
| <a id="Eigenschaft_AusrichtungUmkehren"></a><br>Orientation inverted (OriInv) | Specifies whether the barcode should be mirrored. | Barcode |
| <a id="Eigenschaft_CodeTyp"></a><br>Code type (Code) | Specifies the type of encoding. Possible values are Code 128, Code 39, Code 39 Extended, Data Matrix, EAN-128, EAN-13, EAN-8, Interleaved 2 of 5, PDF417 and QR Code. | Barcode |
| <a id="Eigenschaft_Daten"></a><br>Data (Input) | Here you can enter the data to be encoded in the barcode. | Barcode, Diagram |
| <a id="Color"></a><br>Color | Specifies the color of the barcode. As with the other barcode properties, the color can be specified directly by selecting it from a palette or by using a calculated parameter value. In the latter case, the value assigned to the parameter must be a string containing an encoded color value in one of the following formats:<br>Format: rgb(X,X,X)<br>Format: cmyk(X,X,X,X)<br>To configure the color of the "white" pixels, set the *Transparent=Yes* property for the barcode and specify the barcode's *background color* using a style (*ImageStyle*). | Barcode |
| <a id="Eigenschaft_KachelgroesseX"></a><br>Tile size X (TilesizeX) | Specifies the tile size in X direction in pixels. | Barcode |
| <a id="Eigenschaft_KachelgroesseY"></a><br>Tile size Y (TilesizeY) | Specifies the tile size in Y-direction in pixels. | Barcode |
| Transparent (Transparent) | If this option is set to<br>Yes<br>No | Barcode |
| <a id="Eigenschaft_Fehlergrad"></a><br>Error level | Numeric value indicating the level of error correction.<br>For the code type Code 39 and the code type Code 39 Extended possible values are 0 (the generated code gets no additional control character) and 1 (the generated code gets an additional control character).<br>For code type PDF417 possible values are 0 (no error correction) and 1 to 8 (PDF417 error correction level).<br>For the code type QR possible values are 0 (Level L: 7% of code words/data can be recovered), 1 (Level M), 2 (Level Q) and 3 (Level H).<br>For the code type *Interleaved 2 of 5*, the specification of the error level has no effect.<br>For the other code types, no error level can be specified. | Barcode |
| <a id="Eigenschaft_Kodierung"></a><br>Encoding | Specifies the type of encoding for the barcode. Valid for the code type QR. | Barcode |
| <a id="Eigenschaft_Codegroesse"></a><br>Code size (Size) | Specifies the size of the barcode. Valid for code type Data matrix. | Barcode |
| <a id="Eigenschaft_BarcodeSpalten"></a><br>Data columns (DataColumns) | Specifies the number of columns of barcode. If the value is not set, it will be calculated automatically based on the input string. This way the completeness of the data is preserved. Valid for code type PDF417. | Barcode |

**Note.**

All properties in the Barcode section can also be assigned the values of data model nodes or inline parameters.

<a id="section_dyx_s3c_lvb"></a>

### Accessibility

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Alternativtext"></a><br>Alternate text (Alt) | Here you can specify a description as a JavaScript expression available in accessible formats (accessible PDF variants and HTML). | Paragraph part, barcode, diagram, graphic, inline graphic |

<a id="section_eyx_s3c_lvb"></a>

### User interaction

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Rechtschreibpruefung"></a><br>Spellchecking | Specifies whether spellchecking of the entered data is performed in the element. The spellchecking language is the document language. The default is<br>false | Data, input field, field (user interaction) |
| <a id="Eigenschaft_Datenmodellknoten-Benutzerinteraktion"></a><br>Data model node (dataNode) | Here you can specify the data model node to which the content link should point. This is then brought into focus, animated and activated in the user editor. | Content link (user interaction) |
| <a id="Eigenschaft_AusfuehrungVorgeschrieben"></a><br>Execution mandatory | Indicates whether execution of the action link is mandatory for the end user. Mandatory action links are highlighted in the guide and listed as errors if they have not been processed. The<br>ValidationState | Action link |
| <a id="Eigenschaft_BeimOeffnenAusfuehren"></a><br>Run on open (runOnOpen) | Specifies whether the action or content link is automatically executed when the document is opened. If the properties is used with a content link, it is possible to specify which element should be focused when the editor is opened. Possible values:<br>Never, Always, Once | Action link, content link |
| <a id="Eigenschaft_BeimSchliessenAusfuehren"></a><br>Run on close (runOnClose) | Specifies whether the action link is automatically executed when the document is closed.<br>The property takes effect when the document is closed in the following ways: Via the *Close*button on the user editor toolbar, via closing the window (X) on the Deamon client, and via closing the editor via a *tonicEditor.js close()*call.<br>Please note that the action link must contain the *$context.close()* call to close the document, since the actual call to close is aborted by the property. Exception: if the action link calls a modal dialog and not a script.<br>The *Save Document* dialog is not executed automatically, but can be built into the script.<br>Possible values: *Never, Always, Once* (Once: the action link will be executed on close if it has not already been run manually or automatically). | Action link |
| <a id="Eigenschaft_Hinweistext"></a><br>Hint (hint) | A hint text for the clerk can be entered here.<br>For action links and content links, the hint text is displayed directly under the name (unless the *GuideHintAsBubble* entry in the *default.editor.layout.xml* file has been set to true).<br>For fields and field groups, the hint is displayed in a tooltip when the user moves the mouse over the entry in the user editor. | Action link, content link, field, field group |
| <a id="Eigenschaft_IDUebergeordneteFeldgruppe"></a><br>Parent field group ID (parentId) | If an ID is set here and a field group with this ID exists in the document, the field will be specified in the corresponding field group at runtime.<br>The value can be specified dynamically via a data model node. | Field (user interaction), field group (user interaction) |
| <a id="Eigenschaft_IDUebergeordneterGuideEintrag"></a><br>Parent guide entry ID (parentId) | If this option is set and a field group with the specified ID exists in the document (provided by the template or another model used in the document), the element will be inserted into this group in the user editor at runtime. | Action link, content link (user interaction). |
| <a id="Eigenschaft_IDVerknuepftesInhaltselement"></a><br>Linked content element ID (targetId) | The ID of the DOM element to which the content link should point can be specified here. The element is then brought into focus, animated and activated in the user editor.<br>The value can be a string, a data model node or a combination. | Content link |
| <a id="Eigenschaft_InhaltBeimAufrufSelektieren"></a><br>Select content on call-up (preselect) | Specifies whether the content of the linked content element should be selected when the content link is called. This means that the content is selected in its entirety each time the content link is called. | Content link |
| <a id="Eigenschaft_NurDieseFeldgruppeAnzeigen"></a><br>Display only this field group (ID) (inputAreaGroupID) | Here you can restrict the content in the *Data* area of the user editor.<br>If an ID is specified, only the field group with this ID is displayed in the Data area after clicking the content link. This restriction of the data area is implemented in the user editor via the filter in the Data area. Users can remove the restriction by removing the filter. | Content link |
| <a id="Eigenschaft_NurReferenzierteFelderAnzeigen"></a><br>Display only referenced fields (showReferencedOnly) | Here you can restrict the content in the *Data* area of the user editor.<br>The *Yes* option means that after clicking the content link, only the fields linked to this content link are displayed in the Data area. This restriction of the data area is implemented in the user editor via the filter in the Data area. Users can remove the restriction by removing the filter.<br>If you have specified a valid value in the [Display only this field group (ID)](#Eigenschaft_NurDieseFeldgruppeAnzeigen) property, only the field group specified there is displayed in the user editor.<br>If you select *No* here, the Data area will not be restricted. | Content link |
| <a id="Eigenschaft_FeldgruppenIDFuerModalenDialog"></a><br>Field group ID for modal dialog (inputAreaGroupID) | The ID of a field group in the data input area can be specified here. This field group will be opened for editing when the action link is clicked in a modal dialog before the action script is executed. The field group will then not appear in the data entry area. | Action link |
| <a id="Eigenschaft_Script"></a><br>Script(Script) | Here a script to be executed is stored as JavaScript expression. The $context object can be accessed in the script. | Action link |
| <a id="Eigenschaft_showInToolbarAs"></a><br>Show in toolbar as (showInToolbarAs) | Specifies whether the action shortcut is displayed in the *Guide* area or in the toolbar of the TONIC user editor.<br>This specifies the name of a toolbar button. If the specified element is present in the toolbar at runtime, the action link will be displayed there instead of in the *Guide*.<br>A corresponding button (element *Action*) in the toolbar must be defined. It is sufficient to define the attributes *name* and *code* at the button. The value of the attribute *code* must be *ActionCode:EXECUTE_ACTION_LINK*, the value of the attribute *name* is freely selectable. This name is specified in the action link under *Button for toolbar display*. | Action link |

<a id="section_fyx_s3c_lvb"></a>

### Data

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Datenmodellknoten-Daten"></a><br>Data model node (dataNode) | Specifies the associated data model node. | Data, input field, field (user interaction), radio button |
| <a id="Eigenschaft_Editierbar"></a><br>Editable (editable) | The value true enables inplace editing of data model nodes if corresponding INPUT rights are set. | Data |
| <a id="Eigenschaft_Beim_Editieren_aufloesen"></a><br>Resolve on edit (Resolve) | The value true allows to resolve the reference of a data model node. This makes all the functionalities of the user editor available for editing the content.<br>After the reference has been resolved, the entered data is not saved in the data model node. If the *Editable* property is set in addition to this property, the *Resolve on edit* property takes precedence. | Data |
| Hint (hint) | For editable data elements, this (multilingual) text is displayed as a mouse-over hint. | Data |

<a id="section_gyx_s3c_lvb"></a>

### Diagrams

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Diagrammtyp"></a><br>Chart type (chartType) | Defines the type of the chart. Possible values are XY, areas, pie, ring and bar. | Chart |
| <a id="Eigenschaft_DatenDiagramm"></a><br>Data (charts:DataSeries) | Here you can enter the data to be displayed in the chart. Several data series can be entered.<br>The behavior of the chart with multiple data series is as follows: In an XY chart, each data series is displayed in a different color, with multiple data series displayed in a single chart. Similarly, in an area chart, each area has a different color. Since the areas overlap, some values from one data series can be hidden by the area drawn by another data series. The arrangement of the data series on top of each other is the same as in the definition. In a bar chart, multiple bars are displayed for each X value, one from each data series that has that value. In a ring and pie chart, multiple data series form concentric rings.<br>Data series have a localizable *Name* property that sets the title for the series in the chart legend. | Chart |

<a id="section_hyx_s3c_lvb"></a>

### Documents

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Vorschaugrafik"></a><br>Preview graphic (previewImageUri) | Specifies which graphic should be shown to the user as a preview during template selection.<br>The syntax is //&lt;Project&gt;/&lt;Folder&gt;/&lt;File&gt;.&lt;Extension&gt; | Document |
| <a id="Eigenschaft_Symbol"></a><br>Icon (iconUri) | Specifies which graphic to show to the user as an icon during template selection. The icon is reachable via the api.<br>The syntax is mtx://&lt;Project&gt;/&lt;Folder&gt;/&lt;File&gt;.&lt;Extension&gt; | Document |
| <a id="Eigenschaft_Fragmente"></a><br>Fragments (Fragments) | Specifies which fragment projects to search for. For example, a data model node $Data.Region can be specified if fragment projects are defined for different regions in which your company is represented. | Document |
| <a id="Eigenschaft_LogischesDokument"></a><br>Logical document (logicalDocument) | Property of document parts that indicates whether it is a logical document. A logical document is a logical unit within a document. It can contain all elements that a document can contain, for example several sections. Possible values: true, false.<br>Within a logical document, the Scope property **&lt;PageCount scope="logicaldocument"&gt; &lt;/PageCount&gt;** can be used to generate a separate consecutive page numbering for the logical document. The [scope](#Eigenschaft_Gueltikeitsbereich) for marker references and marker loops can also be set to the logical document.<br>Nesting of logical documents is not recommended. In case of nesting the following applies:<br>- If a Logical Document is referenced at a location that is not in a Logical Document, the document is used as the scope instead.<br>- Each page can belong to only one logical document. In the case of nested logical documents, it belongs to the closest logical document.<br>&nbsp;&nbsp;&nbsp;&nbsp;Example with nested logical documents, in which the page count is output on each page of a document. In this case, the page count contains the scope *Logical Document* in each case: | Only if the element is of<br>element type |

<a id="section_iyx_s3c_lvb"></a>

### Print

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Papierzufuhr"></a><br>PaperSource | This specifies the logical name of the printer's paper source to be used for printing the page. | Page |
| <a id="Eigenschaft_Ausgabeschacht"></a><br>Output Tray (OutputTray) | Specifies an output tray for the print. | Page |

<a id="section_jyx_s3c_lvb"></a>

### Form fields

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_FeldID"></a><br>Field ID (PDF, HTML) (fieldId) | Name of the field which will be passed to a PDF or HTML form. Corresponds to the HTML attribute *name*.<br>Possible values are a string or the reference to a data node (not a complete JavaScript). The reference is resolved during formatting and the formatted data node value is used as the field ID in the PDF/HTML.<br>If the value does not begin with a dollar sign, it is interpreted as a string. A dot at the beginning of the value serves as an escape character if you want to use a string that begins with a dollar sign.<br>**Note.**<br>The *Field* value creates a field with the name "Field" in the PDF file.<br>For the value *$Field1*, the data node Field1 is used. If the data node exists, points are removed from its formatted value and the result is used as the field name in the PDF output. If the data node does not exist, a formatting error is generated.<br>The value *.$Field1* creates a field with the name "$Field1" in the PDF file.<br>**The following applies to radio buttons:** The value of the field ID is displayed as a hint in PDF viewers and read out by screen readers. | Input field, radio button, button, signature field. |
| <a id="Eigenschaft_FormularID"></a><br>Form ID (HTML) (formId) | Assigns the field to an HTML form. Corresponds to the HTML attribute<br>form | Input field, radio button, button, signature field |
| <a id="Eigenschaft_GruppenID-PDF-HTML"></a><br>Group ID (PDF, HTML) (groupId) | Group ID which will be passed to a PDF or HTML form.<br>Possible values are a string or the reference to a data node (not a complete JavaScript). The reference is resolved during formatting and the formatted data node value is used as the group ID in the PDF.<br>If the value does not begin with a dollar sign, it is interpreted as a string. A dot at the beginning of the value serves as an escape character if you want to use a string that begins with a dollar sign. | Radio button |
| <a id="Eigenschaft_WerteIndex"></a><br>Value index (valueIndex) | Radio buttons are used for data model nodes where a value list is stored and one of the values is to be "checked". Usually a radio button is generated for each entry of the value list. All radio buttons for the same data model node are assigned the same group ID so that only one can be selected by the user in the finished document. The *Value Index*property specifies the value of the value list to which the radio button belongs, with a value of 0 representing the first item in the value list, a value of 1 representing the second, and so on. The value -1 means that the radio button is always selected.<br>If no field ID and no description are set for the option field, the description of the value is displayed as a note in PDF viewers and read out by screen readers. If there is no description of the value, the value itself is used. | Radio button |
| <a id="Eigenschaft_GruendeFuerUnterschrift"></a><br>Reasons for signature (Reasons/Reason) | A list of reasons for signing can be specified here. The signer can or must select a reason when signing digitally. | Signature field |
| <a id="Eigenschaft_GrundangabeOptional"></a><br>Reason optional (reasonOptional) | Specifies whether specifying a reason is optional when signing. The default is<br>true | Signature field |
| <a id="Eigenschaft_Name-PDFOptionsfeldgruppe"></a><br>name (name) | The name of a PDF option field group corresponds to the<br>group ID (PDF, HTML) of | PDF option field group |

<a id="section_kyx_s3c_lvb"></a>

### Graphics

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Grafiktyp"></a><br>Image type (type) | Specifies the type of a graphic. This value is automatically filled for barcodes and charts (en.kwsoft.mtext.tonic.barcode or urn:kwsoft:mtext:tonic:charts). | Barcode, diagram, graphic, inline graphic |
| <a id="Eigenschaft_InlineParameter"></a><br>Inline parameter (InlineImageParam) | Parameters (data model nodes or JavaScript expressions) are defined or stored here. These can be selected in the properties drop-down menus in the Barcode section. | Barcode |
| <a id="Eigenschaft_InlineDaten"></a><br>Inline data (InlineImageData) | For internal use | Graphic, Inline graphic |

<a id="section_xc1_2fp_3wb"></a>

### Comments

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Kommentartext"></a><br>Comment text | The text entered here is displayed in the<br>Tasks | Comment |
| <a id="Eigenschaft_Kommentartyp"></a><br>Comment type | Possible values: *Comment*, *Todo*, *Fixme*.<br>*Todo* and *Fixme* comments are displayed in the *Tasks* view. | Comment |
| <a id="Eigenschaft_Prioritaet"></a><br>Priority | Possible values: *Low*, *Normal*, *High*.<br>Comments with the priority *Low* or *High* are marked accordingly in the *Priority* column of the *Tasks* view. | Comment |

<a id="section_lyx_s3c_lvb"></a>

### Layouts

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Name-Region"></a><br>Name | The name of a region can be referenced by containers, which are then inserted into the region. | Region |
| <a id="Eigenschaft_Inhaltsdrehung"></a><br>Content rotation (contentRotation) | Specifies whether the content of a region should be rotated. The specification is made in degrees. Possible values: 0, 90, 180, 270. | Region |
| <a id="Eigenschaft_ProduktionAufLetzterSeite"></a><br>Production on last page (produceOnLastPage\] | Specifies whether the region is output on the last page of the document. Possible values: Yes, No, Only on last page. | Region |
| <a id="Eigenschaft_Geltungsbereich_letzte_Seite"></a><br>Last page scope (lastPageScope) | Specifies to which type of last page the value<br>Production on last page | Region |
| <a id="Eigenschaft_RolleInAusgabestruktur"></a><br>Role in output structure (role) | Specifies the role of an element in the output structure. Among other things, this is needed to create accessible documents. | Region |
| <a id="Eigenschaft_Breite"></a><br>Width | Specifies the width of a region. This property is not reflected in the layout code. Changes affect the Distance Right value. | Region |
| <a id="Eigenschaft_Hoehe"></a><br>Height | Specifies the height of a region. This property is not reflected in the layout code. Changes affect the<br>Distance Bottom | Region |
| <a id="Eigenschaft_BasisLayout"></a><br>Parent layout (parentRef) | This specifies the base layout to be eferenced on the page. | Page |
| <a id="Eigenschaft_Querformat"></a><br>Landscape | Specifies whether the page should be in landscape format. | Page |
| <a id="Eigenschaft_RendererMetadata-Layouts"></a><br>RendererMetadata (RendererMetadata) | Defines metadata for passing to renderers. | Page |
| <a id="Eigenschaft_Seitenformat"></a><br>PageSize | Specifies the dimensions of the page. Common formats can be selected. You can also define other formats using the<br>width<br>height | Page |
| <a id="Eigenschaft_Abstand"></a><br>Spacing (distance) | Specifies the distance of a page of the region to the edge of the page. | Region |
| <a id="Eigenschaft_Anker"></a><br>Anchor (anchorSide) | Specifies to which edge of the page the<br>distance | Region |
| <a id="Eigenschaft_Mindest-Medienbreite"></a><br>Minimum media width (MinMediaWidth) | Specifies the minimum media width for which the layout or style variant is used. | Responsive layout |
| <a id="Eigenschaft_Spaltenabstand"></a><br>Column gap (ColumnGap) | Specifies the column spacing between regions. | Responsive Layout |
| <a id="Eigenschaft_Zeilenabstand"></a><br>Row gap (RowGap) | Specifies the row spacing between regions. | Responsive Layout |
| <a id="Eigenschaft_HintergrundbildPositionierungshilfe"></a><br>Background image (positioning aid) | Specifies a background image as a design aid. | Page |

<a id="section_myx_s3c_lvb"></a>

### Logic

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Fall"></a><br>Case | Specifies the value (as JavaScript) under which the part is to be output in the document. The part must be surrounded by a corresponding *Switch* that contains the comparison value. | Case, Switch, For all, For all in marker, Logical document, Part, Else, If, If marker |
| <a id="Eigenschaft_Fallauswahl"></a><br>Switch | Contains a JavaScript expression whose value determines which of the cases in a switch is output in the document. | Case, Switch, For all, For all in marker, Logical document, Part, Else, If, If marker |
| <a id="Eigenschaft_SichtbarWenn"></a><br>Visible if (VisibleIf) | Sets a visibility condition for an element. Possible values are data model nodes or a JavaScript expression.<br>For action links, this property refers only to the visibility of the action link in the guide. A script that is executed when opening or closing will also be executed if the value at *Visible if* is set to **false**. | Action link, Output target, Selection, Model, Field (user interaction), Field group (user interaction), For Each, For Each in marker, Content link, Logical document, Part, Else, If, If marker, Case, Switch, Table column |
| <a id="Eigenschaft_SichtbarWennMerker"></a><br>Visible if marker (VisibleIfMarker) | Sets a visibility condition depending on marker contents. You have access to the number of marked values via the<br>count<br>values\[&lt;index&gt;\]<br>name<br>occurrence<br>scope | Selection, Model, For Each, For Each in marker, Logical Document, Part, Else, If, If Marker, Case, Switch. |
| <a id="Eigenschaft_SchleifeUeber"></a><br>Loop over (ForEach) | Defines a loop over a multiple data model node or script. | Output Target, Selection, Model, For Each, For Each in marker, Logical Document, Part, Else, If, If Marker, Case, Switch |
| <a id="Eigenschaft_SchleifeUeberMerker"></a><br>Loop over marker (ForEachMarker) | Defines a marker loop. The content is output once for each marker with the corresponding marker name. The<br>scope | Selection, Model, For Each, For Each in marker, Logical Document, Part, Else, If, If Marker, Case, Switch |
| <a id="Eigenschaft_Validierung"></a><br>Validation | Defines validation rules for the element. Possible inputs are JavaScript expressions and data model nodes. | Selection, Model, For Each, For Each in marker, Logical Document, Part, Else, If Marker, Case, Switch |
| <a id="Eigenschaft_SchleifeBeimEditierenAufloesen"></a><br>Resolve loop on edit (resolveLoopOnEdit\] | Specifies whether a loop should be resolved on edit. If *true*, the loop elements can be edited independently. If *false,* changes to one loop element will also affect the other loop elements. The default setting is *true*.<br><a id="plp_rrk_y2c"></a><br>**Note.**<br>If the loop contains a dynamically referenced model or a dynamic content model and the user starts to edit the content provided by this model, then *resolveLoopOnEdit=false* will be ignored. | Selection, Model, For Each, For Each in marker, Logical Document, Part, Else, If, If Marker, Case, Switch |
| <a id="Eigenschaft_SchleifenelementAlias"></a><br>Loop element alias (alias) | Here the data model node, over which a loop is defined, is provided with an alias. So you can use the alias (as $Alias) within the loop to access the current loop element. If one specifies the entire path to the data model node, one only reaches its value in the first instance of the data model. | Output target, Selection, Model, For Each, For Each in marker, Logical document, Part, Else, If, If marker, Case, Switch |
| <a id="Eigenschaft_GruppenID-OptionalerContainer"></a><br>Group ID (groupId) | Here all optional containers belonging together can be given a unique group ID. If several containers with the same group ID are assigned to a region, the container that was defined first will be printed. The other containers with the same group ID will not be printed. | Optional Containe |
| Selection | Here the type of selection is defined. Under<br>Condition<br>(All selectable<br>(Only one select<br>Optional selection<br>(false<br>(true | Selection |
| <a id="Eigenschaft_Vorausgewaehlt"></a><br>Selection membership: Preselected (selectorDefault) | Under *Preselected*, you can specify whether the part should be preselected in the selection.<br>Possible values:<br>- *Ja*: The part is selected by default in a selection.<br>- *Nein*: The part is selected by default in a selection (Default).<br>- *Mandatory*: The value Mandatory causes the part not to be displayed in the selection, but to be output in the document when the selection is inserted.<br>- Datamodel node: Preselection is based on a boolean datamodel node, which is defined under [Associated data model node](#Eigenschaft_ZugeordneterDatenmodellknoten). | Selection, Model, For Each, For Each in marker, Logical document, Part, Else, If, If Marker |
| <a id="Eigenschaft_ZugeordneterDatenmodellknoten"></a><br>Selection membership: Associated data model node (SelectorAssociatedDataNode) | The value of the specified boolean datamodel node is updated when the part is selected/deselected in the user editor. In combination with the value<br>Datamodel node<br>Preselected | Selection, Model, For Each, For Each in marker, Logical document, Part, Else, If, If Marker |
| <a id="Eigenschaft_Zuklappen"></a><br>Collapse | Defines whether entries in the guide or field groups are expanded or collapsed. Possible values are data model nodes or a JavaScript expression.<br>The property is evaluated when the document is opened and after document data is changed, allowing elements to be reduced/expanded depending on the data situation. | Action link, field group (user interaction), content link (user interaction), guide folder (user interaction) |

<a id="section_nyx_s3c_lvb"></a>

### Marker

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Gueltikeitsbereich"></a><br>Scope (scope / pageScope) | You can restrict the scope in which a marker reference should search for markers. The *Scope* value specifies this scope. Markers from other scopes are ignored in the reference. Possible values: document, page, table, marker loop, section, logical document.<br>Note: In a marker reference (page number), the scope is specified in two places. The scope in the General area specifies in which area markers are searched (scope). The scope in the Page numbering area specifies the area whose page number is printed (pageScope). The possible values here are Section, Document, Logical Document.<br>For page number and page count the properties Validity *range* specifies over which range the count runs. Possible values: Document (The page number or number of pages is output in relation to the entire document.), Section (The count starts anew in each section.), Logical document (The count runs over the logical document, starting at 1, regardless of the [Page numbering start value](#Stil_SeitennummerierungStartwert) style property). For the Page number and Marker reference (page number) elements, note the interaction with the [Position](#Eigenschaft_PositionMerker) property. | marker reference, marker reference (numbering), marker reference (page number), page number, number of pages |
| <a id="Eigenschaft_Operation"></a><br>Operation (operation) | Specifies which aggragate operation should be performed on the markers to concatenate the marker values. Possible values:<br>concatenate<br>sum<br>script | Marker reference, marker reference (numbering), marker reference (page number). |
| <a id="Eigenschaft_Platzhalter"></a><br>Placeholder (Placeholder) | A placeholder is specified here. This should be approximately the same length as the expected output of the reference. | marker reference, marker reference (numbering), marker reference (page number) |
| <a id="Eigenschaft_Skript"></a><br>Script (Script) | A script is stored here, which is called once for each relevant marker (i.e. all markers of the specified scope with the specified name). The script has the task to update the value of the variable *result*, by calculating the current marker*value* with the already calculated *result*. The following variables are available within the script:<br>- *result*: Carries the respective updated, cumulative value for the marker reference.<br>- *value*: Contains the current marker value over which the calculation runs.<br>- *index*: Contains the index of the current marker, based on 0.<br>- *count*: Contains the total number of relevant markers. | marker reference, marker reference (numbering), marker reference (page number). |
| <a id="Eigenschaft_Hyperlink_erzeugen"></a><br>Generate hyperlink (produceHyperlink) | Specifies whether the marker reference or the reference to an annotation should produce a hyperlink. The hyperlink will be taken into account when rendering to PDF and HTML and in the TONIC user editor. The paragraph [sub-styles](#Stil_Unterstreichung-Hyperlink) [text color (hyperlink)](#Stil_Textfarbe-Hyperlink) and [underline (hyperlink)](#Stil_Unterstreichung-Hyperlink) are applied to the automatically generated hyperlinks. | Marker reference, marker reference (numbering), marker reference (page number), annotation reference |
| <a id="Eigenschaft_Vorkommen"></a><br>Occurrence | Specifies which markers to use in the reference. Possible values: first, last, previous, next, all previous, all. | Marker reference, Marker reference (numbering), Marker reference (page number). |
| <a id="Eigenschaft_Ausgabeformat"></a><br>Output format (OutputFormat) | Here you can define the output format for the reference. | Marker reference (numbering), marker reference (page number) |
| <a id="Eigenschaft_PositionMerker"></a><br>Position (position) | Indicates which page number is to be specified. For the marker<br>reference (page number) | Marker reference (page number), Page number |
| <a id="Eigenschaft_Werteformat"></a><br>Value format (InputFormat / OutputFormat) | Input and output format are defined here. The input format is used to parse the marker content before performing the specified<br>operation | Marker reference |
| <a id="Eigenschaft_Name-Merker"></a><br>name (name) | A marker has a name by which it can be referenced. If several marker nodes with the same name occur in the document or the marker is passed through several times in a loop, this results in the list of values of the marker. | marker, marker reference, marker reference (numbering), marker reference (page number) |
| <a id="Eigenschaft_MerkerinhaltAusgeben"></a><br>Render marker content (rendered) | Specifies whether the content of the marker is rendered. With the value<br>false | Marker |

<a id="section_oyx_s3c_lvb"></a>

### Numbering

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Ebene"></a><br>Level (level) | Specifies the numbering level of a paragraph. | Paragraph |
| <a id="Eigenschaft_Definition"></a><br>definition (numberingId) | Specifies the ID of the numbering to be used. | Paragraph |

<a id="section_whh_pxt_jwb"></a>

### Parts

| Properties | Description | Property of |
| --- | --- | --- |
| <a id="Eigenschaft_Skript_Ressource"></a><br>Part-global script functions (scriptResource) | This can be used to specify the name of a JavaScript resource that will be loaded. The JavaScript elements it contains are available within the element in scripts. | Selection, Model, Document, For Each, For Each in marker, Logical Document, Part, Else, If, If Marker, Case, Switch. |
| <a id="Eigenschaft_BenutzereingabenInSchleifeTeilen"></a><br>Share user input in loop (shareUserInput) | Parts and models can be created repeatedly in a loop. If they contain fields that are displayed in the editor areas *Data*, *Guide* or as inplace-editable data fields, the property Share *user* input in loop determines how these fields are created.<br>If *true*, each field in the guide and data entry areas is created only once. User input in data fields is shared for all fields.<br>If *false* (default), fields are created separately for each loop pass. The inputs are valid only for the field of a loop pass. | Selection, Model, Document, For Each, For Each in marker, Logical document, Part, Otherwise, If, If marker, Case, Switch |

<a id="section_pyx_s3c_lvb"></a>

### Rights

| Properties | Description | Property of / Element type |
| --- | --- | --- |
| <a id="Eigenschaft_Erlaubt"></a><br>Allowed | Here you can explicitly allow editing rights on an element for specific user groups or users. The value INPUT refers to the changes of data fields in the data input area or via in-place editing. The EDIT value means modifying content such as modifying, deleting, and adding. The ANNOTATE value specifies whether users can make document annotations. The REMOVE value indicates whether users are authorized to delete the element from the document. You can make permission dynamic via a JavaScript expression in the<br>ApplyIf | Document, For Each, For Each in marker, Logical Document, Part, Else, If, If marker, Case, Switch. |
| <a id="Eigenschaft_Verweigert"></a><br>Denied | Here you can explicitly deny editing rights to an element for specific user groups or users. The value INPUT refers to the changes of data fields in the data input area or via inplace editing. The EDIT value means modifying content such as modifying, deleting, and adding. The ANNOTATE value specifies whether users can make document annotations. The REMOVE value indicates whether users are authorized to delete the element from the document. You can make permission dynamic via a JavaScript expression in the<br>ApplyIf | Document, For Each, For Each in marker, Logical Document, Part, Else, If, If marker, Case, Switch. |

<a id="section_qyx_s3c_lvb"></a>

### References

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Hyperlink"></a><br>hyperlink (hyperlink) | The destination address for a hyperlink is stored here. The value can be fixed, come from a data model node or a JavaScript expression. | Paragraph, barcode, diagram, graphic |
| <a id="Eigenschaft_URI"></a><br>URI (uri) | Specifies a URI that statically points to a resource that is being referenced.<br>The syntax for graphics is mtx://&lt;Project&gt;/&lt;Folder&gt;/&lt;File&gt;.&lt;Extension&gt; | barcode, model, diagram, graphic, inline graphic |
| <a id="Eigenschaft_Einfuegepunktregel"></a><br>Insertion point rule (insertionPointRules) | Here an insertion point rule file (\*.mipr) is referenced. Here the insertion point rule has priority over editing rights that are set on the corresponding part. For more information about insertion point rule files, see | Document, For Each, For Each in marker, Logical Document, Part, Else, If, If marker, Case, Switch. |
| <a id="Eigenschaft_DatenURI"></a><br>Dynamic URI (DataUri) | Here you can specify a JavaScript expression that points to a resource. This will then be included dynamically.<br>The *If URI cannot be resolved*attribute specifies what happens if the URI cannot be resolved. Possible values: *generate formatting error* (default), *do not produce element*, *alternative, use static URI*.<br>Under Alternative URI, a static URI can be specified that can be used as an alternative. | Attachment, barcode, model, diagram, graphic, inline graphic. |
| <a id="Eigenschaft_DynamischerInhalt"></a><br>Dynamic content (TONIC XML format) (DataContent) | A JavaScript expression is specified here that points to a data model node. At runtime, the content of the data model node is used as the source for the content of the model.<br>This property and the [URI](#Eigenschaft_URI) and [Dynamic URI](#Eigenschaft_DatenURI)properties are mutually exclusive. Only one of the properties can be used at a time.<br>The possibilities of what the data model node may contain are limited. A list of allowed elements can be found at *target\\bin\\API\\mtextTonicDataContentPart* in your assembly directory or on kwconnect. | Model (container part reference and paragraph part reference only) |

<a id="section_ryx_s3c_lvb"></a>

### Tables

| Properties | Description | Properties of |
| --- | --- | --- |
| <a id="Eigenschaft_Zeilenzusammenfassung"></a><br>Row span (rowSpan) | Specifies how many table rows a cell spans. The value can be specified directly, as a data model node, or via a JavaScript expression.<br>**Limitations:.**<br>If a cell that spans multiple rows (*rowSpan* &gt; 1) is split across a page break, some of the rows it spans may be moved to the next page based on their *keepWithPrevious* or *keepWithNext* attributes. This may result in an incorrect table layout.<br>In a correct implementation, part of the spanning cell would also need to move to the next page. At the same time, the part of the cell and its contents that remain on the first page would need to be reformatted.<br>The formatting results should be correct if *keepWithNext/keepWithPrevious* are not used at all, or, if they are used, they cover the complete *rowSpan*.<br>In some rare cases, the table layout can be corrected by slightly adjusting the table's position. | Cell (table) |
| <a id="Eigenschaft_Spaltenzusammenfassung"></a><br>Column span (colSpan) | Specifies how many table columns a cell spans. The value can be specified directly, as a data model node, or via a JavaScript expression. | Cell (table) |
| <a id="Eigenschaft_Zugeordnete_Tabellenkopfzellen_ID"></a><br>Associated table header cell IDs (headerCellIds) | Specifies to which columns or cells of a table header a cell is assigned. This is particularly relevant for creating irregular tables in accessible formats. Irregular tables are tables in which several cells have been joined to one cell and it is therefore not clear to which column the cell belongs.<br>The ID of a header cell of the same table is specified.<br>If a PDF 1.4 output is to be created, cell-to-column mapping can also be used in regular tables to work around the lack of support for automatic cell-to-header mapping in this old PDF specification. | Cell (Table) |

<a id="section_dwx_pry_m3c"></a>

### Border Text

| Properties | Description | Properties of |
| --- | --- | --- |
| Top | Contains the text that appears in the top border line.<br>Values can be specified as a string, data model node, or JavaScript expressions.<br>(see also [Border Text Style](#Stil_Umrandungstexte)).<br>**Note.**<br>The border text is printed in a single line; there are no line breaks or other formatting algorithms. Special characters such as tabs or line breaks are replaced by spaces.<br>The text length is not validated. If the text is too long, it will be printed beyond the border. In this case, no formatting error will be reported. | Barcode, Container, Diagramm, Grafik, Optional Container, Static Container |
| Right | Contains the text that appears in the right border line.<br>Values can be specified as a string, data model node, or JavaScript expressions.<br>(see also [Border Text Style](#Stil_Umrandungstexte)). | Barcode, Container, Diagramm, Grafik, Optional Container, Static Container |
| Left | Contains the text that appears in the left border line.<br>Values can be specified as a string, data model node, or JavaScript expressions.<br>(see also [Border Text Style](#Stil_Umrandungstexte)). | Barcode, Container, Diagramm, Grafik, Optional Container, Static Container |
| Bottom | Contains the text that appears in the bootom border line.<br>Values can be specified as a string, data model node, or JavaScript expressions.<br>(see also [Border Text Style](#Stil_Umrandungstexte)). | Barcode, Container, Diagramm, Grafik, Optional Container, Static Container |

<a id="section_csw_dt5_nhb"></a>

## Description of style properties

In the following tables you will find the description of M/TEXT TONIC style properties and their default values. They are arranged thematically. The designation in brackets refers to the designation in the code.

If you want to know which style properties you can assign to a specific TONIC DOM element, open a template and focus on the element in the structure tree. In the *Properties* view, you will then find all the styles you can assign to that element.

<a id="section_zc1_2fp_3wb"></a>

### Section

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Seitenlayouts"></a><br>Page layouts (PageLayouts) | Defines the layout for pages created within a section. |  |
| <a id="Stil_SeitennummerierungStartwert"></a><br>Page numbering start value (PageNumberStart) | Specifies the page number for the first page created within the section. The value<br>continue | 1 |
| <a id="Stil_Seitentyp"></a><br>Page type (PageSide) | Specifies the type of page (front, back, following) of the first page created within the section. | Front |
| <a id="Stil_DuplexModus"></a><br>Duplex Mode (DuplexMode) | Defines the settings for multi-page print (duplex or simplex). | Double-sided, long side |
| <a id="Stil_LetzteRueckseiteErzwingen"></a><br>Force last back page (EnforceLastBackPage) | Specifies whether static content (e.g. company logo and board line) should be produced on the last back page of a document, even if it has no content. | No |
| <a id="Stil_Responsive_Layout"></a><br>Responsive Layout (ResponsiveLayoutRef) | Defines the Responsive Layout for a section. |  |

<a id="section_ad1_2fp_3wb"></a>

### Attachments

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_OriginaleSeitengroessen"></a><br>Original Page Sizes (OriginalPageSizes) | Specifies whether the original page size should be preserved as opposed to the page size specified in the section layout. | No |
| Maximum page width (maxPageWidth) | Determines the maximum permissible page width of the attachment page, to which an *AttachmentSectionStyle* is applied. |  |
| Minimum page width (minPageWidth) | Determines the minimum permissible width of the attachment page, to which an *AttachmentSectionStyle* is applied. |  |
| Maximum page height (maxPageHeight) | Determines the maximum permissible height of the attachment page, to which an *AttachmentSectionStyle* is applied. |  |
| Minimum page height (minPageHeight) | Determines the minimum permissible height of the attachment page, to which an *AttachmentSectionStyle* is applied. |  |

<a id="section_bd1_2fp_3wb"></a>

### Expansion of graphics

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_AnRahmenbreiteAnpassen"></a><br>Fill container width (FillContainerWidth) | If no absolute width is specified for a graphic, this value determines whether the width of the graphic should be stretched to fill the available container width. Otherwise the width of the original graphic will be used. | No |
| <a id="Stil_AnRahmenhoeheAnpassen"></a><br>Fill container height (FillContainerHeight) | If no absolute height is specified for a graphic, this value determines whether the height of the graphic should be stretched to fill the available container height. Otherwise the height of the original graphic will be used. | No<br>Exception: In inline graphics the default is Yes. |
| <a id="Stil_Streckung"></a><br>Stretch | Specifies if and how the original graphic should be stretched to fill the preconfigured size. | Original size |
| <a id="Stil_HorizontalePosition"></a><br>Horizontal position (ShiftX) | Moves a graphic horizontally away from the page margin by the specified value. |  |
| <a id="Stil_VertikalePosition"></a><br>Vertical position (ShiftY) | Moves a graphic down by the specified value. If the<br>text flow |  |
| <a id="Stil_Textfluss"></a><br>Text flow (WrapText) | Specifies how the following text flows around a graphic. Possible values: *After graphic*, *Through graphic*, *Left around* graphic, *Right* around graphic.<br>The property affects only subsequent paragraphs that are in the same container. Paragraphs in following containers, in nested containers or in a following table ignore the property and use all available space. Their content is printed over the graphic. | After graphic |
| <a id="Stil_HorizontaleAusrichtung"></a><br>Horizontal alignment (HorizontalAlignment) | If space is available after stretching a graphic in the horizontal direction, this value specifies how the image should be aligned horizontally. | Center |

<a id="section_cd1_2fp_3wb"></a>

### Extension and positioning of objects

| Properties | Description | Default value |
| --- | --- | --- |
| <a id="Stil_Breite"></a><br>Width | Specifies the absolute width of an object. If no value is specified for a graphic, the width is taken from the dimensions of the original graphic or the width of the container, see<br>Fit to frame width |  |
| <a id="Stil_Hoehe"></a><br>Height | Specifies the absolute height of a graphic. If no value is specified, the height is taken from the dimensions of the original graphic or from the height of the container, see *Fit to frame height*.<br>Specifies the height of the container. Possible values are *Automatic,* *Fill*, and a fixed value. Inside and outside spacing and border are not included in the height. With the *Fill* specification, the container is expanded to the height of the next parent element, which has a fixed height. It is possible to align the contents of the container in the middle or at the end, see *Vertical alignment*. By specifying *Automatic*, the height behaves as if no value is specified. This is useful to override an inherited value. |  |
| <a id="Stil_VertikalePositionElternelement"></a><br>Vertical position in parent element (VerticalPosition) | Specifies how an element should be positioned vertically. If the value *Middle* or *Bottom* is selected, the positioning is based on the remaining space on the page. The following element is then moved to the next page.<br>Special case: If a parent element has a defined height, the vertical position is based on this height, not on the available space on the page. | Top |
| <a id="Stil_HorizontalePositionElternelement"></a><br>Horizontal position in parent element (HorizontalPosition) | Specifies how an element should be positioned horizontally. Possible values are left*(start*),*center (center*), right (*end*). For this properties to take effect, the element needs a fixed width.<br>In containers, the width can be set using the *Column Definition - Column - Width*property. In tables, each column must have a fixed column width so that the table as a whole does not expand to the entire available width. | Left |
| <a id="Stil_VertikaleAusrichtung-Grafik"></a><br>Vertical alignment (VerticalAlignment) | If space is available after stretching a graphic in the vertical direction, this value specifies how the image should be aligned vertically. Possible values on graphics: *Start*, *Center*, *End*.<br>For containers and cells of tables, this value specifies the vertical alignment of the **content** within the container or cell. Possible values: *start*(the content is placed at the beginning), *middle* (the content is placed in the middle), *end* (the content is placed at the end), *stretch*(the content is stretched to the height of the container or cell. This applies to expandable content such as a table).<br>For containers, the *Height* style property must not be set to *Automatic*, otherwise the size of the container will adjust to the content.<br>For cells, the properties only have an effect if another cell in the row is higher.<br>With the value *Extend* the following applies: Objects of the content arranged next to each other are all extended (e.g. all cells in a table row). For objects arranged one above the other, only the last object is expanded (for example, rows in a table). | Center |

<a id="section_dd1_2fp_3wb"></a>

### Output

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Verborgen_Ausgabe"></a><br>Hidden | If an object has the style property *Hidden*, it is only output if the *Hidden /protected elements visible* option is set in the corresponding destination. Hidden elements are transferred to the MFD.<br>This description applies to paragraph parts, graphics and inline graphics. The description for PDF fields can be found [here](#Stil_Verborgen).<br>For more information on defining destinations, see the 'MWorkbench' manual, section "Destinations (output channels)". | false |
| <a id="Stil_ZusaetzlicheCSSKlassen"></a><br>Additional CSS classes (AdditionalCssClasses) | This style property is used to simplify the use of custom or third-party CSS frameworks.<br>Enter a string here that contains CSS class names (separated by a space if there is more than one), e.g. "btn btn-primary". The TONIC HTML renderer adds these names to the "class" attribute of the elements to which the corresponding style is assigned.<br>You can define whether or not named and inline styles should also be included in the "class" attribute via the setting *Specify CSS classes for elements* of the TONIC HTML Renderer. |  |

<a id="section_ed1_2fp_3wb"></a>

### Accessibility

| Properties | Description | Default value |
| --- | --- | --- |
| <a id="Stil_RolleInAusgabestruktur"></a><br>Role in output structure (Role) | Specifies the role of an element in the output structure. | empty (role corresponds to the implicit value of the element) |

<a id="section_fd1_2fp_3wb"></a>

### Container

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_VertikalerUeberlauf"></a><br>Vertical overflow (VerticalOverflow) | Specifies the behavior when the contents of a container exceed its vertical extent. Possible values are *default*, *error*, *truncate* and *extend*.<br>The *Default* value causes a page break for containers that allow it (containers and endnote containers) and gives an error for static, footnote, or optional containers. The *Truncate* value truncates the container content at the bottom of the container and the *Expand*value expands the container to the height of the next parent element with defined height. Once this height is reached, the *Standard* value takes effect.<br>The value *Error, otherwise shrink content* returns an error if a specified *container height* is exceeded. This allows you to limit the amount of text that can be entered, for example. | Default |
| <a id="Stil_HorizontalerUeberlauf"></a><br>Horizontal overflow (HorizontalOverflow) | Specifies the behavior when the content of a container exceeds its horizontal extent. Possible values are<br>Error<br>Truncate | Error |
| <a id="Stil_InhaltsdrehungContainer"></a><br>Content rotation (ContentRotation) | Specifies whether the content of a container should be rotated. The specification is made in degrees. Possible values: 0, 90, 180, 270.<br>If containers with content rotation are nested in a container or region with rotated content, the rotations add up.<br>If no [height](#Stil_Hoehe) is specified, a container expands to the full available height if its content is rotated 90° or 270°.<br>Page breaks are allowed only in containers with content rotation of 0°. |  |

<a id="section_gd1_2fp_3wb"></a>

### Diagrams

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_BezeichnungenAnzeigen"></a><br>Show title | Specifies whether the diagram's title should be displayed above the diagram. | Yes |
| <a id="Stil_Standardschriftart"></a><br>Default font | Specifies the default font style for all output labels.<br>AWT fonts are needed to calculate the layout of the diagram. When the fonts are provided, they are searched in the *bitmap generation font set* in the current destination*(preview* in the editor). If no *bitmap*generation font set is configured in the destination, the default font set of the destination is used. However, this only works if the default font set contains fonts that can be read by AWT (e.g. TrueType or OpenType fonts). For an AFP or PCL destination with native AFP or PCL fonts in the font set, a *bitmap generation* font set must be configured. | SANS |
| <a id="Stil_Standardscriftgroesse"></a><br>Default font size | Specifies the default font size for all output designations. | 12pt |
| <a id="Stil_Standardschriftstil"></a><br>Default font style | Specifies the default font style for all output labels, e.g. italic, bold. | 0 |
| <a id="Stil_Standardtextfarbe"></a><br>Default text color | Specifies the default text color for all output labels. | black |
| <a id="Stil_Hintergrundfarbe-Diagramm"></a><br>Background color | Specifies the background color of the diagram | rgb(230,230,230) |
| <a id="Stil_Gitternetzfarbe"></a><br>Grid color | Specifies the color of the grid lines. To create no grid lines, specify<br>none | rgb(210,210,210) |
| <a id="Stil_DiagrammRahmenfarbe"></a><br>Plot border color | Specifies the color of the frame around the diagram. | rgb(210,210,210) |
| Diagram, Markers | Specifies the style of the markers of values in XY and area diagrams. |  |
| <a id="Stil_BezeichnungSchriftgröße"></a><br>Title font size | Specifies the font size of the chart's label. Overrides the<br>Default font size |  |
| <a id="Stil_BezeichnungSchriftart"></a><br>Title font | Specifies the font of the diagram's label. Overwrites the<br>Default |  |
| <a id="Stil_BezeichnungSchriftstil"></a><br>Title font style | Specifies the font style of the diagram's label. Overwrites the<br>Default |  |
| <a id="Stil_BezeichnungFarbe"></a><br>Title color | Specifies the font color of the diagram's label. Overwrites the value<br>Default text color |  |
| <a id="Stil_DiagrammFarben"></a><br>Plot Colors | Here you can select the colors for displaying the values in the diagram. For the diagram types XY, Area and Bar the first of the defined colors is used. For the diagram types pie and ring the colors are used in the order of their definition. |  |
| <a id="Stil_LegendePosition"></a><br>Legend, Position | Specifies the position of the legend in relation to the chart. Possible values are: *None, Outside right, Outside bottom, Inside top, Inside top left, Inside top right, Inside bottom, Inside bottom left, Inside bottom right.*<br>If a position inside the chart is selected, the legend may obscure the chart. | Outside, right |
| <a id="Stil_LegendeSchriftgroesse"></a><br>Legend, font size | Specifies the font size of the legend. |  |
| <a id="Stil_LegendeSchriftart"></a><br>Legend, font | Specifies the font of the legend. |  |
| <a id="Stil_LegendeSchriftstil"></a><br>Legend, Font style | Specifies the font style of the legend. |  |
| <a id="Stil_LegendeTextfarb"></a><br>Legend, Text Color | Specifies the text color of the legend. |  |
| <a id="Stil_LegendeHintergrundfarbe"></a><br>Legend, background color | Specifies the background color of the legend. To create no background color, specify<br>none here |  |
| <a id="Stil_LegendeUrandungsfarbe"></a><br>Legend, border color | Specifies the border color of the legend. To create no border color, specify<br>none |  |
| <a id="Stil_AchsenbezeichnungAnzeigen"></a><br>Show axis label | Specifies whether the axis labels are displayed. | Yes |
| <a id="Stil_AchsenbezeichnungSchriftgroesse"></a><br>Axis label, font size |  |  |
| <a id="Stil_AchsenbezeichnungSchriftart"></a><br>Axis label, font style |  |  |
| <a id="Stil_AchsenbezeichnungSchriftstil"></a><br>Axis designation, font style |  |  |
| <a id="Stil_AchsenbezeichnungTextfarbe"></a><br>Axis designation, text color |  |  |
| <a id="Stil_AchsenmarkierungslinienAnzeigen"></a><br>Display axis marker lines | Specifies whether the axis marker lines (in the XY, Area and Bar chart types) are displayed. | Yes |
| <a id="Stil_AchsenmarkierungenSchriftgroesse"></a><br>Axis markers, font size |  |  |
| <a id="Stil_AchsenmarkierungenSchriftart"></a><br>Axis markers, font |  |  |
| <a id="Stil_AchsenmarkierungenSchriftstil"></a><br>Axis markers, font style |  |  |
| <a id="Stil_AchsenmarkierungenTextfarbe"></a><br>Axis markers, text color |  |  |
| <a id="Stil_XAchenmarkierungenDrehung"></a><br>X-axis markers, rotation | Specifies the angle at which the X-axis markers are rotated in the XY, Area and Bar chart types. The specification is made in °. This style property can be used to prevent overlapping of long axis markers. | 0 |
| <a id="Stil_AchsenLinienfarbe"></a><br>Axis, line color | Specifies the line color of the axes. |  |
| <a id="Stil_AlleAchsenwerteAnzeigen"></a><br>Display all axis values | Specifies whether all data values should have a corresponding marker on the axes. Otherwise, the marks are generated automatically so that the scale is visible. Possible values are<br>None, X-axis, Y-axis or Both | X-axis |
| <a id="Stil_Ringstaerke"></a><br>Ring thickness (1-100) | Specifies the thickness of the ring for diagrams of type Ring. The value is given as a percentage of the radius. At the value 0 the ring is not visible, at 100 the ring corresponds to a full circle or a pie chart. |  |

<a id="section_hd1_2fp_3wb"></a>

### Input fields in PDF

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Ausrichtung_Eingabefeld"></a><br>Alignment (Align) | Specifies the alignment of the text in the text field.<br>Justified<br>left-aligned | left-aligned |
| Check style (CheckType) | Specifies which Check style the input field uses in the rendered PDF. This style setting has no effect in the user editor.<br>Possible values are:<br>- Check<br>- Circle<br>- Cross<br>- Diamond<br>- Square<br>- Star | Check |
| <a id="Stil_Kammfeld"></a><br>Comb field (Comb) | Determines whether an input field is displayed as a comb field. Comb fields are divided by vertical lines into chambers, into each of which a single character can be entered. Other requirements for a field to be displayed as a comb field: The *Comb Field* and *Maximum Length* style properties are set.<br>Possible values are: None (normal input field), Comb (comb field lines), Underlined (only the lower comb field line is printed). The comb field properties for zone, start and end line height and thickness are ignored. This option can be used to display input fields with a line underneath.) | None |
| <a id="Stil_Pflichtfeld"></a><br>Mandatory field (Required) | Specifies whether an input field must be filled in. Possible values:<br>Yes<br>No. | Yes |
| <a id="Stil_MaximaleLaenge"></a><br>Maximum length (MaxLength) | Specifies the maximum number of characters that can be entered into the text field. For comb fields this value is mandatory and specifies the number of chambers. If the comb field flag<br>Comb | -1 |
| <a id="Stil_Zeichenbreite"></a><br>Character width (CharWidth) | Specifies the character width in input fields. Absolute (e.g. 0.4cm) and relative (e.g. 125%) values are possible. The relative value specifies the fraction of the width of the letter<br>M<br>Maximum Length<br>Width<br>Maximum Length<br>Character Width |  |
| <a id="Stil_MehrzeilieMultiline"></a><br>Multiline | Specifies whether the text field may be described as multiline. | No |
| <a id="Stil_TextzeilenBeschraenken"></a><br>Limit text lines (no scrolling) (SuppressScrollbar) | Specifies whether scrolling in the input field is prevented in the PDF. Possible values: *Yes* (Scrolling in the input field is prevented. This allows limiting the number of lines in the PDF, although the PDF format does not know such a limitation.), *No* (Scrolling in the input field is allowed, so any number of lines can be entered).<br>In the TONIC user editor this style property prevents the display of a scroll bar. However, it is possible to enter more text in a field than its size would allow. |  |
| <a id="Stil_Passwort"></a><br>Password | Indicates whether the text field is a password entry field. If a password is entered here in the PDF document, it is not readable, but is replaced by default by one asterisk per character. After typing the password, three asterisks will be displayed in the field. | No |
| <a id="Stil_ProduceValidationInPdf"></a><br>Include validation code in PDF (ProduceValidationInPdf) | Specifies whether the formatting and validation rules defined at the data model node should be applied when filling the input field in the PDF. This will automatically generate scripts for different field events. The details for the different data types can be found below.<br>A [PDF field event](#section_qd1_2fp_3wb) valid at the input field takes precedence over the rules defined at the data model node. This can be used, for example, to ignore a validation rule defined at the data model node (by configuring an empty script for the *PdfOnValidate event*) while using the rule defined at the data model node for formatting the input field*(PdfOnFormat event*).<br>Language dependent formatting rules are evaluated at the time of formatting (when the MFD is created) using the current language at the input field location.<br>**Note.**<br>Two types of scripts are created. Validation or formatting is done either directly by the script or by a call to a built-in Adobe function. This affects the language and format of the error messages that are displayed when a user enters an invalid value. Generated scripts display either the custom error message configured for the data node or a standard error message in the language of the document at the position of the input field. Adobe built-in features have their own messages that are displayed in the language of the Viewer installation.<br>For the following data types, a script is generated in the PDF based on the above settings:<br>- *Text* type:<br>&nbsp;&nbsp;&nbsp;&nbsp;Validation scripts are generated based on the [Allowed Value: Text Length](37-define-data-models.md#C_DMK_ErlaubterWert_Text) and [Allowed Value: Template](37-define-data-models.md#C_DMK_ErlaubterWert_Text) settings. The details can be found in the description of these settings. Other validation types are ignored.<br>&nbsp;&nbsp;&nbsp;&nbsp;Formatting rules are ignored in the PDF.<br>- *Numeric* type:<br>&nbsp;&nbsp;&nbsp;&nbsp;Validation scripts are generated using the [Allowed Value: Integer](37-define-data-models.md#C_DMK_ErlaubterWert_Zahl), [Allowed Value: Floating Point](37-define-data-models.md#C_DMK_ErlaubterWert_Zahl), and [Allowed Value: Template](37-define-data-models.md#C_DMK_ErlaubterWert_Zahl) settings. The details can be found in the description of these settings. Other validation types are ignored.<br>&nbsp;&nbsp;&nbsp;&nbsp;Formatting rules in PDF are supported, see [Format options for the Numeric type](37-define-data-models.md#section_xnc_mgc_zwb).<br>- *Date and time* type:<br>&nbsp;&nbsp;&nbsp;&nbsp;Validation scripts are generated using the [Allowed value: date](37-define-data-models.md#C_DMK_ErlaubterWert_DatumUhrzeit), [Allowed value: time](37-define-data-models.md#C_DMK_ErlaubterWert_DatumUhrzeit), and [Allowed value: template](37-define-data-models.md#C_DMK_ErlaubterWert_DatumUhrzeit) settings. The details can be found in the description of these settings. Other validation types are ignored.<br>&nbsp;&nbsp;&nbsp;&nbsp;Formatting rules in PDF are supported, see [Format options for the type date and time](37-define-data-models.md#section_ync_mgc_zwb).<br>**Note.**<br>Empty values are not validated. For example, it is allowed to leave a field empty even if its text length validation requires more than zero characters. To ensure that a non-blank value must be entered, deselect *Allow blank value* at the data model node. |  |
| <a id="Stil_Kammfeld_Linienfarbe"></a><br>Comb field, line color (CombLineColor). | Specifies the line color of a comb field. | black |
| <a id="Stil_Kammfeld_Anfangslinienhöhe"></a><br>Comb field, first line height (CombFirstLineHeight) | Specifies the initial line height of a comb field. | Character line height |
| <a id="Stil_Kammfeld_Anfangslinienstärke"></a><br>Comb field, first line width (CombFirstLineWidth) | Specifies the initial line width of a comb field. | Character line width |
| <a id="Stil_Kammfeld_Schlusslinienhöhe"></a><br>Comb field, last line height (CombLastLineHeight) | Specifies the final line height of a comb field. | Character line height |
| <a id="Stil_Kammfeld_Schlusslinienstärke"></a><br>Comb field, last line width (CombLastLineWidth) | Specifies the closing line width of a comb field. | Character line thickness |
| <a id="Stil_Kammfeld_Zonen"></a><br>Comb field, zones (positions) (CombZones) | Comma-separated list of ascending integers specifying the positions of the zone separators. For example, specifying 2,5,10 creates zone lines after the second, fifth, and tenth characters. |  |
| <a id="Stil_Kammfeld_Zonenlinienstärke"></a><br>Comb field, zone line width (CombZoneLineWidth) | Specifies the zone line width of a comb field. | Character line width |
| <a id="Stil_Kammfeld_Zonenlinienhöhe"></a><br>Comb field, zone line height (CombZoneLineHeight) | Specifies the zone line height of a comb field. | Character line height |
| <a id="Stil_Kammfeld_Zeichenlinienhöhe"></a><br>Comb field, drawing line height (CombLineHeight) | Specifies the drawing line height of a comb field. | Height of the input field |
| <a id="Stil_Kammfeld_Zeichenlinienstärke"></a><br>Comb field, drawing line width (CombLineWidth) | Specifies the character line width of the comb field. This properties must be set to a positive value for the comb field to be displayed correctly. |  |

<a id="section_id1_2fp_3wb"></a>

### Indents and line spacing

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Ausrichtung"></a><br>Alignment | Defines the alignment of an element. | left-aligned |
| <a id="Stil_EinzugLinks"></a><br>Left Indent (LeftIndent) | Specifies the left indent. | 0cm |
| <a id="Stil_EinzugRechts"></a><br>Indent right (RightIndent) | Specifies the right indent. | 0cm |
| <a id="Stil_EinzugErsteZeile"></a><br>Indent first line (FirstIndent) | Specifies the indent of the first line.<br>If the first line is not to be indented, but the subsequent lines are, then the indentation of the subsequent lines must be specified via *LeftIndent* or *RightIndent* and *FirstIndent* must be given a corresponding negative value. | 0cm |
| <a id="Stil_Zeilenabstand"></a><br>Line spacing (LineSpacing) | Specifies the line spacing. | at least, 0cm |

<a id="section_jd1_2fp_3wb"></a>

### Fields in HTML

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_HTML-Ereignisse"></a><br>HTML events (HTMLEvents) | Any number of HTML events can be defined for a field here. Each HTML event is assigned a<br>name<br>script |  |

<a id="section_kd1_2fp_3wb"></a>

### Fields

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Feldrahmenfarbe"></a><br>Field border color (FieldBorderColor) | Specifies the color of the inline field border. |  |
| <a id="Stil_Feldhintergrundfarbe"></a><br>Field background color (FieldBackgroundColor) | Specifies the background color of the inline field. |  |
| <a id="Stil_FeldtypZielelement"></a><br>Field type (target element) (fieldType) | Specifies the field types for which an InlineFieldStyle should apply. Possible values, whereby multiple entries are possible: Input field (editfield), Combo box (combobox), Editable combobox (editable_combobox), Date field (datefield), Time field (timefield), Date/time field (datetimefield), Checkbox (checkbox) |  |
| <a id="Stil_Verborgen"></a><br>Hidden (Hidden) | Specifies whether an input field should be completely ignored in non-interactive output formats and marked as hidden in a PDF. This properties will be ignored in the editor. |  |
| <a id="Stil_NurLesen"></a><br>ReadOnly | Specifies whether an input field in a PDF is read-only and not editable. This properties is ignored in the editor. |  |
| <a id="Stil_Druckbar"></a><br>Printable | Indicates whether a field in a PDF is marked as printable. |  |
| <a id="Stil_Transparent"></a><br>Transparent | Specifies whether a text field is transparent. A transparent text field produces text, but no background. A field that is displayed as a comb field must be transparent. Otherwise, the comb field is overlaid by the text field. | No |
| Position (Position) | Style property of field identifiers. Specifies whether the field label is printed<br>above<br>below<br>the | Below |
| <a id="Stil_Darstellungsform"></a><br>Shape | Specifies the shape in which the PDF option field group from interactive forms should appear in a non-interactive output format. |  |
| <a id="Stil_FormInInteraktivenFormularen"></a><br>Shape in interactive forms (InteractiveShape). | Specifies the shape in which the PDF option field group radio buttons should appear in an interactive output format. The property affects appearance in TONIC user editor and is used if the document is created via PDF renderer (option<br>Form fields as non-interactive graphics |  |

<a id="section_ld1_2fp_3wb"></a>

### Global PDF form events

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_BeimLaden-PDF"></a><br>On Load (PDF) (PdfOnLoad) | When the document is loaded, an event defined here will be executed. |  |
| <a id="Stil_VorDemSpeichern-PDF"></a><br>Before Save (PDF) (PdfOnBeforeSave) | An event defined here will be executed before saving the document. |  |
| <a id="Stil_NachDemSpeichern-PDF"></a><br>After saving (PDF) (PdfOnAfterSave) | After saving the document an event defined here will be executed. |  |
| <a id="Stil_VorDemSchliessen-PDF"></a><br>Before Close (PDF) (PdfOnBeforeClose) | Before closing the document an event defined here will be executed. |  |
| <a id="Stil_VorDemDrucken-PDF"></a><br>Before Print (PDF) (PdfOnBeforePrint) | Before printing the document an event defined here will be executed. |  |
| <a id="Stil_NachDemDrucken-PDF"></a><br>After printing (PDF) (PdfOnAfterPrint) | After printing the document an event defined here will be executed. |  |

<a id="section_md1_2fp_3wb"></a>

### Background, border and distances

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Hintergrundfarbe"></a><br>Background color (BackgroundColor) | Specifies the background color of an element. |  |
| <a id="Stil_Hintergrund_durch_Abstaende"></a><br>Background through spacing (BackgroundThroughSpacing) | Specifies whether the background color of an element also spans the spacing defined by the element<br>(spacing before<br>spacing after<br>Never<br>Always | Never |
| <a id="Stil_Aussenabstand"></a><br>Margin | Specifies the outer distance to the frame. | left=0cm, top=0cm, right=0cm, bottom=0cm |
| <a id="Stil_Innenabstand"></a><br>Padding (Padding) | Specifies the inner distance to the frame. | left=0cm, top=0cm, right=0cm, bottom=0cm<br>Exception: the cells of a table have the following default values: left=0.3cm, top=0.1cm, right=0.3cm, bottom=0.1cm |
| <a id="Stil_Umrandung"></a><br>Border | Specifies the properties of the four sides of the border of an element.<br>The properties are:<br>- *Color*, *line type*, and *width* of each line<br>The rounding of corners can be specified using the *Radius* property of the respective corner.<br>The properties are:<br>- *Horizontal* and *Vertical*. If the values of these properties are the same, the corner is rounded to a circle. If the values are different, the corner is rounded to an ellipse. | no default<br>Exception: the cells of a table have the following default values for all four sides of the border: line width=0.02cm, line color=black, line type=continuous |
| Top Border at Page Break | Specifies the line to be drawn at the *top* (*after* the page break) if an element falls on a page break.<br>If present, this property is used instead of the *Border* property. This allows the border of an element to be canceled when there is a page break. | line width=0.0cm, line color=white, line type=none |
| Bottom Border at Page Break | Specifies the line to be drawn at the *bottom* (*before* the page break) if an element falls within a page break.<br>If present, this property is used instead of the *Border* property. This allows the border of an element to be removed when there is a page break. | line width=0.0cm, line color=white, line type=none |
| <a id="Stil_Umrandungstexte"></a><br>Border Text Style (BorderTextStyle) | Contains the style properties of the four border texts, which can be configured separately for each page:<br>- Font<br>- Font size<br>- Font style<br>- Color<br>- Background color<br>- Text Orientation<br>- Text Alignment<br>see also [Border Text](#section_dwx_pry_m3c) | Font=SANS, Font size=9000, Color=black, Background color=white, Text Orientation=Automatic, Text Alignment=Automatic |
| <a id="Stil_AbstandDavor"></a><br>Space before (SpaceBefore) | Specifies the space inserted before an element, and via [Neighbour spacing](#Stil_Nachbarabstand) the way to handle two consecutive spaces of two elements.<br>The generation of *Space before* is dynamic, i.e. it is not taken into account during the page break at the beginning of the page or at the first span element of a paragraph.<br>Note that at the span element the *Space before* is positioned horizontally, at the other output elements it is positioned vertically. | 0cm, combine<br>Exception: tables have the default 0.3cm, combine |
| <a id="Stil_AbstandDanach"></a><br>Space After | Specifies the space inserted after an element, and via [Neighbour spacing](#Stil_Nachbarabstand) the way to handle two consecutive spaces of two elements.<br>The generation of *Space After* is dynamic, i.e. it is not taken into account at the page break at the end of the page or at the last span element of a paragraph.<br>Note that at the span element the *Space After* is positioned horizontally, at the other output elements it is positioned vertically. | 0cm, combine<br>Exception: tables have the default 0.3cm, combine |
| <a id="Stil_Nachbarabstand"></a><br>Neighbour spacing (resolution) | Specifies how the total space between two consecutive elements is calculated. The results for all possible combinations can be found in the<br>Combine<br>Overwrite<br>Use smaller<br>Use bigger | Combine |

<a id="section_nd1_2fp_3wb"></a>

### Hyperlink style

| Properties | Description | Preallocation |
| --- | --- | --- |
| <a id="Stil_Unterstreichung-Hyperlink"></a><br>Underline (Hyperlink) (HyperlinkUnderline) | Specifies whether a hyperlink should be underlined in an interactive output format. |  |
| <a id="Stil_Textfarbe-Hyperlink"></a><br>Text color (Hyperlink) (HyperlinkColor) | Specifies the color of a hyperlink in an interactive output format. |  |

<a id="section_od1_2fp_3wb"></a>

### Content flow

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_MitNachfolgerZusammenhalten"></a><br>Keep together with next (KeepWithNext) | Specifies whether an element should be placed on the same page or in the same column as the next element. Can be partially ignored with<br>Relax pagination constraints | No |
| <a id="Stil_MitVorgaengerZusammenhalten"></a><br>Keep together with previous (KeepWithPrevious) | Specifies whether an element should be placed on the same page or in the same column as the previous element. Can be partially ignored with<br>Relax pagination constraints | No |
| <a id="Stil_Zusammenhalten"></a><br>Keep together (KeepTogether) | Specifies whether an element should be printed entirely on one page and a page break should be prohibited within the element. Can be partially ignored with<br>Relax pagination constraints | No |
| <a id="Stil_UmbruchDavor"></a><br>Break before (BreakBefore) | Causes a page or column break before an element.<br>Possible values are:<br>- None<br>- Page break<br>- Page break forced<br>- Column break<br>- Page break, enforce front page<br>- Page break, enforce back page | None |
| <a id="Stil_UmbruchDanach"></a><br>Break after (BreakAfter) | Causes a page or column break before an element.<br>Possible values are:<br>- None<br>- Page break<br>- Page break forced<br>- Column break<br>- Page break, enforce front page<br>- Page break, enforce back page | None |
| <a id="Stil_ZeilenumbruchErlauben"></a><br>Word wrapping allowed (Wrap) | Specifies whether a line break may be produced if the content of a paragraph or span exceeds the end of the line.<br>For spans, the possible values are *Yes* (true), *No* (false) and *No, join with previous* (continue). The latter option means that the span is not wrapped and there is no line break before the span. This can be helpful if spaces in incoming data values cannot be replaced by non-breaking spaces. | Yes |
| <a id="Stil_StilFolgeabsatz"></a><br>Next paragraph style (nextStyle) | This specifies the name of the paragraph style to apply to the next paragraph. The specified style is applied when the user presses the<br>Enter |  |
| <a id="Stil_AbschneidenErlaubt"></a><br>Truncation allowed (Minimum output lines) (AllowVerticalTruncation) | Specifies the number of lines to which a paragraph can be truncated if there is not enough space in the container. Possible values: 0 (paragraph can be removed completely), positive value (minimum number of lines to keep), negative number (property is turned off, paragraph is not truncated).<br>The algorithm that truncates lines proceeds as follows if the number of lines does not fit into a container:<br>- The paragraphs with the most lines that can be truncated in the affected container are determined by *&lt;number of formatted lines&gt; - &lt;minimum output lines&gt;*.<br>- One by one, one line is removed from each of the paragraphs with the most shortenable lines.<br>- The process repeats until the number of lines fits in the container.<br>If the content still does not fit into the container after shortening all possible lines, the standard procedure takes effect. In case of a *static container*, an error is issued. In a *container*, the behavior depends on the [Vertical overflow](#Stil_VertikalerUeberlauf) property.<br>In a container with multiple columns, the property is ignored. The truncation by columns is always done for single containers and does not work for nested containers. For example, if there is a *container*in a *static container*, the property works there only if the *container*has a defined [height](#Stil_Hoehe). |  |
| <a id="Stil_Schreibrichtung"></a><br>Writing direction (Direction) | Specifies whether the text of a *&lt;par&gt;,* *&lt;span&gt;* or table runs from *left to right* or from *right to left*. Default is *Automatic*: the first element with a defined *writing direction* or the first character (Latin or Arabic) decides the writing direction.<br>If the writing direction is set to *Right to Left*, the specifications for left and right indentation, left and right tabs, and left-aligned and right-aligned text are swapped. The left indent property is then displayed as an indent on the right side of the text, for example. | Automatic |

<a id="section_xth_x1r_k3c"></a>

### interactivity

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Lesezeichentyp"></a><br>Bookmark type (Bookmark) | Specifies whether a span in the user editor should be equipped with a bookmark that users can navigate to.<br>Possible values: *None*, *Transparent*, *Highlighted* (bookmarks are highlighted in color in the document. The color depends on the value of *InplaceFieldBackgroundColor* in the file *default.editor.layout.xml*.) |  |

<a id="section_pd1_2fp_3wb"></a>

### Marker

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_InhaltInMerkerAuseben"></a><br>Include content in marker (marker name) | Specifies a marker name that can be referenced. |  |

<a id="section_ccw_kft_hvb"></a>

### Numbering

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Nummerierungsebenen"></a><br>Numbering levels (Levels) | Defines the numbering style of all numbering levels for paragraphs referencing numbering. |  |
| Numbering level (Level) | Defines the numbering style for a numbering level. Possible types of numbering levels are: Text numbering level, image numbering level, symbol numbering level | Text numbering level |
| <a id="Stil_Nummerierungstyp"></a><br>NumberingType (NumberingFormat) | Specifies the numbering format for a text numbering level. Possible values are numbers, letters or asterisks. | Arabic numerals |
| <a id="Stil_Nummerierungsformat"></a><br>Output pattern (%n...) (NumberingPattern) | Specifies the numbering format. The generated counters of a numbering can be referenced according to their level using %n (e.g. %1, %2, ...). For example, to display the first level counter in parentheses, (%1) must be specified.<br>To output leading characters (e.g. leading zeros), the number of leading characters for single-digit numbers is specified between the "%" and the level. In the numbering, %001 thus becomes **002** in the second occurrence and **011** in the eleventh occurrence.<br>The numbering format can be localised for different languages. | by default without prefix and suffix |
| <a id="Stil_NeustartWechselInEbene"></a><br>Restart on change in level (restartValue) | Specifies when to restart the numbering level counter, starting with the value of [startValue](#Stil_Startwert).<br>The default value is -1, which means that the counter restarts when the counter of the previous level is incremented. At **0**, the counter will increase regardless of other levels. It is also possible to enter directly the [level number](#Stil_Ebenennummer) according to which a change is to be made. This must be smaller than the level number of the current level. | -1 |
| <a id="Stil_Startwert"></a><br>Start value (startValue) | Specifies the start value from which the numbering starts. | 1 |
| Image URI (uri) | Specifies a URI that statically refers to a resource that is referenced.<br>The syntax is mtx://&lt;Project&gt;/&lt;Folder&gt;/&lt;File&gt;.&lt;Extension&gt;<br>**Note.**<br>The graphic is not displayed in the style preview. |  |
| Symbol (Symbol) | Specifies the type of symbol for a symbol numbering level. Possible values are bullet, circle, square and arrow. | Bullet |
| <a id="Stil_SeitennummerNummerierungstyp"></a><br>Page number - numbering type (PageCountFormat) | Specifies the<br>Numberingt type | Arabic numerals |
| <a id="Stil_SeitennummerAusgabeformat"></a><br>Page number - output format (PageCountPattern) | Specifies the<br>Output format | without prefix and suffix as standard |
| <a id="Stil_SeitenanzahlNummerierungstyp"></a><br>Page count - numbering type (PageCountFormat) | Specifies the<br>Numbering type | Arabic numerals |
| <a id="Stil_SeitenanzahlAusgabeformat"></a><br>Number of pages - output format (PageCountPattern) | Specifies the<br>Numbering type | without prefix and suffix as standard |
| <a id="Stil_NummerierungsformatFussnote"></a><br>Numbering format (%n...) (PageCountPattern) | Specifies the<br>Output format | without prefix and suffix as standard |
| <a id="Stil_Separator"></a><br>separator (Separator) | Specifies the separator that is placed between the numbering number and the numbering text (or the annotation number and the annotation text in the footnote or endnote).<br>The value is not used for an annotation reference. | Tab |
| <a id="Stil_Tabulator"></a><br>Tab (Tab) | Specifies the tab to be used when a tab is set as separator. |  |
| <a id="Stil_EinzugErsteZeile-Anmerkungen"></a><br>Indent first line (FirstLineIndent) | Specifies an additional indent of the first line. The reference point in the first line is the numbering character. If the indent of the first line is 0 cm, the numbering character is on a vertical line with the beginning of the second line. |  |
| <a id="Stil_Einzug"></a><br>Indent | Specifies the indent of the paragraph with numbering (or the annotation). |  |
| <a id="Stil_Ebenennummer"></a><br>Layer number (number) | Specifies the level number. Level 1 is the top level for numbering. |  |

<a id="section_qd1_2fp_3wb"></a>

### PDF field events

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_BeimVerlassen-PDF"></a><br>On exit (PDF) (PdfOnBlur) | When the field is exited, an event defined here will be executed. |  |
| <a id="Stil_BeimFokussieren-PDF"></a><br>On focus (PDF) (PdfOnFocus) | When the field is focused, an event defined here is executed. |  |
| <a id="Stil_BeimValidieren-PDF"></a><br>When validating (PDF) (PdfOnValidate) | When validating the field, an event defined here will be executed. |  |
| <a id="Stil_BeimDrueckenLinkeMaustaste"></a><br>When pressing left mouse button (PDF) (PdfOnMousePressed) | When the left mouse button is pressed, an event defined here is executed. |  |
| <a id="Stil_BeimLoslassenLinkeMaustaste"></a><br>When releasing left mouse button (PDF) (PdfOnMouseReleased) | When the left mouse button is released, an event defined here is executed. |  |
| <a id="Stil_BeimAendern-PDF"></a><br>When modifying (PDF) (PdfOnModify) | When the field is modified, an event defined here is executed. |  |
| <a id="Stil_BeimKlicken-PDF"></a><br>On click (PDF) (PdfOnClick) | When the field is clicked, an event defined here is executed. |  |
| When formatting (PDF) (PdfOnFormat) | When formatting the field an event defined here will be executed. |  |

<a id="section_rd1_2fp_3wb"></a>

### Regions

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Zielregion"></a><br>Target Region (RegionRef) | Specifies the name of the region in the layout into which a container is to be nested. |  |
| <a id="Stil_Region"></a><br>Region (Region) | Specifies the inline definition of a region for a container. This property is mainly used in inline styles to specify absolutely positioned containers which do not need to contain a reference to a predefined region in the layout. |  |

<a id="section_sd1_2fp_3wb"></a>

### Buttons in PDF

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Textfarbe-aktiviert"></a><br>Text color (enabled) (ActiveColor) | Specifies the text color in which the text should appear when the mouse hovers over the button. |  |
| <a id="Stil_Rahmenfarbe-aktiviert"></a><br>Border color (enabled) (ActiveBorderColor) | Specifies the border color that should appear when the mouse moves over the button. |  |
| <a id="Stil_Hintergrundfarbe-aktiviert"></a><br>Background color (enabled) (ActiveBackgroundColor) | Specifies the background color that should appear when the mouse moves over the button. |  |

<a id="section_td1_2fp_3wb"></a>

### Fonts

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Schriftgroesse"></a><br>Base font size (BaseFontSize) | Specifies the reference font size for relative specifications of the formatted/rendered text font size in responsive output formats.<br>In each region, TONIC HTML renderer takes only one base font size. Even if several paragraph parts in the region use different base font sizes. The procedure in the renderer for this works as follows:<br>The first base font size found in the document sets the font size value for the entire HTML document (via *body.tonic {font-size: NNpt;}*), and all relative font sizes refer to this value.<br>If a different base font size is specified within a section or region, it is set for the section or region and overrides the default value on the document (via *.tonic #SECTION-ID {font-size: NNpt}* or *.tonic #SECTION-ID #REGION-NAME {font-size: NNpt}*).<br>Other base font sizes within the same region are ignored. | 12000mpt |
| font size (FontSize) | Specifies the font size of the formatted/rendered text. For responsive output formats: this option also accepts relative specifications. The resulting font size is calculated using the base font size of the style from which the declaring style inherits. |  |
| <a id="Stil_Schriftart"></a><br>Font (FontFamiliy) | Specifies the font family of the formatted/rendered text. | SANS |
| <a id="Stil_Schriftstil"></a><br>Font style (FontStyle) | Specifies the font style to apply to the formatted/rendered text. | 0 |
| <a id="Stil_Textfarbe"></a><br>Text color (TextColor) | Specifies the color in which the text should be printed. |  |
| <a id="Stil_Zeichenhoehe"></a><br>Character height (M/TEXT Classic compatibility) (CharacterHeight) | This style property can be used to switch on the M/TEXT Classic behaviour for calculating the character size/line height (.PAR and .STYLE).<br>Possible values are: *Not set* (none) (The property is switched off.), *Automatic* (auto) (The M/TEXT Classic behaviour is applied. The default character height 12pt is scaled with the ratio of the specified font size to the default font size 10pt), *fixed values* (e.g. 12pt or 0.40cm), *percentage values* (The Classic default character height 12pt is multiplied by the percentage value). |  |

<a id="section_ud1_2fp_3wb"></a>

### Hyphenation and Spell Check

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Silbentrennung"></a><br>Hyphenation | Specifies whether hyphenation should be used in an element or not. |  |
| <a id="Stil_Rechtschreibprüfung"></a><br>Spellchecking (Spell) | Specifies whether or not spell checking should be used in an element. | Yes |
| <a id="Stil_Sprache"></a><br>Language | Specifies the language in which hyphenation and spell checking should be performed. | German |
| <a id="Stil_Dezimaltabulator-Trennzeichen"></a><br>Decimal tab separator (DecimalFormats) | Allows for decimal tabs to define the separators to be used. |  |

<a id="section_vd1_2fp_3wb"></a>

### Columns

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Spaltendefinition"></a><br>Column definition (ColumnsDefinition) | Allows you to define settings related to a column, such as width, spacing and separator, separately for each column. |  |

<a id="section_wd1_2fp_3wb"></a>

### Style references

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_Name"></a><br>Name (name) | Name of the style by which the style can be referenced. |  |
| <a id="Stil_Titel"></a><br>title (title) | Localizable title of the style which will be displayed in the user editor. |  |
| <a id="Stil_Basisstil"></a><br>Parent style (parentName) | Another style of the same type is referenced here. The style properties of the base style are taken over unless they are additionally overwritten. |  |
| <a id="Stil_Stil-im-Editor-verbergen"></a><br>Hide style in editor (hideInEditor) | Specifies whether the style should not be displayed in the user editor. | No |
| <a id="Stil_ID-Zielelement"></a><br>ID (target element) | Specifies an ID for whose associated element the style will act. For example, a StaticContainerStyle can be defined to act only on those static containers that have the corresponding ID set. |  |
| <a id="Stil_Index-Zielelement"></a><br>Index (target element) | Specifies the index of the element for which the style acts. Possible values are<br>odd<br>even. |  |
| <a id="Stil_Standard-Nummerierungsstil"></a><br>Default numbering style name (DefaultNumberingStyleName) | Style property of paragraphs.<br>Specify a numbering style to be used for the paragraph here. The numbering is applied when the paragraph style is selected/referenced in the user editor or in the *Properties* view in the *Text* tab of the template designer.<br>The value *none* causes any existing numbering in the paragraph to be removed when the paragraph style is selected in the user editor.<br>The style property has no effect if it is applied to a paragraph in another way, e.g. via the *Advanced* tab in the *Properties* view. |  |
| <a id="Stil_Standard-Nummerierungsebene"></a><br>Default numbering level (DefaultNumberingLevel) | Specifies the level number for a paragraph that has defined a standard numbering style. Level 1 is the highest outline level for numbering. |  |
| <a id="Stil_ParStyle"></a><br>ParStyle | Defines a ParStyle within another style that applies to all paragraphs within the scope of the style. |  |
| <a id="Stil_SpanStyle"></a><br>SpanStyle | Defines a SpanStyle within another style that applies to all paragraph parts within the scope of the style. |  |
| <a id="Stil_ImageStyle"></a><br>ImageStyle | Defines an ImageStyle within another style that applies to all graphics in the scope of the style. |  |
| <a id="Stil_NumberingStyle"></a><br>NumberingStyle | Defines a NumberingStyle within another style that applies to all numbering in the scope of the style. |  |
| <a id="Stil_TableStyle"></a><br>TableStyle | Defines a TableStyle within another style that applies to all tables in the scope of the style. |  |
| <a id="Stil_ContainerStyle"></a><br>ContainerStyle | Defines a ContainerStyle within another style that applies to all containers in the scope of the style. |  |
| <a id="Stil_StaticContainerStyle"></a><br>StaticContainerStyle | Defines a StaticContainerStyle within another style that acts for all static containers in the scope of the style. |  |
| <a id="Stil_OptionalContainerStyle"></a><br>OptionalContainerStyle | Defines an OptionalContainerStyle within another style that acts for all optional containers in the scope of the style. |  |
| <a id="Stil_RowStyle"></a><br>RowStyle | Defines a RowStyle within another style that acts for all table rows in the scope of the style. |  |
| <a id="Stil_TableHeaderStyle"></a><br>TableHeaderStyle | Defines a TableHeaderStyle within another style that applies to all table headers within the scope of the style. |  |
| <a id="Stil_TableFooterStyle"></a><br>TableFooterStyle | Defines a TableFooterStyle within another style that applies to all table footers within the scope of the style. |  |
| <a id="Stil_ColumnStyle"></a><br>ColumnStyle | Defines a ColumnStyle within another style that applies to all table columns within the scope of the style. |  |
| <a id="Stil_CellStyle"></a><br>CellStyle | Defines a CellStyle within another style that applies to all table cells within the scope of the style. |  |
| <a id="Stil_SectionStyle"></a><br>SectionStyle | Defines a SectionStyle within another style which applies to all sections in the scope of the style. |  |
| <a id="Stil_PDFFormEventStyle"></a><br>PDFFormEventStyle | Defines a PDFFormEventStyle within another style which applies to all PDF events within the scope of the style. |  |
| <a id="Stil_PDFRadioGroupStyle"></a><br>PDFRadioGroupStyle | Defines a PDFRadioGroupStyle within another style which applies to all PDF option field groups in the scope of the style. |  |
| <a id="Stil_AttachmentSectionStyle"></a><br>AttachmentSectionStyle | Defines an AttachmentSectionStyle within another style which applies to all attachment sections in the scope of the style. |  |
| <a id="Stil_InlineImageStyle"></a><br>InlineImageStyle | Defines an InlineImageStyle within another style that acts for all inline graphics in the scope of the style. |  |
| <a id="Stil_InlineFieldStyle"></a><br>InlineFieldStyle | Defines an InlineFieldStyle within another style that applies to all inline fields within the scope of the style. |  |
| <a id="Stil_ChartStyle"></a><br>ChartStyle | Defines a ChartStyle within another style that applies to all charts within the scope of the style. |  |
| <a id="Stil_NoteStyle"></a><br>NoteStyle | Defines a NoteStyle within another style that applies to all notes within the scope of the style. |  |

<a id="section_xd1_2fp_3wb"></a>

### Tables

| Properties | Description | Default value |
| --- | --- | --- |
| <a id="Stil_Spaltenbreite"></a><br>Column width (ColumnWidth) | Specifies width of a cell or column in a table. Possible values are: absolute, relative and automatic. | automatic |
| Table row index (target element) (rowindex) | Specifies the index of the element to which the style applies. Possible values are<br>odd<br>even<br>odd |  |
| Table area type (target element) (rowtype) | Defines the table area to which the style applies.<br>Selections available:<br>- Table header<br>- Table body<br>- Table footer<br>This allows you to apply a style to a specific area of a table. |  |

<a id="section_yd1_2fp_3wb"></a>

### Text correction

| Properties | Description | Default |
| --- | --- | --- |
| <a id="Stil_AnpassungGrossKleinschreibungFolgeelement"></a><br>Case-sensitive correction of next element (NextCaseCorrection) | If this value is set, the first letter of the following span is converted to upper or lower case.<br>In the user editor and in the Content Hub, only texts that originate from a model are adapted. Free text is not adjusted by this style property. A model that is inserted and then changed at the beginning is considered free text here and is not adjusted.<br>In the template designer in M/Workbench, the adjustment of upper and lower case is also effective in free text. |  |
| <a id="Stil_KeineAnpassungGrossKleinschreibung"></a><br>No case matching (IgnoreCaseCorrection) | Specifies whether a NextCaseCorrection from the previous span should not be executed in the current span. |  |
| <a id="Stil_LeerstellenZusammenfassen"></a><br>Merge blanks (ReduceMultipleBlanks) | Specifies whether multiple consecutive blanks should be output as a single one. |  |

<a id="section_zd1_2fp_3wb"></a>

### Widows and orphans

| Properties | Description | Preset |
| --- | --- | --- |
| <a id="Stil_Waisen"></a><br>Orphans | Specifies the minimum number of elements of an object (e.g. lines of a paragraph) that must be before an automatic page break. If there are less elements than specified, the whole object will be moved behind the page break. | 2 |
| <a id="Stil_Witwen"></a><br>Widows | Specifies the minimum number of elements of an object (e.g. lines of a paragraph) that must be on the new page after an automatic page break. If fewer elements than specified are found together, the entire object is moved behind the page break.<br>**Limitations:.**<br>If the *widows* property is used in a spanning cell (*rowSpan* &gt; 1) that is split across a page break, this may result in an incorrect table layout (see limitations in [Row span](#Eigenschaft_Zeilenzusammenfassung)).<br>In some rare cases, the table layout can be corrected by slightly adjusting the table's position. | 2 |

[Text Administration chapter index](README.md)
