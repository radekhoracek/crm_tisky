<a id="chapter_wn1_hyp_w5b"></a>

# Define data models

Data models are defined in M/Workbench with a designer. The structure, names, data types, formatting or validation instructions and other specifications for the data model are made. All settings made in the data model have an effect at runtime for all data that is stored/transported in the data model.

Since the data model in M/TEXT is filled using a flexible data mapping, the structure and names of the data fields can be aligned with the text application and do not have to match the structures of the subsequent data sources (XML data streams from specialist systems, etc.).

For general information on the use of data models in the text system and the interaction of data, data mapping, data model and document template, see [Integrate data](10-integrate-data.md#chapter_cs4_wcf_4vb).

<a id="section_mkg_nlz_1r"></a>

## Define nodes of the data model

In the data model editor, a number of agreements can be made for the individual nodes. These are made on separate tabs in the *Details* area and in the *Calculated* Value area:

- **General**
- **Format**
- **Validation**
- **Calculated value**

<a id="section_nkg_nlz_1r"></a>

### General node definition

| Details about data model nodes in the General tab |  |
| --- | --- |
| Type | Depending on the type of the node, different details can be defined. A distinction is made between the following four types:<br>Detailed, type-specific agreements can be made for all types via the **Format** tab, and you can define value lists via the **Validation** tab. |
| Subtype | Here a subtype can be selected, which is defined in the file *data-node-subtypes.conf.xml*. The specific definitions of the subtype are adopted for the data model node. It is only possible to select a subtype that matches the *type*. |
| Multiple | In the **Details** area, you can use a checkbox to determine whether an element in the model, template, etc. can be used multiple times.<br>**Note.**<br>Elements that can be used multiple times are marked with an asterisk in the data model editor (e.g. ). |
| Searchable metadatum | The **Searchable metadata** checkbox marks the node so that it is created as a searchable metadata in the database in the containing document. This means that the document can be found via a metadata query. For performance reasons, data model nodes are only made available as searchable metadata if they are defined in the *RootPart*, i.e. at the top level of the template/document.<br>**Please note.**<br>Marking a node as "searchable" affects its performance at runtime. Therefore, mark only those nodes as searchable that are also needed to search for documents. |
| Hidden | If the *Hidden*attribute is checked when defining a data model node, the node will not be displayed in the *Insert Variable* dialog of the M/TEXT TONIC editor.<br>If the root node of a data model is marked as *Hidden*, all nodes of the data model in this dialog are hidden. This setting can be changed for selected child nodes, which will display the attribute for the root node as follows: .<br>**Prerequisite.**<br>The *Hidden* attribute is not available for referenced nodes. |
| Deprecated | A value in this field marks a data model node as *deprecated* and gives the template creator a hint to avoid using the data model node. The string specified here also describes the reason for the flag and is displayed in the *Metadata* tab of the model or template designer (e.g. "This data model node is deprecated. Use data model node XY instead.").<br>Deprecated marking of data model nodes has the following effects:<br>- References to a data model that contains a node with a deprecated mark are displayed in the template or model code. The type of marking (None, Warning, Error) can be specified under *Window - User defaults - M/TEXT - Source editor - Markings*. With the default setting, a warning is issued.<br>- By default, errors or warnings resulting from deprecated markers are not displayed in templates and models that themselves have a deprecated marker. This default can be changed under *Window - Preferences - M/TEXT - Source Editor - Markers* by checking the *Check resources with deprecated markers for referenced resources with de*precated markers checkbox.<br>- Data models with deprecated markers can be searched in the workspace. To do this, use the shortcut &lt; Ctrl + H &gt; and select DEPRECATION as the *metadatum* under *M/TEXT - Search* by *Metadata* and compare it by the operation *greater than* with a space (in the *Value* field).<br>- The defined deprecated markers of data models can be read via the Java API (interface de.kwsoft.mtext.api.databinding.DataModelNode). The documentation for this is available as javadoc in the directory *API/mtext-api/javadoc* or on kwconnect.<br>**Please note.**<br>For calculated nodes that refer to data model or metadata nodes with deprecated marker in the JavaScript code, the display of the latter is limited. |
| Description | This description is displayed ...<br>- when you move the mouse over the data field in the data entry area in the user editor. |

<a id="section_okg_nlz_1r"></a>

### Format of the nodes

Basically, the **Format** tab is used to adapt the input format from the data source to the format that is to be stored in the data model as well as an output formatting instruction. Which options are available here concretely, depends on the **type** selected under **General**.

In the following, the options that apply to all **types** will be explained first. Then the options that apply specifically to the individual types are explained.

| Details on nodes for all types in the *Format* tab |  |
| --- | --- |
| Copy from data type subtype | This option appears only if a<br>subtype<br>General<br>Format |
| **Input format** |  |
| Use script | In the input format script, the input value (referenceable via *$inputvalue*) supplied by datamapping can be reshaped/decomposed/parsed before being stored in the data model node. This script is used when assigning values to the node via the defined mapping (once), it is NOT executed on data inputs via the data area in the user editor. As return value the script must return the value to be stored in the data model as last instruction.<br>**Note.**<br>Unlike virtual nodes, there is no access to context within the JavaScript code, only the *$inputvalue* element is available as the original input string. |
| **Output format** |  |
| Name | Multiple named output formats can be created. The output format name can then be assigned to a data element in order to use the corresponding output format.<br>```xml<br><Par><br>&nbsp;&nbsp;<Span><br>&nbsp;&nbsp;&nbsp;&nbsp;<Data outputFormatName="year">$Data.datetime</Data><br>&nbsp;&nbsp;</Span><br></Par><br>```<br>This can be done via *Properties - Advanced - Output format name* or via JavaScript using the `toString(“<outputFormatName>”)` method. |
| Use script | To format the output of a data model node when printing, a JavaScript function can be used to output a string value. The output script has access to all the values of the context, in particular the value of the data node itself to be formatted, which can be retrieved using the usual *$ syntax*. Unlike the input format script, the output format script is also executed when the user makes an input in the data model node in the data input area of the user editor.<br>The script must return the value to be output as the last statement. |
| **Dialog input format** |  |
| Use default dialog input format | When a user enters data into a data field in the M/TEXT TONIC User Editor, the input must conform to the input format by default.<br>The format in which the user can fill in the data field is configurable. For this purpose, the check box must be deactivated. The dialog input format is described in the following sections depending on the data type. For the type *Text* this selection is not available. Here the text is taken over exactly as the user enters it.<br>**Note.**<br>The input language is the document language by default, but it can be changed to the user language for M/TEXT TONIC using the *UIContributionLanguage* element in the *default.editor.layout.xml* file. |
| <a id="entry_Steuerzeichenbehandlung"></a><br>Use M/TEXT control character handling from global settings<br>- Interpret the following characters as M/TEXT control characters | **Prerequisite.**<br>This setting only applies to M/TEXT TONIC if the *Interpret selected M/TEXT control characters (^_;&lt;Axx&gt;) also in data for M/TEXT TONIC documents* property is also set in the mtext.conf.xml file. Otherwise, classic control characters from incoming data are output as characters and not interpreted (see manual 'MWorkbench'). If the option is activated in the mtext.conf.xml file, the following applies:<br>Here you can use the checkboxes to define which characters are processed as M/TEXT control characters for the individual data model nodes, e.g. which are output as protected spaces and not as characters (^).<br>The option *Use M/TEXT control character handling from global settings* interprets the characters specified in the global options in mtext.conf.xml as control characters. All others are output as characters.<br>**Note.**<br>Classic control characters supported in M/TEXT TONIC are the protected space (^), the soft separator (_), the tab (;) and Unicode characters in the &lt;aXXXX&gt; notation.<br>The other Classic control characters have no meaning in TONIC (# - model character, . - command, ' - string) or have no corresponding TONIC control character ( &lt; - typography, _ at the beginning of a word to prevent hyphenation). These characters are not interpreted as control characters in M/TEXT TONIC.<br>**Note.**<br>Control characters in data that are generally supported in TONIC are the protected space (U+00A0), the soft line break (U+000A;), the tabulator (U+0009;) and Unicode characters (U+XXXX). Pay attention to the correct representation: XML notation (&#xXXXX;) in the transferred values of the data and escape sequences (\\uXXXX) in data model scripts. |
| **Example** |  |
| Input format | Value as taken from the data source. |
| Output format | Value as it is transformed (e.g. with agreed prefix and suffix) from the input format and output in the mapping result and following formatting in the document. |
| Dialog input format | Value as it can be entered into a data input field in the TONIC user editor. This specification is made only if the dialog input format differs from the input format. |

<a id="section_wnc_mgc_zwb"></a>

#### Format options for type Text

| More details about node type *Text* in tab *Format* |  |
| --- | --- |
| Prefix | This character or characters will be prefixed to the data model node value in the mapping result and in the formatting of the document. |
| Suffix | This character or these characters are placed after the data model node value in the mapping result and in the formatting of the document. |

<a id="section_xnc_mgc_zwb"></a>

#### Format options for the Numeric type

If the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property is set on an input field in the template, the formatting rules defined here will be applied as formatting rules on a generated PDF input field. The formatting rules in the PDF are mapped using Adobe's built-in *AFNumber_Format* and *AFNumber_Keystroke* functions, which are associated with the *PdfOnFormat* and *PdfOnModify*events. The following is supported:

- As decimal separator: Comma or Dot. In the case that the data node uses a decimal separator other than these two, no formatting is assigned.
- Thousands separator: comma, period, apostrophe or none.
- Indication of the number of decimal places
- Currency symbol before or after the number, optionally separated by a space character
- Leading zeros are not supported and will be ignored in PDF fields.

| More details about node type *Numeric* in the *Format* tab |  |
| --- | --- |
| **Input format** |  |
| Decimal separator / Thousands separator | In these input fields you define how the string of the node value from the data source should be interpreted. |
| **Output format** |  |
| Format as: | Numeric nodes can be interpreted as a number or as currency:<br>If you select the *Currency* format here, the *Currency symbol* and *Currency format* fields are also available. |
| Use current territory settings | The locale settings are based on the document or paragraph language and the format is based on the conditions of the corresponding countries. If the result is tested in M/Workbench using the mapping result, the territory settings are based on the language selection of the M/Workbench interface.<br>You can specify locale settings that differ from the default by creating a configuration file for the relevant language version using the *TONIC Locale Formate Configuration* wizard (see [Language-specific formatting of numbers and dates](10-integrate-data.md#section_fsb_c1y_c3c)). In the configuration file for the respective language, you can also check the current configuration (the default settings and any customizations).<br>If you want to adjust the default settings, click the checkbox in front of this option. Thereupon you can change the following arrangements:<br>- **Decimal separ**ator: character for separating the decimal place.<br>- **Thousands separ**ator: characters to separate the thousands digit<br>- **Currency symbol**: e.g. €<br>- **Currency format**: e.g. €1.50 |
| Decimal places | Number of digits after the decimal point |
| Leading zeros | Number of zeros before the number |
| Prefix/Suffix | For all numeric values of type *number* or *currency* you can additionally define a prefix and/or suffix.<br>**Example.**<br>10 % |
| **Dialog input format** |  |
| Use standard dialog input format | If this checkbox is activated, a numeric value is interpreted according to the input format. Variants of a number with and without a thousand separator are allowed. Currencies cannot be specified by the user.<br>If the *Use standard dialog input format*check box is cleared, a specific format can be specified for the user's input. Also in this case, variants of a number with and without thousands separator are allowed and currencies cannot be specified by the user. |

<a id="section_ync_mgc_zwb"></a>

#### Format options for the type date and time

If the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf)style property is set on an input field in the template, the formatting rules defined here will be applied as formatting rules on a generated PDF input field. The scripts call the Adobe built-in functions *AFDate_FormatEx/AFDate_KeystrokeEx* for date and date+time patterns or *AFTime_FormatEx/AFTime_Keystroke* for time format patterns.

**Note.**

For PDF forms it is recommended to keep the date and time format as simple as possible. Do not use formats which require a month or weekday name to be entered (e.g. "d MMMM yyyy" which must be entered as December 1, 2026). In a PDF viewer, month names in such formats are not adapted to the language of the document, but must be entered in the viewer's installation language. This is especially confusing if a default value of a field in the document language has already been created in M/TEXT TONIC. For example, the user sees the value *December 1, 2026* in a German PDF document, but must enter *December* if his viewer installation is English.

| More details about *Date & Time* node type in *Format* tab |  |
| --- | --- |
| **Input format** |  |
| Date format | In this input field you define how the date string of the node value from the data source should be interpreted.<br>**Note.**<br>It is also possible to define the input format without separators and to insert separators via the output format.<br>**Example:**<br>The date format for the **input** is *ddMMyyy*, the date format for the **output**is *dd.MM.yyyy.* If the user now enters *31102026*, the output date will be *10/31/2026*. |
| **Output format** |  |
| Use current territory settings | The territory settings are based on the document or paragraph language and the format is based on the conditions of the corresponding countries. If the result is tested in M/Workbench via the mapping result, the territory settings are based on the language selection of the M/Workbench interface.<br>Since there are different formats for date and time even within a 'territory' in each case, you can make the following selections:<br>- **Date style**:<br>- **Date/Time**:<br>You can specify locale settings that differ from the default by creating a configuration file for the relevant language version using the *TONIC Locale Format Configuration* wizard (see [Language-specific formatting of numbers and dates](10-integrate-data.md#section_fsb_c1y_c3c)). In the configuration file for the respective language, you can also check the current configuration (the default settings and any customizations).<br>If you uncheck the checkbox of the area settings, you can manually enter the desired date format for the output. |
| **Dialog input format** |  |
| Use default dialog input format | If the checkbox is enabled, an entered value will be interpreted according to the short variant of the input format if the user does not use the date selection in the form of a calendar.<br>If the *Use standard dialog*input format check box is unchecked, a specific format can be specified for the user's input. |

**Cross reference.**

The syntax for date format input must conform to the specifications in the java class *java.text.SimpleDateFormat*.

<a id="section_znc_mgc_zwb"></a>

#### Format options for Boolean type

| More details about node type *Boolean*in the tab *Format* |  |
| --- | --- |
| **Input format** |  |
| TRUE value/FALSE value | The value of these data fields is set as TRUE value or FALSE value.<br>**Example.**<br>true or false |
| **Output format** |  |
| TRUE value/FALSE value | The TRUE value of the input format is converted to the value specified here during output. The same applies to the FALSE value. |
| **Dialog input format** |  |
| Use standard dialog input format | By default, a check box is displayed in the user editor for boolean values, so the dialog input format has no effect. However, if an input field is configured for the value, the input **true** will be interpreted as TRUE. Any other input will result in the value FALSE.<br>If the *Use default dialog input format*checkbox is disabled, a specific format can be specified for the user's input. |

<a id="section_pkg_nlz_1r"></a>

### Node validation

The validation statement in the data node definition allows to store user-defined rules and error messages for data model nodes.

**Localization of nodes.**

In the validation section, nodes can be localized so that they are displayed and used at runtime in a form corresponding to the document language/user language. For the following options a localization can be done via  a localization can be made for the following options:

- Name
- Error message
- Values and description (for an allowed **value value list**)
- Regular expression (for an allowed value **template**)

**Warning.**

For all values/descriptions/templates that are localized, both the display and the evaluation for control structures refer to the **localized** form for the set language.

**Template for an e-mail address:.**

| Node details in the *Validation* tab. |  |
| --- | --- |
| Copy from data type subtype | This option appears only if a<br>subtype<br>General<br>Validation |
| <a id="DMK_Dialogfeld"></a><br>Dialog box | The node can be assigned to a dialog box already during definition. If the node is displayed for editing in the data input area of the user editor, then the dialog box defined here is used.<br>The following are available for selection:<br>- For the types *Text* and *Numeric*: Input field, Combination field, Option field.<br>- For the type *Date and Time*: input field, date field, date/time field, time field<br>- For the *Boolean* type: check box<br>**Note.**<br>Please note that the *Date/Time field* value is currently only implemented in M/TEXT TONIC. In M/TEXT Classic the field is represented as a pure date field. |
| Label | Localizable field label for display in the user editor.<br>The name of the node is suggested as default. |
| Error message | At runtime an internal check is made whether the format of the field value corresponds to the allowed value. If this is not the case, a corresponding message is displayed.<br>If desired, this message can be edited.<br>**Example.**<br>**Prerequisite.**<br>For the default value **Any text** no error message is suggested. |
| Use script | If this setting is active, self-created validation rules from JavaScript expressions can be used. The script must throw a *validationError*if the validation detects an error.<br>```<br>validationError(<Here it is possible to define,<br>for which node the validation error is displayed.<br>It does not have to be the current one.> , "Error message");<br>```<br>**Note.**<br>This works only in M/TEXT TONIC. |
| Allowed value - General notes | The Allowed Values depend on the node type as declared in **General**.<br>Basically, the way the Allowed Values work is that at runtime, the system checks whether the data source values match the specifications you define here via the Allowed Values. User input in the User Editor is also checked against the Allowed Value.<br>**Note.**<br>If the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property is set on an input field in the template, in some cases the Allowed Value defined here will be applied to a generated PDF input field as a validation rule. See the following lines for details.<br>**Example.**<br>If you have set the text length for a text node to "is less than 5", you will receive an error message at runtime if the value is ≥ 5 characters. |
| <a id="C_DMK_ErlaubterWert_Text"></a><br>Allowed value for node type text | By default, the value format **Arbitrary**text is set for the *Text*node type, for which no check is performed at runtime.<br>In addition, you can set the following **Allowed values** for the *Text* node type:<br>- **Integer**: Here you can choose between the following restrictions:<br>- **Floating point number**: Here you can choose between the following restrictions:<br>- **Date**: Here you can choose between the following restrictions:<br>- **Time**: Here you can choose between the following restrictions:<br>- **Text length**: Here you can define the allowed length for the value of a data node. If the value does not correspond to the definition agreed here, you will receive an error message. Here you can choose between the following restrictions:<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on text length validation for input fields in the PDF using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf)style property. Here: text length validation[(Allowed value: Text length](#C_DMK_ErlaubterWert_Text)) generates a script for the *PdfOnValidate* event that validates the specified text length condition.<br>- **Value List**: Here you can define and arrange a list of allowed values.<br>&nbsp;&nbsp;&nbsp;&nbsp;If you use the data model node to display it in the TONIC user editor in the data input area (as a combo box or radio button), the interface will display the *description* of the values from the value list, not the *value*.<br>&nbsp;&nbsp;&nbsp;&nbsp;In contrast, the localized *value* is output if the data model node in the Data DOM element is included in the text of the template.<br>&nbsp;&nbsp;&nbsp;&nbsp;Attention with control structures (e.g. visibleIf conditions): If you reference a data model node with value list there, the localized value is also relevant there. Therefore, for this use case it usually makes sense not to localize the value.<br>&nbsp;&nbsp;&nbsp;&nbsp;Either the *value* or the *description* of the value is used for the display in the interactive document and the print output. The distinction depends on the option *Use value description for comboboxes* in the destination definition.<br>- **Template**: A template for a string, such as an e-mail address: \[a-zA-Z\[_\\-\\.\]\]+@+\[a-zA-Z\[_\\-\\.\]\]+\\.+\[a-zA-Z\]+$.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Cross reference.**<br>&nbsp;&nbsp;&nbsp;&nbsp;For more information on building regular expressions for templates, see `https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/regex/Pattern.html`.<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on validation for input fields in the PDF against the template using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property. Pattern validation either generates a script which matches the entered value with a regular expression, or, if the pattern is simple enough, calls the built-in Adobe function *AFSpecial_KeystrokeEx()*, which is used if the pattern's regular expression consists only of \\d (digit), \\w (alphanumeric character), . (any character), ^ (start of string), $ (end of string), - (minus), / (slash), , (comma), : (colon), (space). It is used, for example, when checking telephone numbers, insurance numbers and the like. The advantage of this feature is that if the PDF user needs a value in the form 000-000-000, for example, he does not have to enter the padding characters (-) in Acrobat Viewer. A value entered as 123456789 is automatically converted to 123-456-789 based on the validation pattern.<br>- **Value list of data model nodes**: This value can be used to assign a dynamic list of allowed values to a data model node. The list then results at runtime in each case from the validation of the referenced node. |
| <a id="C_DMK_ErlaubterWert_Zahl"></a><br>Allowed value for node type Numeric | The allowed values depend on the node type as specified under **General**. By default, the value format **Any number** is set for the node type *Numeric*, for which no validation is performed at runtime.<br>In addition, you can define the following **Allowed values** for the *Numeric* node type:<br>- **Integer**: Here you can choose between the following restrictions:<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on range validation*(greater than*, *less than*, *between*, etc.) for input fields in the PDF using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property.<br>- **Float**: Here you can choose between the following constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on range validation*(greater than*, *less than*, *between*, etc.) for input fields in the PDF using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property.<br>- **Value List**: Here you can define and sort concrete numeric values for a list of allowed values:<br>- **Template**: a template for a sequence of numbers.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Cross reference.**<br>&nbsp;&nbsp;&nbsp;&nbsp;For more information on building regular expressions for templates, see `https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/regex/Pattern.html`.<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on validation for input fields in the PDF based on the template using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property. For details on the validation script generated by this, see [Allowed value: text length](#C_DMK_ErlaubterWert_Text).<br>- **Value list of data model nodes**: This value can be used to assign a dynamic list of allowed values to a data model node or a metadata node. The list then results at runtime in each case from the validation of the referenced node. |
| <a id="C_DMK_ErlaubterWert_DatumUhrzeit"></a><br>Allowed value for node type Date & Time | The allowed values depend on the node type as defined under **General**. By default, the value format **Arbitrary date** *and time* is set for the node type Date and time, for which no check is performed at runtime.<br>In addition, you can define the following **permitted values**for the Date and *time* node type:<br>- **Date**: Here you can select a date format, which refers to a concrete date value and can be restricted by the following options:<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on range validation*(greater than*, *less than*, *between*, etc.) for input fields in the PDF using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property. Attention: If one of the limits is *current date*, the script will contain a concrete current date: the date of formatting or submitting to OMS.<br>- **Time**: Here you can select a time format, which refers to a concrete time and can be limited by the following options:<br>&nbsp;&nbsp;&nbsp;&nbsp;You can turn on range validation*(greater* than, *less than*, *between*, etc.) for input fields in the PDF using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property. Note: If one of the limits is *current time*, the script will contain a concrete current time that was generated when formatting the document.<br>- **Template**: A template for a sequence of numbers.<br>&nbsp;&nbsp;&nbsp;&nbsp;Validation for input fields in the PDF based on the template can be turned on using the [ProduceValidationInPdf](36-reference.md#Stil_ProduceValidationInPdf) style property. For details on the validation script generated by this, see [Allowed value: text length](#C_DMK_ErlaubterWert_Text).<br>- **Value list of data model nodes**: This value can be used to assign a dynamic list of allowed values to a data model node or a metadata node. The list then results at runtime in each case from the validation of the referenced node. |
| Allowed value for node type Boolean value | The Allowed Values depend on the node type as specified under **General**. By default, the value format for the node type *Boolean* is **Arbitrary Boolean Value**, for which no validation is performed at runtime.<br>**Value list of data model nodes**: This value can be used to assign a dynamic list of allowed values to a data model node or a metadata node. The list then results at runtime in each case from the validation of the referenced node. |
| Allow empty value | This checkbox can be used to specify that no value needs to be set, i.e. that no error message is output if the field is not supplied with a value at runtime. |

<a id="DM_SkriptVerwenden"></a>

[Text Administration chapter index](README.md)
