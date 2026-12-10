<a id="chapter_cs4_wcf_4vb"></a>

# Integrate data

<a id="section_ujg_nlz_1r"></a>

## Overview

Data mapping organizes the integration of data from business applications into M/TEXT documents. Any data is taken from business applications, integrated into the text service via predefined mappings and data models, inserted into documents via modules, document templates or directly and output on freely selectable media.

Since the integration into business applications takes place in the sense of service-oriented architectures, the business application does not receive any knowledge about the internals of the text service. When communicating with the text service, the information exchanged is limited to the underlying data (usually XML data streams), the desired document type, and the desired operation. The knowledge of how the document is created from the data, which templates and text models are used in it, and how these access the data is managed exclusively by the text service and is not transported into the business application.

Today, the provision or transfer of data from the business application to the text service takes place primarily in the form of data streams (XML, JSON and CSV). In terms of decoupling, the business application does not provide the actual data sources (databases). Rather, the required data is offered in a neutral, independent form. This applies to many of the standard business application systems offered on the market as well as to customer-specific in-house developments. Ultimately, the data supplied by Web services also represent XML data streams.

### Sequence of data supply in the document

Within the framework of M/Workbench, the necessary design tools are available for the ingestion and suitable processing of the data.

<a id="section_vjg_nlz_1r"></a>

## The individual components

The following individual components enable comprehensive data mapping:

- Data model
- Mapping
- Embedding in models and document templates
- Instantiation of the template with subject data

Data models and mappings are managed in projects in the workspace.

<a id="section_xjg_nlz_1r"></a>

### The data model

Data models represent an abstract view of the data, independent of the data sources, that defines the structure and fields of a particular set of data. The template integrates any number of data models, representing different aspects, for example. For example, one data model contains the business data, another the shipping data. Both data models are integrated into the template.

A designer is available in M/Workbench for developing the data models.

In the data model, hierarchical models with single assignments (e.g. invoice number), repeat structures (e.g. invoice items) and nesting (e.g. invoice texts per invoice item) can be mapped and processed. The granularity and number of data models can be freely defined.

Data models do not have to be referenced from projects, but can be used in all projects of the workspace.

Data models are used in document templates, text models, etc. At runtime, they are filled with the concrete data from the data source via mappings and stored as a data model instance in the document. Since the data model instance is stored under a unique name, the same data model can be used multiple times in the document (e.g. one data model **address** for customer and supplier).

Multiple or all data models included in a template can get data supply from the same data source by using different mappings.

**Note.**

Since data models can be combined, it is recommended to work with several small models instead of a few large ones because of the greater flexibility.

<a id="section_yjg_nlz_1r"></a>

### The mapping

Mapping maps selected data from the data source to specific data fields in the data model, so that the mapping of the data ensures the independence of the data models from the structure of the data in the data source.

Data sources, mappings and data models can be freely combined.

Two forms of mapping are available, simple mapping and complex mapping. Which variant is used depends on the complexity of the data structure in the data source and the requirements for the mapping rules. The simple mapping is done in M/Workbench using a corresponding editor. The editor also allows more complex mappings to be defined by manually modifying the XPath rules for determining the data model elements. For very complex situations, custom XSL stylesheets can be used. These can be created in M/Workbench with stylesheet editors available on the market and managed in projects just like the simple mappings.

**Cross reference.**

