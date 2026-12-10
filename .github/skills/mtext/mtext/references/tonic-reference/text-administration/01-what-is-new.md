<a id="chapter_rjw_zgy_5vb"></a>

# What is new?

**Please note.**

Our products are continuously improved and developed. All new features, compatibility notes, improvements and corrections are documented in the corresponding **ReleaseNotes**.

A selection of the most noteworthy changes in M/TEXT TONIC is listed below.

<a id="section_sjw_zgy_5vb"></a>

## New features

**Automatic translation**

- You can now have document content and UI elements automatically translated for the M/TEXT TONIC user editor if an AI service has been connected to M/TEXT. You can find examples of translations in [Multilingual design of document contents with AI translation service](26-multilingualism.md#section_uhl_ywb_f3c) and [Design multilingual user guidance with AI translation service](26-multilingualism.md#section_vp5_fsw_23c).

    To set up the AI translation service, INI entries must be filled in the \[TONIC|TranslationService\] section (see manual 'SerieM_Ini'). You need an appropriate license from a translation service.

**Guide and Data input area**

- A new property, *Collapse*, has been introduced in the input area for guide entries and field groups. The property is a JavaScript expression that controls whether the element should be collapsed or expanded. It is evaluated when the document is opened and after document data is changed, allowing elements to be collapsed/expanded depending on the data situation (see property [Collapse](36-reference.md#Eigenschaft_Zuklappen)).

**Editor configuration**

- You can now create bookmarks in the document, which are available in the user editor. Bookmarks can be accessed in the user editor using a keyboard shortcut (see [Bookmark type](36-reference.md#Stil_Lesezeichentyp)).
- The Settings section of the file *default.editor.layout.xml* now includes a new option called *ShowModelFrameAlways*. This controls whether block frames should be displayed for blocks that cannot be moved or deleted. This display includes the block names and enables users to provide the text editors with feedback regarding the respective block, for example in the case of text errors within the block (see [ShowModelFrameAlways](17-editor-configuration.md#ShowModelFrameAlways)).
- The options for entering free text in the user editor have been improved. You can now specify whether the content of an element linked to a content link should be selected in its entirety when the link is clicked. This simplifies scenarios where placeholder text is intended to appear in the document (e.g., *\[Enter free text here\]*). If the Select content on call-up property is set, the content is selected as soon as the content link is clicked. The user can enter the free text directly without having to select and delete the placeholder text.
- The options for entering free text have been improved. You can now specify whether the content of an element that is linked to a content link and jumped to should be selected in its entirety. This facilitates scenarios in which dummy text (e.g., \[Enter free text here\]) is to appear in the document. If the property [Select content on call-up](36-reference.md#Eigenschaft_InhaltBeimAufrufSelektieren) is set, the content is selected as soon as the content link is clicked. The user can enter the free text directly without having to select and delete the dummy text.
- To increase usability for users, a paragraph can be linked directly to a numbering style using the paragraph style property *Default numbering style name* (DefaultNumberingStyleName). Numbering with this numbering style is always applied to the paragraph when the paragraph style is selected in the user editor or in the template designer in the *Text* tab.
- For editable data elements, a (multilingual) text can be displayed as a mouse-over hint.

**Form.io**

- Form.io now searches not only the *//Configuration/formio/js* and *//Configuration/formio/css* directories for JavaScript and CSS files, but also the */formio/js* and */formio/js* subdirectories of the base project and all referenced projects.

**Dictionaries**

- The system now supports users in M/TEXT Content Hub and M/TEXT TONIC Editor by suggesting of words that have been marked as incorrect/unknown by the spell checker for inclusion in the central spelling dictionaries. The suggested words are submitted to an administrator, who decides whether to include them in the extension list for the spell check dictionaries (*mspell.exceptions_&lt;language&gt;.xml*). A new view *Dictionary Enhancement Suggestion* for this is described in the M/Workbench for M/TEXT manual.

**Data**

- The formatting of date, time, currency, and number nodes has changed. It is now based on a standard that is independent of the Java version and can be customized manually. Configuration is performed in the files *DateTimeConstants_&lt;locale&gt;.config* and *NumberConstants_&lt;locale&gt;.config*. These can be generated using the TONIC Locale Configuration Wizard (*File – New – Other – M/TEXT TONIC – TONIC Locale Configuration*). For more information, see [Language-specific formatting of numbers and dates](10-integrate-data.md#section_fsb_c1y_c3c).
- The display of parameter values with the *Lookup parameters in parent scopes if not set* option has changed in the *Data* view and in the data insertion dialog. For "simple" parameters without child elements, their values are now displayed in gray (see also [Supply models with data](10-integrate-data.md#section_vds_zgk_syb)).

**Tables**

- The two new attributes *rowtype* and *rowindex* have been introduced to enhance the possibilities for designing tables. These attributes enable the application of styles based on specific areas of a table, available selections are *Table header*, *Table body*, *Table footer*, or based on the row index, including *odd*, *even*, or a specific row number (see [Tables](36-reference.md#section_xd1_2fp_3wb)).

**Scripting**

- A JavaScript object `$system.CurrentLanguage` is now available in document logic scripts and data model scripts. Its value is the active language of the document. The object has the properties *language*, *country* and *variant*, as well as the methods `toString()` and `valueOf()`, both of which return a string containing the language, country, and variant separated by an underscore.

    For more information on JavaScript functions in M/TEXT, see the online documentation, which you can find at kwconnect or, after successful assembly, in the folder **/target/bin/API/mtextJsDoc**.
- The JavaScript objects `$system.Creation` and `$system.LastModification` are now available. They contain information about document creation (Creation.Timestamp, Creation.UserId) and document modification (LastModification.Timestamp, LastModification.UserId).

**Other**

- When defining barcodes, you can now configure the color for the barcode output in the properties [Color](36-reference.md#Color).
- Within the Border property, it is now possible to define a rounding for each corner using the Radius property (see [Border](36-reference.md#Stil_Umrandung)).
- A new *BorderText* property has been implemented for containers and graphics. It allows you to print text into the border of the element. (see [Border Text](36-reference.md#section_dwx_pry_m3c)).

    Formatting is done using *BorderTextStyle* on the corresponding *ImageStyle* or *ContainerStyle* (see [Border Text Style](36-reference.md#Stil_Umrandungstexte)).
- You can now assign a style to attachments in the *Default.styleCollection* depending on the orientation and size of the actual attachment pages. This allows you to define prepared page layouts, e.g. for portrait or landscape attachments (see [Attachments](36-reference.md#section_ad1_2fp_3wb)).
- A new section property, *DynamicPageNumberStart*, has been introduced. It allows you to set the initial page number to a value computed by a script or data node (see [DynamicPageNumberStart](36-reference.md#Seitennummer_erste_Seite)).
- You can now specify in the [Preselected](36-reference.md#Eigenschaft_Vorausgewaehlt) property of a part in a selection that the preselection should be based on the value of a boolean datamodel node.

[Text Administration chapter index](README.md)