For more information, see [Definition of mappings in detail](#section_wkg_nlz_1r).

<a id="section_zjg_nlz_1r"></a>

#### Parameters for data selection

In addition to the data, the calling application can also provide parameters that can be used in the mappings to select the correct data elements.

Parameters are used to select the data. They are used, for example, when a data source contains several elements of the same type, but only one is to be considered in the current context (e.g., to select from many customer addresses contained in a data source that of the customer currently to be processed).

The mapping parameters are available as variables in the XPath expressions.

**Example.**

Example of a complex XPath expression in a mapping

```
concat($file, /Briefanrede)
```

**Cross reference.**

For more information, see [Further tabs for the definition of a data mapping](#section_dlg_nlz_1r).

<a id="section_akg_nlz_1r"></a>

### Embedding in document templates

Document templates are populated with data using mappings. This data is available via data model instances in the template and can then be used to output document text as well as control in control structures (e.g. *VisibleIf*, *ForEach*).

<a id="section_wjg_nlz_1r"></a>

### Instantiation of the template with business data

Normally, customer data is transferred to the M/TEXT Java API in the form of XML data streams - regardless of the data source in the business application or the WebService from which the data originates.

The Serie M/ system is passed the following data when the template is instantiated:

- XML data stream for data mapping
- document type (name of the template)

In addition, mapping parameters and static data can be passed. In case further data has to be reloaded during document processing on the client, a *data provisioning service* is available for this purpose.

<a id="section_llg_nlz_1r"></a>

### Overview of the files of a finished data mapping

| Example files | Explanation |
| --- | --- |
| Address label.model | Model that uses data models and mappings. |
| Addresssticker.template | Dynamic document template in which the model is used depending on the data structure. |
| Address.datamodel | Data model in which the data source data is mapped to an independent schema (in this case individual addresses) |
| Addresslist.xml | data source |
| Addresslist.datamodel | Data model in which the data source data is mapped to an independent schema (here with reference to the Address data model) |
| Addresslist.mapping | data mapping between the data source and a data model |

**Note.**

*.datasource files* are used in complex use cases where OM-Adapter or access via M/TEXT API must parse the data sources mapped to a template. They give the possibility to store metadata at the data source to control the filling of the data source. For information on creating data sources as external files, see [Define metadata for data sources](32-integration-into-a-superordinate-workflow.md#section_ysn_lwt_rp).

<a id="section_gkg_nlz_1r"></a>

## Definition of data models in detail

Data models are defined in M/Workbench with a designer.

Here, the structure and the fields of a certain group of data are defined. Which structure the data model assumes and what the field names are can be defined freely and completely detached from the structures in the real data sources (XML input data streams).

**Example.**

A data model to hold data of a policyholder should consist of address data and a list of contact data. When defining the data model, the contact element that occurs multiple times is included only once and given the *Multiple* property. When using the data model later, it is possible to iterate over all elements of the contact list.

**Note.**

If the structure of the incoming subject data largely corresponds to the structure of the intended data model, the data model can be generated from a possibly existing XSD file of the subject data structure or a test XML file.

<a id="section_ikg_nlz_1r"></a>

### Structure of a data model

The individual elements of the data model are called **nodes**.

The root node of the data model carries the name of the data model itself. All other nodes and structures are subordinated to it.

**Note.**

The data model nodes can be expanded and collapsed using the corresponding functions in the context menu. Via the symbol  you open a search dialog to search specifically for individual nodes.

The data model can be composed of the following elements:

- Manually created node
- Data models inserted as nodes from referenced projects
- Subtrees from an imported data structure (XML data source)

In detail, the following functions are available:

| Function | Annotations |
| --- | --- |
| Add nodes | Call via PLUS sign or context menu *Add node* or the key &lt;Ins&gt;.<br>**Please note.**<br>Please note when assigning names:<br>1. Many special characters are invalid and will be replaced by an underscore.<br>1. The term "default" is a JavaScript reserved word and should not be used as node name, otherwise the CodeCompletion in the scripts for calculated nodes will not work anymore.<br>Data model nodes can also be inserted via Copy&Paste. However, this is only possible if the data model is not referenced from another project.<br>If you subordinate further elements to a node, the superordinate node is automatically provided with the folder symbol. At the same time, only the detailed information *Multiple*, *Description*, *Calculated subelements* as well as *Deprecated*are available. |
| Inserting different nodes | You can insert different nodes using the arrow next to the plus sign.<br>More information can be found in the following lines. |
| Add reference node | Insert a complete data model from a referenced project.<br>**Please note.**<br>- Nodes inserted in this way cannot be edited at this point, but changes made in the original data model are automatically applied to the current data model. In this way, adjustments can be distributed quickly and clearly across all application areas.<br>- The reference nodes must be saved in order to be inserted. |
| Insert structure from data source | A test XML or an XSD file can be specified here. The structure of the data can be taken over directly into a data model. You can also transfer only part of the data and choose whether you want to include the root node (*Do not include selected root node into data model*). |
| Remove nodes | Individual elements from reference nodes cannot be deleted at this point. |
| Rename nodes |  |
| Paste format | The format settings of a previously copied data node are transferred to a selected other node.<br>**Please note.**<br>The option is only available if the data types match. |
| Extract subtree | You can extract a part of the data model as a new data model and save it in any project.<br>The selected nodes and subnodes of the data model are thus transferred to the new data model. You can add them back to the current data model via *Add reference nodes*, but at the same time the new data model is available for other data models. |
| Open referenced data model | This option opens the data model in the reference project and allows you to edit it. The changes are applied to the current data model as soon as they are saved. |
| Relink reference nodes | Relative data model references of project fragments can be set in M/TEXT TONIC using the Relink **reference nodes** setting.<br>To do this, the project path is deleted from the name of the selected data model resource. (By default, the references are absolute). |
| Move nodes down |  |
| Move nodes up |  |
| Release nodes for multiple use | Nodes in the data structure that may be used multiple times at runtime must have the *Multiple* flag set in the data model (on the right side of the Data Model Designer). This allows them to be assigned values any number of times. |

<a id="section_jkg_nlz_1r"></a>

### Data model symbols

| Symbol | Explanation |
| --- | --- |
|  | Symbol for data model in project explorer |
|  | Symbol for data type editor in project explorer |
|  | Node to which no other elements are subordinated. |
|  | Calculated node (JavaScript). |
|  | Node to which further elements are subordinated. |
|  | Node with child elements from a referenced project. |
|  | Nodes with an attached asterisk can be set multiple times depending on the data source at runtime. |

<a id="section_kkg_nlz_1r"></a>

### Example of a complete data model

In this data model all data fields relevant for a calculation are listed. Some of the data fields originate from referenced data models, several data fields appear more than once, but can be provided with specific values at runtime via corresponding mapping parameters.

<a id="section_et4_wcf_4vb"></a>

### Definition of data model nodes

Data model nodes have a number of specifications, such as a data type, formatting or validation statements. Detailed information about the setting options at data model nodes can be found in [Define nodes of the data model](37-define-data-models.md#section_mkg_nlz_1r).

Data models can additionally contain virtual (i.e. calculated) nodes. These are marked in the data model with a blue dot () in the data model. The values of these nodes can be determined via JavaScript statements by entering the JavaScript code in the *Calculated value* input field. In M/TEXT, in addition to the classic JavaScript objects, there is the JavaScript object *DataNode* for data model nodes.

**Cross reference.**

Detailed information about JavaScript in the context of M/TEXT can be found at [Scripting in M/TEXT TONIC](11-scripting-in-m-text-tonic.md#chapter_izj_v3j_lvb).

<a id="section_fsb_c1y_c3c"></a>

### Language-specific formatting of numbers and dates

Date, time, number, and currency values should be formatted differently in different languages and regions. To achieve this, data model nodes can be marked with the *Use current regional settings* property. When formatting such a data model node in the document, the default settings for the current document language are loaded first. Additionally, it is possible to configure the language-specific format for date, time, number, and currency values for every combination of language, country, and variant used in the documents. Configuration is handled in the files *DateTimeConstants_&lt;locale&gt;.config* and *NumberConstants_&lt;locale&gt;.config*, which are located in the *Configuration* project within the *format* folder. They can be created using the *TONIC Locale Configuration* wizard (*File – New – Other – M/TEXT TONIC – TONIC Locale Format Configuration*).

**Example.**

The default date format for the de_DE version is *dd.MM.y*, while the default date format for the en_US version is *MMM d, y*.

When formatting a data node configured in the output format to *Use current regional settings*, the default settings for the current document language are loaded first. The system then searches for a corresponding configuration file. If one exists, the settings in the configuration file override the default settings. Unconfigured properties retain their default values. The configuration files apply only to the exact combination of language, locale, and variant for which they are configured. They are not inherited within a language with different locale settings.

**Note.**

For example, *NumberConstants_de_DE.config* is used when your document language is set to *de_DE*, and *NumberConstants_de.config* is used only when your document language is set to *de*. The properties of these two files are never merged. If you need to use a variant of *de_DE* in your documents, you must create a copy of the configuration files that correspond to the variant name (*NumberConstants_de_DE_&lt;variant&gt;.config* and *DateTimeConstants_de_DE_&lt;variant&gt;.config*).

**Example.**

Detailed information about the formatting patterns can be found atRelated material (Sections Patterns, Parsing Dates and Time, Additional Parsing Considerations) or Related material (Sections Patterns, Pattern Grammar).

<a id="section_wkg_nlz_1r"></a>

## Definition of mappings in detail

Mappings are used to structurally map the data structures provided by the customer to the data model. The data fields from the XML input files are assigned to the corresponding data fields of the data model. Complex mappings can also be defined in this process.

The **development of** the components for a data mapping is usually done in the following order:

- The first step is to build the **data model**: it is designed to contain all data relevant to the template. Data models are built in such a way that they can be easily reused.
- Then the **template** can be developed using the data model.
- Given a data source or XML file filled with sample data, the **mapping**is developed.

Mappings are not hard-coded to a data source or data model. For example, you can retrieve certain data from a data source and transfer it to data model X - and retrieve other data from the same data source to transfer it to data model Y.

**Example.**

Two forms of mapping are available: **simple mapping** and **complex mapping**. Which variant is used depends on the complexity of the data structure in the data source and the requirements for the mapping rules.

<a id="section_xkg_nlz_1r"></a>

### Simple and complex mapping

The **simple** mapping is used when the data in the data source is clearly and simply structured and when it can be assigned to data models without any conditions.

Simple mapping is defined using a mapping designer in M/Workbench. Here, the data source (XML file, represented as a tree) and data model are opened side by side and then elements are mapped from one to the other via drag and drop. The result is an XSLT stylesheet, but limited to the capabilities of the mapping editor.

The **complex mapping** is used when the data in the data source has a complex structure or when there are conditions to be evaluated for the mapping.

**Example.**

If the field A has the value 1, then map field B to the target field X, otherwise map field C.

Complex mapping is also expressed in the form of XSLT stylesheets, but these are created using a text or stylesheet editor in M/Workbench.

Both forms of mapping are parameterizable. The parameter values can be provided by the business application along with the data sources and used in the mappings to select the correct data elements.

<a id="section_bld_1rb_lr"></a>

### Define partial mappings

Mappings structures are often similar or even the same. So that these repetitive mappings do not have to be defined and maintained multiple times, the so-called partial mappings have been developed. A partial mapping is based on a relative root node with all subordinate nodes. It can be used for all mappings in which the same structure occurs.

**Example.**

A partial mapping **customer** to a data model **customer** can be used again in a higher-level data model **offer**, which also contains customer data. The data model **Offer** can therefore reference partial mappings from simpler data models (e.g. **Customer**).

<a id="section_ykg_nlz_1r"></a>

### Creating a mapping

To create a new mapping, select from the menu *File - New - Other*... - *M/TEXT Data modeling - Data mapping*or in the context menu *New - Data mapping*.

Mappings are edited in a separate data mapping editor.

The data mapping editor for developing simple mappings is divided into four areas:

| Areas | Explanation |
| --- | --- |
| **Data source** | The data source displays the data fields of the selected data source.<br>**Note.**<br>If a .CSV file serves as the data source, you can select the delimiter within the file using a field next to the data source (semicolon or comma). The selected delimiter is stored in the data binding properties.<br>**Note.**<br>If a JSON data source is selected, then the option *Always embed in JSON root element* can be used to specify that even if only one root node is present, it will be embedded in an artificial *root* element.<br>Within this data source a partial mapping root node can be defined. This can be referenced from other mappings.<br>**Cross reference.**<br>For more information, see [Define partial mappings](#section_bld_1rb_lr) and [Designing data mapping](#section_blg_nlz_1r). |
| **Data Model** | The Data Model area displays the entire selected data model for mapping individual nodes or subtrees to data fields from the data source.<br>**Cross reference.**<br>For more information, see [Mappings between data source, submapping and data model](#section_zkg_nlz_1r). |
| **Mapping rule** | In the Mapping Rule area, special arrangements are made for data transfer based on additional data from the data source.<br>- Using *XPath*, all used components of the data structure can be uniquely identified. (Internally, all mapping rules are implemented in XPath. They are displayed in the generated stylesheet).<br>- *Use copy-of for subtree*: This copies the child nodes into the result, so includes all element, attribute, comment, PI, and text nodes of the branch with associated namespaces. This corresponds to a "deep" copy.<br>- With the option *Preserve consecutive*blanks, all blanks are taken from the XML input. If the check box is not active, several consecutive blanks in the XML are combined into one blank.<br>- *Sorting*: When defining the mapping for a "multiple data model node", you can select whether sorting should be performed for it. Multi-level sorting is also possible.<br>&nbsp;&nbsp;&nbsp;&nbsp;The criteria for sorting in the generated stylesheet can be selected from the **Data source** in a dialogue.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Note.**<br>&nbsp;&nbsp;&nbsp;&nbsp;The sorting is only active if the checkmark for *Use copy-of for subtree* is **not** set. |
| **Filter** | In the **Filter** section, the tree of the data structure is reduced to the data of the currently selected element. |

<a id="section_blg_nlz_1r"></a>

### Designing data mapping

**Prerequisite.**

The definition of a mapping requires the presence of a data source and a data model in the workspace.

| Function | Explanation |
| --- | --- |
| Partial mapping root node | This is the display of the root node of the mapping that you have defined as a partial mapping via  as a partial mapping.<br>**Please note.**<br>Only one root node per mapping can be defined as a partial mapping. |
| Create mapping rule | **Function call**:<br>Drag and drop a data field from the data source to a node in the data model.<br>Alternative:<br>1. Select node in the data model<br>1. Select data field in data source<br>The two selected elements are linked, i.e. at runtime the value of the data source is inserted into the node of the data model instance. Only one element of the data source is assigned to each node of the data model.<br>You can recognize the link by the fact that the linked elements are each printed in bold. In addition, you can see the XPath in the mapping rules area, as it results from the mapping in the data structure.<br>**Please note.**<br>Existing values will be overwritten during the remapping. |
| Delete mapping rule | **Function call**:<br>1. Select data field in data source<br>The link between the data field from the data source and the node from the data model is deleted. |
| Optimize and clean mapping | **Function call**:<br>1. Select mapping<br>This option traverses the mapping rules and converts them to a "copy the subtree" whenever a subtree of data source and data model match. |
| Define nodes as root nodes for submapping | Via drag and drop, the child nodes of a root node are mapped to the nodes of the data model.<br>For a partial mapping, the node is also defined as a partial mapping root node.<br>**Function call**:<br>1. Select node<br>This has the effect that the mapping rules refer relatively to this node, so that it is also available in other data model mappings. |

<a id="section_alg_nlz_1r"></a>

#### Data mapping symbols

| Symbol | Explanation |
| --- | --- |
|  | Symbol for a mapping in the project explorer |
|  | Symbol for a tag in the XML data source |
|  | Symbol for a tag attribute in the XML data source |

<a id="section_zkg_nlz_1r"></a>

### Mappings between data source, submapping and data model

Fields of the data source are mapped to fields of the data model via Drag&Drop.

**Example.**

In the *generated stylesheet*, the mapping of the "Enclosure" field from the data model to the "/invoice/@enclosure" field looks like this:

`<xsl:element name="enclosure">.`

`<xsl:value-of select="/invoice/@enclosure"/>.`

Different approaches can be taken when assigning **partial mappings**:

- Either a node from the data source is mapped to a node of the data model via drag&drop and the subordinate nodes (if any) are automatically assigned by name. In this case, the editor searches in the background for sub-mappings in the current project or in referenced projects that match the nodes of the data model and inserts the reference (see the Sub-mapping *reference*field below the mapping rules).
- or a node is selected and the corresponding submapping is referenced via the Submapping *Reference* field below the mapping rules.

**Example.**

<a id="section_dlg_nlz_1r"></a>

### Further tabs for the definition of a data mapping

The tabs **Parameters**, **Generated stylesheet** and Mapping **result** are available.

- In the **Parameters** tab, you can manually define data mapping parameters that will be included as additional filter criteria.

    |   |   |
    | --- | --- |
    | 1. | Open the *Parameters* tab |
    | 2. | Click |
    | 3. | Enter parameter name |
    | 4. | Result:<br>- *Mapping/Filter* tab: Under *Match*, this parameter can now be set as a value. Under *Custom Condition*, the parameter can be included in a formula.<br>- Tab Mapping *Result*: A value can be assigned to the parameter. The result will be filtered according to this value.<br>- Tab *Overview* in data bindings based on the data mapping: The parameters of the mapping can be integrated into the data connection tests here.<br>**Note.**<br>- When documents are passed to the M/TEXT IA extension via the Integration Adapter, the parameters defined here are also passed on. The parameters can also be supplied with values when defining the M/TEXT-IA extension. For more information on the Integration Adapter, see the manual 'MTextInterfaces' and on the M/TEXT-IA extension, see the manual 'MOMS_Administration'.<br>- Mapping parameters to be used in the batch processor must contain a dot. |
- Under **Generated stylesheet** you can find the XML code of the mapping.
- Under the tab **Mapping Result** the data model is filled with the data from the XML input file to be able to check the stored mapping rules. The mapping result is a data model instance (embedded object). If elements occur more than once, you can use specific parameterization to assign unique values at runtime.

    At the bottom of the Mapping result tab, you will find the *Use M/TEXT Classic JS Engine compatibility* checkbox. Use this checkbox to obtain the same result in the mapping result of the mapping editor as at runtime under M/TEXT Classic.

    **Background.**

    The background to this is the use of different JavaScript engines in M/TEXT Classic and M/TEXT TONIC, which can have an impact on the value of calculated data model nodes. The == operator provides different results when comparing two DataNode objects in M/TEXT Classic and M/TEXT TONIC. In M/TEXT Classic, when two DataNode objects are compared with the == operator, the values of the DataNode objects are compared. In M/TEXT TONIC, the equality of the DataNode objects is checked in this case. If the checkbox is ticked, the behavior of M/TEXT Classic is displayed in the mapping result of the mapping editor.

    **Note.**

    Recommendation: To check the equality of two DataNode objects, always use

    ```
    node1 === node2
    ```

    and to check the equality of the values of DataNode objects the expression

    ```
    node1.valueOf() == node2.valueOf()
    ```

    These expressions provide the same result under M/TEXT TONIC and M/TEXT Classic.

    **Note.**

    If you access an empty data schema during the mapping definition, you will receive the mapping result without concrete data.

<a id="section_r3v_tfl_crb"></a>

### Mapping variables in data model nodes

By using an XSLT script, the value of a variable can be mapped into a data model node. The variable, e.g. *$file*, cannot be specified directly, because the mapping editor generates the current path before the name of the variable.

**Example.**

In this case it is possible to apply an XSL function like concat(). If you concatenate the variable with a non-existent data model node, the content of the variable will be transferred:

**Example.**

The mapping result now returns the desired result in the data model node **filename**.

**Example.**

<a id="section_mlg_nlz_1r"></a>

## Data splitting

Data splitting is a mechanism that splits very large XML files into individual smaller XML files. It thus offers the possibility to filter or group individual entries of the XML file. It can be used when using the batch adapter or corresponding API methods.

The **data** splitting object defines the rules on the basis of which several XML files are created from large XML files, each of which is used to create a document.

The rules include the XPaths to the constant *header elements* contained in each split XML and the Xpath to the element that marks the boundary of the document data at which the XML file is to be split.

In addition, the rules for a combination of XML blocks can be defined.

Following the definition, the rules file must be activated on the server, and data splitting is executed using the M/TEXT Java API. For more information about the corresponding methods, please refer to the manual 'MTextInterfaces'.

**Background.**

If you decide to use XPath 2.0 when splitting data, make sure that you have an XPath processor that supports XPath 2.0 (for example, Saxon processor).

<a id="section_nlg_nlz_1r"></a>

### Define rules for data splitting

1. Select a project.
1. From the menu, select *File - New - Other*... - *M/TEXT Data modeling - Data* splitting.

    The Wizard for defining data splitting opens.
1. Enter a file name. The data splitting editor opens.

The following is an explanation of each option in the Data Splitting Editor:

| Option | Explanation |
| --- | --- |
| **Data source** |  |
| Data source | Via  you select an XML data source from the file system.<br>The elements of the selected data source are transferred to the area below the data source path to define the data split. |
| Header data | Constant element(s) in each split XML file.<br>Select an element of the data source and click this option in the context menu .<br>Multiple elements can also be agreed as header data. |
| **Document data** |  |
| Document boundary | Path of the element in the data source to be used as data boundary for data splitting.<br>or context menu, option SET DOCUMENT BORDER |
| Filter conditions | Using Code Completion, you can define filter conditions based on the elements that are subordinate to the 'Document Boundary'. |
| Grouping rule | Documents can be regrouped according to this rule.<br>**Example.**<br>&lt;GroupCondition&gt;self::node()\[class='G'\]/rate/text()&lt;/GroupCondition&gt; |

<a id="section_oyq_y2m_zcb"></a>

## Document data

An M/TEXT TONIC document is a combination of a document model instance and document data. The document data is stored as serialized data model instances in the document.

Data models are reusable definitions of data structures that can be used in templates or modules. They are populated via data mappings from data sources (XML, JSON, CSV data streams). A data model is a tree of data model nodes. Each data model node has a name, a type, a value, and optionally one or more child nodes. Data model nodes can compute their value via a script (JavaScript) in which, for example, the values of other data model nodes are accessed. To map repeat structures, data model nodes can be marked as multiple nodes.

Typically, a data model for a particular data context is a combination of several smaller data models that are also used in other data contexts (e.g., an address data model used in both a billing and contract data model). Data model node values can be accessed using expressions. Examples include $Depot.Address.Location, $Depot.Stock(2).Name, etc.

**Note.**

The storage and processing of data takes place in M/TEXT TONIC exclusively on the basis of data models. Variables, as in M/TEXT Classic, do not exist.

In the M/TEXT TONIC document model, data model nodes can be used for dynamization in all places where **JavaScript** can be entered. These are among others:

- In the visibility condition (VisibleIf), switch and case (Switch/Case), and as a looping element (ForEach) of Parts,
- in the usage condition (ApplyIf) of authorization entries (ModificationRight),
- in the Data element in paragraph parts (Span) to output the value of the data model node or to include the modified value in inplace-editable data fields,
- in all elements that can be styled using a style, to dynamically reference a parent style (DynamicStyleRef),
- in the DataUri element in bitmap or vector graphics (Image) for dynamic referencing of a graphic resource,
- in the data model node property (dataNode) of form fields (InlineField, InlineRadioButton) for storage of the field value,
- in the data model node property (dataNode) of content links in the guide (GuideArea) to define the data field that should be focused when selecting the guide entry in the data input area (InputArea) or in the editor area (inplace-editable data field),
- in the data model node property (dataNode) of fields (Field) in the data input area (InputArea) for storage of the field value,
- as a parameter (Param) when calling models (PartRef) to assign the parameters expected by the model,

Also, in the following properties, data model nodes (with $ syntax) are interpreted as such, although no JavaScript can be entered.

The following applies: The entered value is interpreted as a string. You can also dynamise the value by accessing data model nodes or metadata nodes using the $ syntax. A space or two dots mark the end of the data model node.

**Note.**

Example of a section with a dynamic title:

```xml
<Section title="Brief an $Customer.Name.. - AGB" title-en_US="Letter to $Customer.Name.. - TC">
...
</Section>
```

- In the *Linked content element ID* (targetId) property of content links.
- in the IDs of all DOM elements
- in the *title* of section elements
- in the property Parent field group ID of fields in the data input area
- in the title of elements in the guide and data input area to adapt the title displayed in the TONIC user editor to the data situation. This applies to the titles of the following elements: Selection (PartSelector), InputFields in the data input area, FieldGroups (InputArea) in the data input area, ContentLinks, ActionLinks, GuideFolders.

Furthermore, data model nodes can be selected in some property fields, e.g. in some properties in the Barcode area.

<a id="section_ufr_ndm_ldb"></a>

### Local data

<a id="title_bkh_nc2_ldb"></a>

Parts provide an area for local data to the elements they contain. Local data is defined in the data definition area (DataDefinition) of the part and is only visible and valid within the part. Typically, local data is defined at template and model level, i.e. in the part that represents the root element of the template (RootPart) or model (DocumentPart, SectionPart, ContainerPart, TablePart, RowPart, ParPart).

M/TEXT TONIC template designer provides a graphical editor for editing the data definition area of Parts with the **Data** window.

There are two types of local data: Call parameters (ParamDef) and local data model nodes (DataNodeDef).

<a id="section_dhr_ndm_ldb"></a>

#### Call parameter

By defining call parameters (in the root part), templates and models specify the data to be passed by the caller when they are used. For example, a template that works with contract data can define that it expects a parameter of type contract data model. Template parameters are assigned to data model instances generated by the data mappings from the data sources when the template is used. For example, a model that prepares address data can define that it expects a parameter of type address data model. During the model call (PartRef), the expected parameters (param) are assigned to data model instances of the corresponding type. Parameters can be of elementary data type (text, numeric, date, boolean) or of data model type.

The following example shows an excerpt from a model that defines two call parameters: an **address** parameter of the type of an address data model and a **sender line** parameter of the type *Boolean*. The model is called in the following example **Template.template** and supplied with the required parameters**($Contract.Address**and true).

**Example 1: Excerpt from a model.**

... with two call parameters: an *address* parameter of the type of an *address data model* and a **sender line** parameter of the type *Boolean*. The model is called in the following example **template.template** and supplied with the necessary parameters**($contract.address**and true).

**Address.model**

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <DataDefinition>
      <ParamDef name="Adresse" ref="Datenmodelle/Adresse.datamodel"/>
      <ParamDef name="Absenderzeile" data-type="boolean"/>
   </DataDefinition>
   ...
</SectionPart>
```

**Example 2: Extract from a template.**

... With a call parameter **contract of** the type of a *contract data model*. When using the template, an instance of the contract data model is created from the passed data source **Data** via the mapping **Contract.** Mapping and passed as a call parameter.

**Template.template**

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom" title="Beispiel"
                 previewImageUri="preview.png">
   <DataDefinition>
      <ParamDef name="Vertrag" ref="\\tonic\Vertrag.datamodel"
         dataSourceName="Data" dataMappingRef="\\tonic\Vertrag.mapping"/>
   </DataDefinition>
   ...
   <SectionPartRef uri="Bausteine/Adresse.model">
      <Param name="Adresse">$Vertrag.Adresse</Param>
      <Param name="Absenderzeile">true</Param>
   </SectionPartRef>
   ...
</RootPart>
```

**Note.**

Normally, model parameters are explicitly assigned values when the model is called. However, there are situations where universally valid parameters can potentially be used in all models.

For this purpose, model parameters can use the option *Lookup parameter values in parent scopes if not explicitly set* (*provided="true"*). As a result, the corresponding parameter no longer needs to be explicitly provided with a value by the caller. If the model is inserted into a template without explicit data supply, M/TEXT searches there for an object (parameter, local data model node) with the same name and takes over its data supply if necessary. All parent parts of the model call are searched, starting with the nearest parent part up to the root part of the template. The first parameter found with the same name is used. If the found parameter is a multiple data model node, the first element of it is used.

<a id="section_dzq_y2m_zcb"></a>

#### Local data model nodes

The definition of local data model nodes is used to introduce data that is template or component specific and therefore should not be included in the universal data model definitions.

**Example:.**

In an address data model, there is a virtual node that constructs the letter salutation from the address data. For a few special cases, a special form of the letter salutation is to be used. The generally valid address data model is not to be extended by an additional letter salutation for these special cases. By using local data model nodes, a model can be provided that works with an address as a parameter and defines a local (module-specific) data model node for the special form of the letter salutation, in which the special form of the letter salutation is generated from the transferred address data.

Local data model nodes will primarily be nodes that generate their value via a script (JavaScript) from the data of other data model nodes (virtual nodes). Besides the assignment of a value by a manual user input (InputArea), this is the only form of value assignment.

The following example shows an excerpt from a model that defines a local data model node **LetterFirstName**.

**Address.model**

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <DataDefinition>
      <ParamDef name="Adresse" ref="Datenmodelle/Adresse.datamodel"/>
      <DataNodeDef name="BriefanredeVorname">
         <Script>"Hallo " + ($Adresse.Vorname.valueOf() != '' ? 
              $Adresse.Vorname.valueOf() : "Du") + ","</Script>
      </DataNodeDef>
   </DataDefinition>
   ...
</SectionPart>
```

<a id="section_fzq_y2m_zcb"></a>

#### Current loop element

If a part forms a loop (ForEach), the system provides a data model node that represents the current loop element. Its name is automatically derived from the data model node defined as the looping element.

**Example.**

The following example shows a section of a container in which a loop is formed over all shares of the **Depot** data model. Within the loop, the current loop element (the current stock) is available as a data model node named **Stock**.

```xml
<Container>
   <ContainerPart>
      <ForEach><![CDATA[$Depot.Aktie]]></ForEach>
      <Par>
         <Span>
            <Text>Aktienkurs:</Text>
            <Data>$Aktie.Kurswert</Data>
         </Span>
      </Par>
   </ContainerPart>
   ...
</Container>
```

<a id="section_ft4_wcf_4vb"></a>

#### Making local data model nodes available template-wide

There are use cases where local data model nodes from parts or models should be available throughout the template. This is the case, for example, when inserting a model at runtime should generate content in multiple places in the document.

For example, a model *Info Additional Insurance*should not only insert text into a document (*"Do you already know about our additional insurance? You will find an overview of the benefits enclosed."*). In addition, the model should trigger the output of an attachment. In the example, the path to the attachment file is saved in a local data model node in the model.

For this use case, it is possible to mark local data model nodes in a model as *Published*. By calling

```
$publishedData.<scope>.<publishedDataNodeName>
```

the local data model node can then be accessed from anywhere in the template. Either *document* or *logicalDocument*can be specified as the *scope*. The *scope* then determines where to search for the local data model node (in the entire document or in the logical document).

If the data model node is created multiple times, it behaves like a data model node marked as *multiple*. The instances of the data model node are accessed using the functions via **$publishedData.&lt;scope&gt;.&lt;data model node&gt;.instance(index)** as well as **$publishedData.&lt;scope&gt;.&lt;data model node&gt;.instanceCount()**.

<a id="section_nds_zgk_syb"></a>

### The Data view

The Data view is displayed in the TONIC perspective in M/Workbench. It represents the data situation at the focused position in the template and offers the possibility to edit the data supply and test cases.

The *Name* column shows the structure of the data model nodes. Next to it in the *Value* column is the assignment of the parameters and data model nodes. Here is either a JavaScript expression (or a reference to another data model node) or the value of the node in the current test case.

The test cases can be created and changed in the *Test case* bar at the top of the Data view. To test the effects of individual data values, you can make changes to the test case data in the Data view. These changes can be reset so that the original test data is displayed again. For detailed information on testing the template in M/Workbench, refer to the [Template testing in WYSIWYG mode in M/Workbench.](15-testing-templates-and-other-resources.md#section_bzk_hrd_vvb).

Depending on the current processing position in the document, different data situations exist, since the data situation results in each case from the nesting of the parts in the document. Therefore, below the test case bar under *Current scope* is displayed for which area (template, model, part) the listed data situation applies. For nested parts, the position in the data area hierarchy is displayed (with numbering starting at 0). For nested models, only the next enclosing model is displayed, not the models above it.

**Example.**

<a id="section_ods_zgk_syb"></a>

#### Working in the Data view

<a id="section_pds_zgk_syb"></a>

##### Meaning of the display in the Name column

The display of the circles in front of the names of the data model nodes gives information about their type:

- The data model node is a call parameter.
- The data model node is a child node of a call parameter or a local data model node.
- The data model node is a calculated node.
- or.  The test value of the data model node was changed manually in the Data view. The value no longer corresponds to the value in the test data.
- The value of the call parameter was not specifically assigned, but taken from a higher-level data area.

The data model nodes are displayed hierarchically. The data model nodes, which are on the top level, have a special meaning. They are elements of the namespace and can be addressed using the $ syntax.

<a id="section_qds_zgk_syb"></a>

##### Add data definition

In the data definition you define call parameters of document templates and models. You can also define local data model nodes. To do this, use the  icon in the *Data* view.

<a id="section_rds_zgk_syb"></a>

###### Add call parameters

Depending on the position in the structure tree (document or module), we speak of template parameters or module parameters.

**Template parameters**

A call parameter defined at the *document* level always contains a name for identification and a data model that specifies the structure of the parameter.

It also specifies a **data source** that will be consulted at runtime and from which the values of the data model will be populated either via a **data mapping** (if specified) or via a direct mapping.

You can use the *Optional* option to specify whether the parameter must be assigned data at runtime or not. If the parameter is not optional, an error is output if no corresponding data source is transferred.

It is possible to assign **constant data** to the template parameter (e.g. for holding the names of company directors). In this way, this data does not have to be stored in calculated data model nodes, for example. No data mapping is supported here. The data is mapped to the template parameter by direct mapping, i.e. the structure of the constant data must match the structure of the template parameter. XML, JSON or CSV files are supported.

**Example.**

**Model parameter**

For call parameters that are defined at the model level, a name is also required to identify the parameter. The call parameter can be defined either specifying a data model or under *Type* as an elementary data type.

Some specifications like formatting and validation rules can be given to parameters of an elementary data type. The possible settings are described in [Define nodes of the data model](37-define-data-models.md#section_mkg_nlz_1r).

The option *Lookup parameter value in parent scopes if not explicitly set* has the effect that the corresponding parameter does not have to be explicitly supplied with a value by the calling model/template. If the model is inserted into a template without explicit data supply, M/TEXT searches there for an object (parameter, local data model node) with the same name and takes over its data supply if necessary.

You can use the *Optional* option to specify whether the parameter must be assigned data at runtime or not. If the parameter is not optional, an error is output if no corresponding data source is transferred (in the TONIC user editor or via the API).

<a id="section_sds_zgk_syb"></a>

###### Add local data model nodes

[Local data model nodes](#section_dzq_y2m_zcb) contain at least a name and a type or data model. Further options are explained in [Define nodes of the data model](37-define-data-models.md#section_mkg_nlz_1r).

<a id="section_tds_zgk_syb"></a>

##### Meaning of the display in the Value column

Several levels of meaning are mixed in the *Value* column, namely the assignment of current parameters and the values of the data model nodes in the current test case.

JavaScript expressions are displayed in italics in the *Value* column. (This also includes value assignments of call parameters, e.g. via the $ syntax).

**Note.**

Parameters at the top DOM level of the resource (document or model) have no entry in the *Value* column, since formal parameters are declared here that are filled at runtime or when the model is called.

The test data, which are displayed in the column *Value*, can originate from the test case, which is indicated in the test case bar or also have been entered manually in the Data view. Values of calculated nodes result from the current test data assignment.

The type of the data model node (Text, Numeric, ...) cannot necessarily be read directly in the Data view. Use the context menu and *Edit data definition* to open the data model definition, where you can read the type and all other details.

<a id="section_uds_zgk_syb"></a>

##### Changing values

You can change the **test data** in the *Value* column by selecting a different test case in the test case bar or by changing the values of individual data model nodes manually, directly in the *Value* column. For more information on test data, see [Data changes live in the document](15-testing-templates-and-other-resources.md#section_qjr_pdp_5xb).

**Note.**

The *Value* column displays not only test data, but also parameter assignments. Values shown in italics are JavaScript expressions. You should not change them carelessly. Otherwise, it is not test data that is changed, but parameters that are passed to a model.

You can pass **actual parameters** to models by entering JavaScript expressions in the *Value* column. You can find examples of this in [Supply models with data](#section_vds_zgk_syb).

<a id="section_vds_zgk_syb"></a>

##### Supply models with data

When calling a model in a template/model, you must assign current parameters to the call parameters of the model (see [Call parameter](#section_dhr_ndm_ldb)). You can do this via the *Data* view. The following examples show the ways in which you can assign current parameters and how this looks in the *Data* view.

- Assign a value to a call parameter by entering a JavaScript expression in the *Value* field.

    In the following example, the *TermsAndConditions.model* has been inserted into the template. The value *'LiabilityInsuranceTerms.pdf'* has been assigned to the call parameter *AttachmentName*.

    Often, the JavaScript expression consists of a matching (sub)data model available in the calling template. The values of the call parameter's child nodes are populated with the values of the child nodes of the assigned data node. In the following example, the test data of the test case *Daten 03* can be seen as values at the individual data nodes.

    In the following example, the *User* parameter of the **ComplimentaryClose2** model has been assigned the value **$Sender.User**.
- Assign the sub-data nodes individually to a call parameter of type Data Model - as a JavaScript expression.

    In the following example, the *Subject.model* module has been added to a template. The data model node *Subject.Line\[0\].visible* has been assigned the value **true**. The other sub-nodes of the *Subject* parameter were also assigned individually.

    **Note.**

    The values shown in italics are not test data, but are permanently entered as passed parameters in the code of the template/calling model. If you change the values, this will be reflected in the document at runtime.
- For parameters defined with the *Lookup parameter value in parent scopes if not explicitly set* option, there is no need to explicitly assign values if there is a data model with the same name in parent areas of the template.

    In the following example, no explicit value has been assigned to the *Language* and *Recipient* parameter. The data assignment (in this case the values of the test data) is taken from the parent data area in which the *Language* and *Recipient* parameter was assigned values.

<a id="section_k31_r51_psb"></a>

### Passing formatted texts

The data that is transferred to M/TEXT TONIC documents is usually unformatted text that is output via placeholders within paragraphs. In addition to the transfer of this typical application data, there are application scenarios in which integrating business applications want to transfer texts with formatting or typography. One example would be individual contract clauses that are part of the business data and are therefore managed in the business system. They are to be transferred as a sequence of paragraphs with markups for bold print, underlining, color selection, etc.

M/TEXT TONIC supports such application scenarios. Formatted texts can be transferred together with the other application data in the data source. The transfer format corresponds to the XML format of the TONIC document model, although only selected elements (see below) are supported. The transfer of the elements of the document model takes place in a node of the transfer data source, which is mapped like the remaining application data into a node of a target data model. The output of the formatted text is done by specifying the data model node as dynamic content (DataContent) of model calls.

The following TONIC DOM elements are supported for passing:

- The main element for content passed to a container part reference is &lt;ContainerPart&gt;. It may contain any sequence of &lt;Container&gt; and &lt;Par&gt; elements.
- The main element for content passed to a paragraph part reference is &lt;ParPart&gt;. It may contain any sequence of &lt;span&gt; elements.
- A container element may optionally contain a &lt;Style&gt; element and any sequence of &lt;Container&gt; and &lt;Par&gt; elements, and the &lt;Style&gt; element supports all the capabilities of a container style. When looking for supported values, the easiest way is to configure a style for a container in the TONIC template designer and look at the generated code. It can be copied exactly as it is.
- A paragraph element can optionally contain a &lt;Style&gt; element and any sequence of &lt;Span&gt; elements. The &lt;Style&gt; element supports all the capabilities of a paragraph style.
- A paragraph-part element can optionally contain a &lt;Style&gt; element and any sequence of &lt;Text&gt; and &lt;Data&gt; elements. The &lt;Style&gt; element supports all the capabilities of a span style.
- A &lt;Text&gt; element contains the text to be output.
- A &lt;Data&gt; element contains the reference to a data model node, with all data model nodes available that are accessible from the container part reference or paragraph part reference.
- &lt;Table&gt; element for static tables. Dynamically created table columns*(**TablePart/ForEach*) are not supported. Supported as subelements (only in the correct nesting of the TONIC document model) are: &lt;Row&gt;, &lt;Cell&gt;, &lt;Columns&gt;, &lt;Column&gt;, &lt;Headers&gt;, &lt;Header&gt;, &lt;Footers&gt;, &lt;Footer&gt;.
- &lt;Image&gt;
- &lt;InlineImage&gt;
- The &lt;InlineImageData&gt; element contains chart or barcode content. Similar to &lt;Style&gt;, any sub-elements are allowed here
- &lt;Note&gt;
- &lt;NoteRef&gt;
- &lt;Numbering&gt;
- &lt;NumberingRef&gt;

A list of allowed elements can be found at *target\\bin\\API\\mtextTonicDataContentPart* in your assembly directory or on kwconnect.

**Example.**

In the following example, two paragraphs are passed in TONIC XML format in the passing XML. The transfer is done in a **Special Agreement** node in a **CDATA section**. In the first paragraph, a **Heading2** style available in the template is referenced. In the second paragraph, the data model node **$Data.CustomerNumber** is output in bold from the document data.

The passing XML is converted to a data model with a data mapping, which is used in the sample template under the name **Data**. The formatted text in TONIC XML format is available in the data model in the **$Data.Special Agreement** node. It is output in the template with the **DataContent** child element of a **ContainerPartRef**.

**Transfer XML**

```xml
<?xml version="1.0" encoding="UTF-8" ?> 
<daten>
  <kunde>
    <kundennummer>1234</kundennummer>
  </kunde>
  <Sondervereinbarung>
    <![CDATA[
      <ContainerPart>
        <Par>
          <Style parentName="Überschrift2"></Style>
          <Span><Text>Sondervereinbarung</Text></Span>
        </Par>
        <Par>
          <Span>
            <Text>Bitte beachten Sie, dass wir für Ihre Kundennummer </Text>
          </Span>
          <Span>
            <Style><FontStyle>bold</FontStyle></Style>
            <Data>$Data.Kundennummer</Data>
          </Span>
          <Span>
            <Text> einen exclusiven Zugang zu unserem Service-Portal
               eingerichtet haben.
            </Text>
          </Span>
        </Par>
      </ContainerPart>]]>
  </Sondervereinbarung>
</daten>
```

**Template.template**

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <DataDefinition>
      <ParamDef name="Data" ref="\\tonicTest\DataContent.datamodel" 
	       dataMappingRef="DataContent.mapping">
      </ParamDef>
   </DataDefinition>
   <Document>
      <Section>
         <Container>
            <ContainerPartRef>
               <DataContent>
                  <![CDATA[$Data.Sondervereinbarung]]>
               </DataContent>
            </ContainerPartRef>
         </Container>
      </Section>
   </Document>
</RootPart>
```

<a id="section_bx3_jpc_y3c"></a>

### Constant data

There are cases when the same data is used again and again for a template. In this case there is a possibility to assign constant data (present in an XML, JSON or CSV file) to template parameters. In this way these data must not be kept e.g. in computed data nodes. It should be noted that no data mapping is supported. The data is mapped directly to the template parameter, i.e. the structure of the constant data must correspond to the structure of the template parameter.

```xml
<ParamDef name="Defaults" ref="\\Framework\Data\Defaults.datamodel"
         constantDataRef="\\Framework\Data\Defaults.xml">
</ParamDef>
```

<a id="section_gzq_y2m_zcb"></a>

## Data Provisioning

The data supply of M/TEXT documents ideally takes place in the sense of the PUSH procedure ( *push*), in that all required specialist application data is already transferred during document creation.

Although this procedure is considered to be more modern and is used predominantly, there are certainly use cases in which the data is to be obtained in the sense of the PULL procedure ( *pull*). In this case, the required data is accessed during document processing, i.e. missing data is actively reloaded from the document. The PULL procedure is always used if not all data is available at the time of document creation or if the data is to be updated with data from the business application during document processing. This is the case, for example, if the processor inserts an optional model in the document that requires certain additional data and the key arguments required for data access have to be entered manually by the processor.

For the realization of PULL data retrieval scenarios M/TEXT TONIC provides a *Data Provisioning Service*. This is a server-side service in which customer-specific plug-ins are integrated for the actual data access. Data Provisioning is activated by corresponding declarations in templates or models.

The task of the plug-ins is to perform the actual access to the customer-specific data sources and to make the results available to the Data Provisioning Service. All other tasks are handled by the Data Provisioning Service:

- Transporting the data retrieval job with the required call parameters from the client to the server,
- Calling the plug-in for data retrieval,
- Transfer of the result data into a data model instance,
- Transport of the data model instance back to the client and transfer into the document.

The Plugins are implementations of a Java service provider interface. They are addressed by a name, i.e. several plugins can be active in parallel for accessing different data sources. The task of the plugins is to perform the actual data access to the customer-specific data sources and to make the results available to the Data Provisioning Service in the form of an XML or JSON data stream.

The Data Provisioning Service is activated by a corresponding configuration in the provisioning element when defining the local data (call parameters and local data model nodes) of a part. The definition includes

- the **name of** the plug-in to be used for data access,
- the **key arguments** to be used for access (e.g. a key **customer number**, which is assigned a data model node containing the customer number to be entered manually by the user),
- the **data mapping** to be used to transfer the data from the result data stream into a data model instance.

**Example.**

The following example shows an excerpt from a model that defines a PULL data retrieval via the Data Provisioning Service for the call parameter **Customer** Data. The data access plugin with the name **Customer_from_CustID** is called. The plugin expects a parameter **CustID**, which is filled with the customer number from the current call parameter **$Kundendaten.Kundennummer**. When the module is used later, an instance of a customer data model will be passed in which only the customer number is assigned. Calling the data provisioning service with this customer number will return an instance of the data model with the data of the corresponding customer.

**Customer.model**

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">
   <DataDefinition>
      <ParamDef name="Kundendaten" ref="\\tonic\Kundendaten.datamodel">
         <Provisioning name="Customer_from_CustID"
                       dataMapping="\\tonic\Kundendaten.mapping">
            <Parameters>
               <Parameter name="CustID">
                  <![CDATA[$Kundendaten.Kundennummer]]>
               </Parameter>
            </Parameters>
         </Provisioning>
      </ParamDef>
   </DataDefinition>
   ...
</SectionPart>
```

The execution of Data Provisioning takes place on-demand. It takes place under the following conditions:

- It is the first access to a call parameter or local data model node for which Data Provisioning has been defined and it is the first time a child element of this call parameter or local data model node is accessed, or
- at least one of the parameters defined in the provisioning block has changed in value since the last execution and a child element of the call parameter or local data model node is accessed for the first time.
- None of the parameter values violate the validation rules defined for the parameters.

**Note.**

You can also trigger data provisioning using an action script with *$context.executeDataProvisioning*. For more information, see the JavaScript documentation in the assembly folder of the product or on kwconnect.

<a id="section_gt4_wcf_4vb"></a>

### Standard implementation for accessing the resource store

<a id="title_hcx_xxl_jtb"></a>

In some use cases, an XML file in the Serie M/ resource store is to be accessed via data provisioning. For example, if the master data of all business locations is available in this form. M/TEXT TONIC provides a Data Provisioning Plugin for this purpose by default. The name of the plugin is **tonicXMLResource**. The plugin expects the following parameters:

- **resource**: Name of the resource. The resource is loaded using the current project as the base project. The resource can be specified either as an absolute path with the project name (\\\\Project\\Path\\Resource.xml) or as a relative path without the project name (Path\\Resource.xml). The resource must be an XML file. The parameter is a string.
- **xpath**: An XPath expression used to access an element in the XML resource. The XPath expression can contain data model node references, which can serve as key arguments.

    The resulting data contains a root element whose name matches that of the root element in the XML source. The XPath expression is then evaluated, and all matching nodes are inserted into the root element of the resulting data.

    Examples of XPath expressions and their results:

    | XML resource | xpath expression | Resulting data |
    | --- | --- | --- |
    | ```xml<br><data><br>&nbsp;<name>August</name><br></data><br>``` |  | ```xml<br><data><br>&nbsp;<name>August</name><br></data><br>``` |
    | ```xml<br><data><br>&nbsp;<name>August</name><br></data><br>``` | ```<br>/data<br>``` | ```xml<br><data><br>&nbsp;<data><br>&nbsp;<name>August</name><br>&nbsp;</data><br></data><br>``` |
    | ```xml<br><data><br>&nbsp;<data id="A"><br>&nbsp;<name>August</name><br>&nbsp;</data><br>&nbsp;<data id="B"><br>&nbsp;<name>Leopold</name><br>&nbsp;</data><br></data><br>``` | ```<br>/data/data[@id="B"]<br>``` | ```xml<br><data><br>&nbsp;<data id="B"><br>&nbsp;<name>Leopold</name><br>&nbsp;</data><br></data><br>``` |
    | ```xml<br><data><br>&nbsp;<data id="A"><br>&nbsp;<name>August</name><br>&nbsp;</data> <data id="B"><br>&nbsp;<name>Leopold</name><br>&nbsp;</data><br></data><br>``` | ```<br>/data/data[@id="B"]/name<br>``` | ```xml<br><data><br>&nbsp;<name>Leopold</name><br></data><br>``` |
    | ```xml<br><data><br>&nbsp;<data id="A"><br>&nbsp;<name>August</name><br>&nbsp;</data><br>&nbsp;<data id="B"><br>&nbsp;<name>Leopold</name><br>&nbsp;</data><br></data><br>``` | ```<br>//name<br>``` | ```xml<br><data><br>&nbsp;<name>August</name><br>&nbsp;<name>Leopold</name><br></data><br>``` |

<a id="section_cvx_psg_dpb"></a>

## Attachment Provisioning

<a id="title_vwf_15g_dpb"></a>

M/TEXT TONIC documents can contain multi-page documents in PDF and TIFF formats as attachments. The attachment data can either be referenced via a URL or embedded as a Data block in the document as a data stream. The output of the attachment is done via attachment sections (AttachmentSection).

By default, the M/TEXT TONIC User Editor supports the insertion of attachments from the resource store in the M/TEXT database or the local file system.

For inserting attachments from other attachment sources (e.g. a corporate archive), M/TEXT TONIC provides an **Attachment Provisioning Service**. This is a server-side service into which **customer-specific plug-ins** for accessing the attachment source are integrated.

Attachment **provisioning** is integrated into templates or models by including appropriate action links in the guide (e.g. *Insert attachment from archive*). The attachment provisioning service (or the plugins installed in it) is activated by function calls in the script (JavaScript) of the action link. The returned attachment data is added to the current document as an embedded object via the **embedObject()** function. The **putAttachment()** function also generates an attachment section (AttachmentSection) for the embedded attachment data to output the attachment.

**Note.**

If the Attachment Provisioning Service is called with a *mtx:* URL, the Serie M/ resource store is implicitly accessed without calling a plugin.

**Example.**

**Example: Attachment provisioning with user interaction to query data**

If a user interaction is required for the attachment provisioning (e.g. because there may be several locations in the archive for the key arguments in the document), this can be realised, for example, through a combination with the **form.io** integration followed by a call to the **Data Provisioning Service**. The interaction of the components is illustrated in the following diagram.

**Example.**

**Example: Attachment provisioning in combination with Levigo Output Organiser**

For interactive attachment selection and post-processing, corresponding functions and tools for accessing, selecting and displaying attachment files can be integrated via the standard M/TEXT TONIC interfaces.

In this example, the provisioning, display and post-processing of the system are handled entirely by the external *Output Organiser* module from *Levigo*. An *Action link* is provided in the *Guide* of an M/TEXT TONIC template for this purpose. This integrates the *Output Organizer* via a standard JavaScript module in an M/TEXT TONIC HTML dialogue as an inner HTML frame (*iframe*). This ensures seamless integration with the M/TEXT TONIC Editor.

M/TEXT TONIC passes control to this external component, which is used for the user interaction for selecting, displaying and editing attachments. All the options of this external component are available, in this case, an annotation function for blackening or highlighting certain areas in the attachment document, for example. Following the editing process, the finished attachment is fixed by the *Output Organiser* together with the annotations applied and made available as a URL for further processing by M/TEXT TONIC. The action link script receives this result URL and transfers it by calling the *putAttachment()* function to the provided attachment provisioning plugin in the Serie M/ Server, which retrieves the binary data of the attachment from the *Output Organiser* web service and provides it as an attachment in the document.

In this or a similar way, any modules for attachment provisioning, display and post-processing can be integrated into M/TEXT TONIC.

<a id="section_fbx_mf3_w1c"></a>

## Custom Action Execution Service

The **Custom Action Execution Service** makes it possible to call a function on the Serie M/ server via an action link.

The implemented service is integrated into the M/TEXT server via a plug-in interface and offers the option of executing customised operations. The service actions are provided as implementations of the *CustomActionExecutionService* provider interface, which is a flexible and extensible method for integrating customised actions into the M/TEXT environment.

<a id="section_ncx_mf3_w1c"></a>

### Provision of a Custom Action Execution Service

A Custom Action Execution Service is provided as a Java class that implements the interface *de.kwsoft.mtext.tonic.api.provisioning.CustomActionExecutionService*. This Java class is packaged in a JAR file that provides the class via the Java service loader mechanism.

**Example.**

The *Custom Action Execution Service* provided looks something like this:

```
public String execute(CustomActionExecutionContext context, String customActionName, String params) {
    JSONObject params = new JSONObject(params);
    JSONObject jsonResult = new JSONObject();
    // Checking parameters
    String p1 = params.has("p1") ? params.getString("p1") : null;
    boolean flag = params.has("flag") ? params.getBoolean("flag") : true;
    ...
    return jsonResult.toString();
}
```

To provide a *CustomActionExecutionService* via the service loader mechanism, make sure that

1. the compiled Java class, which implements the interface *de.kwsoft.mtext.tonic.api.provisioning.CustomActionExecutionService*, is packed in a JAR file and
1. this JAR file in the *META-INF/services* folder contains a text file with the file name *de.kwsoft.mtext.tonic.api.provisioning.CustomActionExecutionService* (without file extension). This file contains the name of the provided class as text content, e.g. *de.company.xy.ActionExecutorServiceImpl*.

The JAR file created in this way can then either be made available in the *lib* directory of the application EAR file or it can be activated in the Serie M/ workspace.

<a id="section_ocx_mf3_w1c"></a>

### Using the provided service

In action link scripts, the call is made via the *$context.executeCustomAction()* function. The return result is a JS Promise containing a string.

**Example.**

Calling the Custom Action Execution Service on the JavaScript page:

```
var params = {
  "p1" : "value1",
  "flag": false
};
$context.executeCustomAction("myCustomAction", JSON.stringify(params))
.then((result) => {
    resultJson = JSON.parse(result);
    ...
});
```

[Text Administration chapter index](README.md)
