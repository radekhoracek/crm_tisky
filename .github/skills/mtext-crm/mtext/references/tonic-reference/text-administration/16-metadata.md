<a id="chapter_dl5_mlv_tvb"></a>

# Metadata

<a id="section_fbm_plz_1r"></a>

## General information about metadata

Metadata is data that is defined on a resource and contains descriptive information about the resource or its content. It can be read externally and thus offers high flexibility as well as independence in access and process control.

For example, the status of a document in the editing process is stored in the metadatum *state*, so that it can be handled further by a workflow system accordingly. Template and model search trees are also built using metadata. Metadata can contain information about who is allowed to use a template for document creation or which user groups are allowed to insert which models.

Metadata is defined globally in M/Workbench on project level in the resource *project.metadata* and inherited from referencing projects. Metadata can be assigned one or more values. Depending on the definition, this value can be overwritten in subordinate objects and/or transferred to the generated document instances.

After creating the *project.metadata* in a project, a set of predefined standard metadata is available, which can be supplemented company-specifically with further user-defined metadata.

The metadata defined in the *project.metadata* is available in the current as well as in the subordinate projects.

Metadata values can be read and modified in models, procedures and via the API.

**Note.**

Via JavaScript, metadata values can be read via **$Metadata.xxx.** Code completion displays available metadata.

<a id="section_ibm_plz_1r"></a>

### Create project metadata

To create project metadata, select a project and choose *New - Other - M/TEXT* - Project Metadata from the Project Explorer context menu or from the *File* menu - *New - Other - M/TEXT - Project Met*adata.

The editor for defining the metadata will be opened:

The editor is composed of the structure with the default metadata and the user-defined metadata on the left. The properties of the metadata selected on the left are displayed on the right.

<a id="section_dnq_t5g_rz"></a>

### Metadata structure

The metadata structure is built in the same editor for standard and for user-defined metadata, with different options offered in each case.

The following table shows the available options for the metadata structure:

| Menu | Context menu | shortcut | Explanation |
| --- | --- | --- | --- |
|  | Add node | &lt;Ins&gt; | A new node is added to the structure.<br>For standard metadata, all nodes are directly subordinate to the STANDARD node. The custom nodes can be nested across multiple levels. |
|  | Remove node | &lt;Del&gt; | The node is removed from the list. |
|  | Rename node |  | The node will be renamed.<br>This option is available only for the custom metadata, the names of the default metadata are mandatory. |
|  | Reset |  | A default metadata is reset to the default. A custom metadata is reset to the value inherited from a parent project.metadata.<br>**Warning.**<br>This operation cannot be undone. The values are irretrievably deleted. |
|  | Move down | &lt;Alt + ↓&gt; | The node is moved down one position in the list. |
|  | Move up | &lt;Alt + ↑&gt; | The node is moved up one position in the list. |

<a id="section_kbm_plz_1r"></a>

## The standard metadata

A number of standard metadata are available to control and make the document creation and output process more flexible. With the exception of access rights, these are included in the document by default when the document is created.

To change the value of a metadata in the Metadata Editor in M/Workbench, use the *Properties window* on the right.

A fixed value can be entered in the *Value* field. If the value is to be determined at runtime, enter the JavaScript code for the calculation in the text field of the *Calculated value* area.

<a id="section_lbm_plz_1r"></a>

### DocumentLanguage

The **$Metadata.DocumentLanguage** controls which language is set as the default language in a document. Hyphenation and spell checking are performed based on this language. If no value is set, the default language defined in the *mtext.conf.xml* configuration file is used.

The values that the metadatum can take correspond in format to ISO-639 codes. However, there are area-specific extensions, such as SWI for Swiss German. The following table lists the names of the languages supported by M/TEXT and M/USER and their equivalent as Java locale code (format *language_territory*).

**Note.**

Alternatively, the value can be specified in the format *language_territory_region* instead of *language_territory*.

| ISO format | *Language_territory* format | ISO format | Format *language_territory* |
| --- | --- | --- | --- |
| GER | en_DE | ISW | it_CH |
| ENG | en_UK | FSW | fr_CH |
| FRA | fr_FR | SWI | en_CH |
| ITA | it_IT | USA | en_US |
| NOR | no_NO | NNO | no_NO_NY |
| SWE | sv_SE | UKR | uk_UA |
| DAN | da_DK | TUR | tr_TR |
| POR | pt_PT | BRA | pt_BR |
| CZE | cs_CZ | SLV | sl_SI |
| SPA | es_ES | SCR | hr_HR |
| DUT | nl_NL | SCC | sr_CS |
| SVK | sk_SK | RUS | ru_RU |
| HUN | hu_HU | RUM | ro_RO |
| ALB | sq_AL | ROH | rm |
| BAQ | eu_ES | POL | pl_PL |
| BEL | be_BY | MOL | ro_MD |
| BOS | bs_BA | MLT | mt_MT |
| BUL | bg_BG | MAC | mk_MK |
| CAT | ca_ES | LTZ | lb_LU |
| EST | et_EE | LIT | lt_LT |
| FAO | fo_FO | LAV | lv_LV |
| FIN | fi_FI | LAT | la |
| GLE | ga_IE | KAL | kl_GL |
| GLG | gl | ICE | is_IS |
| GRC | el_GR | FBE | fr_BE |
| DBE | nl_BE | FLX | fr_LU |
| GLX | de_LU | GAT | en_AT |

<a id="section_rhc_4dt_tt"></a>

### State

The *State* metadata is usually used to represent the editing status of the document in the editing process. It can then be read out by a workflow system, for example. This metadatum stores the status (e.g. *Created*, *WaitingForRelease*, *Released*, *Finalized*) of a document. Based on this status, a workflow management system can handle the document accordingly.

In the *project.metadata* file of a central M/TEXT project, you create a value list with all values that the metadatum can take. Value assignments are stored in *action scripts* in the template.

**Note.**

This metadata is searchable for documents (indexed in the database), but not for templates (for performance reasons).

<a id="section_ll3_fkm_vz"></a>

### Assignee

This metadatum stores the GUID of the user to whom the document is assigned. The document is thus displayed in the user's inbox (virtual user folder).

To be able to enter a value here, M/Workbench must be connected to the server*(Server view*, *Connect* option). The selection is then made by clicking the icon .

To display the document in the mailbox of the user who created the document, select *&lt;Current User&gt;* as the value.

**Note.**

This metadata is searchable for documents (indexed in the database), but not for templates (for performance reasons).

<a id="section_zl3_fkm_vz"></a>

### GroupAssignee

A user role can be specified in this metadata. The document will then be displayed in the group mailbox of the users who belong to this role (virtual user folder).

To be able to enter a value here, M/Workbench must be connected to the server*(Server view*, *Connect* option). The selection is then made by clicking the icon .

<a id="section_jm3_fkm_vz"></a>

### TemplateRoles

The entry of user roles can be used to determine which users can use a template for document creation.

**Note.**

The restriction of user roles only applies to the template search tree. If a document is created via the REST API, for example, this restriction does not apply.

To be able to select a role, M/Workbench must be connected to the server (*Server view*, *Connect* option). The selection is then made by clicking the icon .

**Note.**

The metadate is not transferred to the document, so it cannot be queried there.

<a id="section_bpj_l5j_4kb"></a>

### Deprecation

This metadatum can be used to indicate that a model or template is *deprecated* and should not be used. The deprecation marker is set if a string is specified in the *Value* field. This string also describes the reason for the marker and is displayed in M/Workbench in the *Error*view during template creation (e.g. "This model is obsolete. Use model XY instead.").

During input, all values that are already used in the workspace are displayed.

Deprecation marking of models or templates has the following effects:

- References to a module or template with a deprecated mark are displayed in the code of a referencing template or module. The type of marking (None, Warning, Error) can be specified under *Window - Preferences - M/TEXT - Source Editor - Markings*. With the default setting, a warning is issued.
- By default, errors or warnings resulting from deprecation marks are not displayed in templates and models that themselves have a deprecation mark. This default can be changed under *Window - Preferences - M/TEXT - Source Editor - Markers* by checking the *Check resources with deprecated markers for referenced resources with deprecated mark*ers checkbox.
- Models and templates with deprecation markers can be searched in the workspace. To do this, use the *shortcut*&lt; Ctrl + H &gt; and select DEPRECATION as the *metadatum*under *M/TEXT - Search* by *metadata* and compare it by the operation *greater than* with a space (in the Value field).
- Models and templates with deprecated markings can be filtered out of a model search tree or template search tree. To do this, specify the *Metadata* *.Deprecation* metadata field and the *is null* operator as the metadata *query for restricting the folder contents*.

    **Cross reference.**

    For more information about the template search tree, see [The template search tree](#section_hky_mlz_1r).

<a id="section_nm3_fkm_vz"></a>

### ModelRoles

The entry of user roles can be used to determine which users the models are made available to during document editing.

To be able to select a role, M/Workbench must be connected to the server (*Server view*, *Connect* option). The selection is then made by clicking the icon .

**Note.**

The metadate is not transferred to the document, so it cannot be queried there.

<a id="section_dyj_4dt_tt"></a>

### Versioning

If M/TEXT documents are to be stored versioned on the server, the metadatum **$Metadata.Versioning** must be set to *Yes.* The saved versions will then be displayed in the M/TEXT TONIC Editor in the *Document* section under *Versions* and can be viewed and compared.

**Note.**

The metadatum is not transferred to the document, so it cannot be queried there.

<a id="section_rm3_fkm_vz"></a>

### DefaultDocumentName

Via an entry in the  **metadata $Metadata.DefaultDocumentName** this name is suggested to the user when saving a document. The user can also change this name in the *save sub-dialog*.

If the **$Metadata.DefaultDocumentName** is set with one, two or three asterisks at the end and is not changed when saving, the documents are saved under this name with consecutive numbering.

The entered *value* is interpreted as a string. In addition, you can dynamize the value by accessing data model nodes (reference point here is the top level of the data models in the document) or metadata nodes using the $ syntax. A space or two dots mark the end of the data model node. The interpretation of data model nodes is case sensitive.

**Example.**

Example:

Quote-$Metadata.QuoteId..\*.

**Note.**

The metadata is not transferred to the document, so it cannot be queried there.

<a id="section_vm3_fkm_vz"></a>

### DefaultDocumentDescription

An entry in the metadata **$Metadata.DefaultDocumentDescription** is used to set a default description on the document.

**Note.**

The metadata is not copied to the document, so it cannot be queried there.

<a id="section_zm3_fkm_vz"></a>

### InitialDataBinding

The metadata **$Metadata.InitialDataBinding** is only output in documents and not displayed in the *project.metadata* file. Its value is the fully qualified name of the template on the basis of which the document was created.

<a id="section_en3_fkm_vz"></a>

### ValidationState

The **$Metadata.ValidationState** metadata is output only in documents and is not displayed in the *project.metadata* file. Its value is *OK* if document validation is successful and *Error* if validation of data model nodes or user input failed.

<a id="section_why_lhs_jwb"></a>

### Metadata about changes in the editor

The metadata indicating what changes have been made to a document in the end-user editor are grouped in the *Editor*group. They are output only in documents and are not displayed in the *project.metadata* file. Their value is *true* if the change was made and *false* if the change was not made.

- **$Metadata.Editor.Freetext.Modified**indicates whether free text has been inserted into a document.
- **$Metadata.Editor.Models.Inserted** indicates whether a model has been inserted.
- **$Metadata.Editor.Models.Resolved** indicates whether a model has been resolved.
- **$Metadata.Editor.Models.Deleted** indicates whether a model has been deleted.
- **$Metadata.Editor.Annotations.Modified** indicates whether an annotation exists in the document.
- **$Metadata.Editor.Annotations.HasPending** indicates whether there is an annotation in the document that has not yet been closed or resolved.

<a id="section_c5x_tyx_bdb"></a>

### BlacklistViolation

The meadata **$Metadata.Editor.BlacklistViolation** is only output in documents and is not displayed in the *project.metadata* file. Its value is currently not filled in M/TEXT TONIC. The creation and checking of blacklist entries in M/TEXT TONIC works via the grammar check and semantic text analysis of the company semantics.

<a id="section_nbm_plz_1r"></a>

## User-defined metadata

In addition to the default metadata, user-defined metadata can be defined according to customer-specific requirements.

In the *Metadata* section, under *Properties*, the general defaults for the custom metadata selected on the left are configured.

| Option | Explanation |
| --- | --- |
| Properties |  |
| Value | The value of the metadata is entered here. As with the standard metadata, the value for this metadata can be fixed in the *Value* field or calculated via JavaScript code in the *Script* field. |
| Value description | A localizable description of the metadata value that is displayed on the document template and model metadata page and in the model search tree. |
| Usage | This specifies the resources in which the metadatum will be available:<br>**Template**: the metadatum is stored at the template and can be used (if searchable) to build a template search tree.<br>**Template - Apply** to Document: The metadate is stored at the template and is included in the document when the document is created. That is, it can be used in the template in data nodes or logic, or queried and modified in the document via the API using the fully qualified name of the metadata with the *$Metdata* prefix.<br>**Model**: the metadata is stored at the model and can be used (if searchable) to build a model search tree. The assignment of this metadata can be queried via the API, but it is not available in the model code.<br>**Data source**: If a *\*.datasource* resource is used for the data source of a template, metadata can be defined at this resource, which can be queried via the API before/when the document is created. This metadata can then be used, for example, to store information about the required data, which is then taken into account when the data source is created. |
| Modifiable in inheriting elements | The values of metadata defined in the *project.metadata* file are inherited by all resources of the current and child projects according to the defined usage. Use this option to specify whether the value may be changed at the respective resource or in any existing *project.metadata files* in child projects.<br>**Note.**<br>A value list defined in a *project.metadata* file for selecting a value cannot be modified or extended in child resources. |
| Searchability | Searchable metadata is stored at the resource and additionally indexed in the database. Searchable document metadata can therefore be accessed without a document being open.<br>**Please note.**<br>Metadata should only be searchable when necessary, as very large amounts of searchable metadata can have an unfavorable impact on performance.<br>**Not searchable**: The metadatum is stored at the resource, but the metadatum cannot be accessed externally. Therefore, the metadatum is not available for template or model search trees, for example.<br>**Simple search**: The metadata is stored as a name-value pair in the database.<br>**Hierarchical search** The metadata can be defined in a folder structure over several levels, i.e. for these metadata values can also be assigned to the defined folders. In the database, the metadata is stored across levels (fully qualified), e.g. Metadata.ORDNER{UNTERORDNER.NAME}. The metadata defined with **Hierarchical Search** is suitable for building hierarchical template or model search trees.<br>**Hierarchical and simple search**: This option corresponds to the hierarchical search, but the metadata is additionally stored individually in the database with name value. The individual values can then be used, for example, to filter for specific values. |
| **Details** |  |
| Type | Depending on the metadata type, different details can be configured. A distinction is made between **Text**, **Numeric**, **Date & Time and** **Boolean**.<br>For all types, detailed, type-specific settings can be made via the **Format** tab. In the tab **Validation** you can define value lists. |
| Deprecated | This option can be used to specify in the *project.metadata* file that the corresponding metadata is *deprecated* and should no longer be used. The string specified here also describes the reason for the *deprecated flag* and is displayed in the *Metadata* tab of the model or template designer, as well as when the metadata is used in a template in M/Workbench (e.g. "This metadata is deprecated. Use metadatum XY instead."). |
| Multiple | Use a checkbox to specify that the metadatum can be used multiple times in the model, template, etc. By default, it can be used only once.<br>**Note.**<br>Multiple use metadata with values can be duplicated via *Add multiple element* including the values. When deleting a multiple metadatum, you can choose whether all occurrences of the metadatum are deleted*(Remove node*) or only the currently selected metadatum*(Remove current met*adatum). |
| Hidden | Metadata defined as **Hidden**is not displayed in the editor and cannot be inserted into a document via *Insert - Data*. |
| Description | The description is used for explanation when selecting or assigning the metadatum. It is displayed in subordinate resources in the metadata area. |

**Localization of custom metadata.**

The **value description** under *Properties* as well as the **name** and **error message** under *Details - Validation* can be localized via  can be localized. If you click the **value list** as allowed value and enter values, they can also be localized.

<a id="section_gxw_klv_vfc"></a>

### Temporary metadata for formatting

The variable \*90 can be used to temporarily set a parameter for the formatting process of a document, which can be queried during formatting but is not stored persistently in the document. In some cases, this is preferable to permanently changing the parameters of an existing document for performance reasons. One use case, for example, is reprinting an existing document as a copy.

For the *variable90* API to work in TONIC, a user-defined metadata node with the name **variable90** must first be defined. The *Template* and *Insert into document* options must be set for this. The name of the data node is not case-sensitive. The data type, input format and output format are not prescribed, they only need to match the way the data node is used in the template and the input format must understand the string value sent via the API.

Once defined, *$Metadata.variable90* can be used in the template. For example, in a visibleIf condition as follows: *$Metadata.variable90 == "V90IsSet"*.

The last step is to set the value for variable90 when printing. If you are using the integration adapter, the call looks like this:

```xml
<http://your.server.com>/mtext-integration-adapter/document/(DocumentName)/print?destination=
    pdf&mtext.printConfiguration.variable90Print=V90IsSet
```

The setting of the *variable90Print* configuration property has no effect if the *variable90* metadata is not defined in the template.

<a id="section_ujy_mlz_1r"></a>

## Document template metadata

In the document template *metadata* tab, you can see the default and user-defined metadata defined for the project listed. Provided they are configured accordingly, you can customize metadata values for the document template and - if the metadatum is defined accordingly - use them multiple times.

The metadata deserve a special attention

- **Versioning**, which you use to specify that all documents created based on this document template are versioned, and
- **Editor/DefaultDocumentName**, which allows you to specify a default name for the documents created based on this document template - but which can be customized at runtime.

**Note.**

For the user-defined metadata, the descriptions are additionally displayed on the right for targeted selection.

<a id="section_d45_h4d_ndb"></a>

## Implementation of workflows

Metadata can be used to control the assignment of documents to different employees in a predefined sequence, i.e. to map a kind of workflow by making the document available to different editors on the basis of its data. This does not replace workflow control via a full-fledged workflow system, but it can cover simple scenarios. The metadata described can also be used for integration into a standalone workflow system by querying it via the M/TEXT Java API.

The most commonly used metadata here are **Assignee** and **GroupAssignee**, which are assigned the GUID of a specific user or user group (role). As a result, the document automatically appears in the user's virtual **mailbox** or **group mailbox** folder, which is displayed by default in the standard interface or can also be loaded via the API.

In principle, however, all searchable metadata can be used for document control.

The value assignment to the metadata, which is used to control the workflow or the assignment of the next work step, is usually performed via application-specific *action scripts*. These are either triggered by the user in the guide or executed automatically when a document is opened/closed in the editor. They can be implemented to be available according to the current document state, which is determined by the value of the **State** metadatum. The possible states can be freely selected, but it is recommended to define them company-wide in a parent *project.metadata* via a value list *.*

<a id="section_hky_mlz_1r"></a>

## The template search tree

The template search tree is developed within M/Workbench and is used to provide the user at runtime with exactly the document templates that are appropriate for his current work situation.

In order to implement this task as clearly as possible, the basic conceptual idea is to define a comprehensive template search tree for the entire workspace, which can be designed using the metadata of all projects in such a way that the selection of templates offered is dynamically adapted at runtime and corresponds exactly to the needs of the specific work situation.

**Note.**

- To keep the complexity as low as possible, it is also recommended to manage the metadata in a superordinate project for all projects and to define only as much metadata as is necessary for the purposeful organization of the templates and models.
- When the template search tree is opened on a client that uses a local derby cache, all projects that contain the definition of a template search tree with localized resources are automatically transferred to the cache. This can cause a delay. Therefore, we recommend using only one template search tree in a base project. An option could also be to pre-install the client cache so that the resources only need to be updated and not completely re-transferred when the user first opens the dialog in the work session.

Nevertheless, it is possible to further specify this general template search tree by one search tree per project. In the M/TEXT user interface, the templates of the individual template search trees are then displayed in combination.

<a id="section_iky_mlz_1r"></a>

### Creating a template search tree

1. To create a template search tree, select the project and choose *New - Other*... from the menu or context menu. - *M/TEXT Application design - Template* search tree.
1. In the subsequent dialog, select the project to which you want to assign the search tree. All projects for which no template search tree has been defined yet are suggested. The previously selected project is preselected.
1. Click *Finish*.

    The template search tree editor is opened for further definition. At the same time, the template search tree is created under the fixed name **templatetree.mst** in the root directory of the project.

<a id="section_nky_mlz_1r"></a>

### Automatically generate subfolders and template list (metadata-based)

The dynamic compilation of the folder contents is done using the metadata of the document templates. The folder structure of the template search tree results from the metadata selected in the *Metadata Hierarchy* field. The metadata higher up form folders higher up in the structure.

You can use the *Metadata Query* field to restrict the contents of the folders via certain conditions.

This approach has the consequence that it is not necessary to define the folder tree.

**Note.**

You can use the **TemplateRoles** metadata to link the dynamic selection of templates to the roles defined in M/USER.

The metadata hierarchy you create here maps the structure of the folder tree at runtime. You can create the metadata hierarchy on different folders, e.g. directly on the root folder Templates or on possible subfolders that you can define in the Folder Tree area.

The names of the folders generated by the metadata hierarchy correspond to the names of the selected metadata elements in each case.

All metadata defined as *searchable* in the project metadata and valid for the current project are available. (The standard metadata *Assignee* and *State* cannot be used in the template search tree as they are only defined as *searchable* in the document.)

The *Leave folder empty (suppress display of contained resources)* option causes templates to be displayed only within the folders in which they reside during template selection at runtime. By default, all templates located within a folder are also displayed at the same level as the folder.

An exemplary implementation of a hierarchical search tree and the prerequisites can be found in the [Structured model search tree (Hierarchical metadata)](32-integration-into-a-superordinate-workflow.md#section_l54_5jp_rz). The example describes the creation of a building block search tree, but can be transferred to template search trees.

**Example.**

The following templatetree.mst file defines that the template search tree is built using the two metadata **Division** and **Field**.

At runtime, the top level of the template search tree is formed from all values of the **Division** metadatum:

The next level of outline is built using the **Field** metadatum:

You can restrict the template selection that is found via the metadata and inserted into the template list by specifying conditions for the values of the metadata that the found values must match.

**Note.**

Below the query list you can see the syntax of the currently selected query displayed.

| Function | Explanation |
| --- | --- |
|  | Use this selection to add a condition for the values.<br>That is, either direct conditions can be defined, or AND- or OR-linked conditions.<br>For the input of a condition the fields *Field*, *Operator* and *Value* have to be agreed. |
| Field | Under *Metadata field*you select a metadata field via the icon  icon to select a metadata field: |
| Operator | Via the arrow you get to the dropdown menu with the following options for the operator between metadata field and value: |
| Value | The agreed value is entered manually. |

<a id="section_pky_mlz_1r"></a>

### Test template search tree

Metadata-based template search trees can be tested using the *Template Search Tree* view.

To do this, select *Window - Display View -* Other... from the menu. - *M/TEXT - Template* search tree.

The *Template* Search Tree view shows all template search trees defined in the workspace with the assigned templates as well as an overview of the resulting metadata with their values.

**Please note.**

The view takes into account the roles of the currently selected test user. When you switch between test users and refresh the Template Search Tree view each time, you can see which templates are available for that user.

<a id="section_oky_mlz_1r"></a>

### Creating template list manually (statically)

In the *Folders* area, create all the folders that you want the user to be offered at runtime. Then select a folder on the left whose contents you want to define here.

The folder contents agreed for the parent folder *Templates*are offered for all folders at runtime, the folder contents agreed for subordinate folders only for the specific folder in each case.

<a id="section_sk5_y3b_kcc"></a>

#### The Folder tree

The folder tree on the left side of the dialog is used to manually compile the folders as they are also seen at runtime when creating new documents. On the right side, the contents of the folder selected on the left are defined separately.

**Note.**

When dynamically assembling folder contents via metadata, it is not necessary to define the folder tree, as a folder structure is automatically built up via the metadata hierarchy.

<a id="section_tk5_y3b_kcc"></a>

##### Describe folders

To add a description to the folder, simply click in the Description column next to the folder name.

<a id="section_uk5_y3b_kcc"></a>

##### Localize folders

Both the folder names and their description can be localized. To localize the folder description, click in the field to the right of the folder name and press .

<a id="section_xm4_gyy_2zb"></a>

## The document search tree

Document search trees are used to make specific documents available in the Standard UI. In M/Workbench, metadata and user rights are used to define which documents are offered to the user. For this purpose, a document search tree is created and configured in the *Configuration* project under the name **documenttree.dst**.

<a id="section_ym4_gyy_2zb"></a>

### Create document search tree

To create a document search tree, select in menu or context menu: *New - M/TEXT Application Design - Document Search Tree*.

The document search tree editor opens.

On the left side you create the folders, for each of which on the right side the criteria for the displayed documents are defined.

Using the toolbar and the context menu of the folder tree you can create (), delete (), move up () and down (), or even rename them.

**Notes:.**

Folders are created on only one level.

The folder names and descriptions can be localized:

- The localization of the name is done either in the dialog when creating the new folder or by &lt;F2&gt; and . .
- To localize the description, click in the description field and select . .

<a id="section_zm4_gyy_2zb"></a>

### Document selection

The *folder content of* a selected folder is restricted via metadata and via user roles.

<a id="section_vk5_y3b_kcc"></a>

#### Filtering documents via metadata

In the upper part of the dialog the selection of documents is defined by metadata.

Click in the *Operation* area to activate the query.

The conditions defined here specifically restrict the folder content.

Below the query list you can see the syntax of the currently selected query displayed.

| Function | Explanation |
| --- | --- |
|  | This selection is used to add one of the following three conditions.<br>The condition itself is defined via *metadata field*, *operator* and *value* and can be refined via further AND or OR conditions. |
| **Metadata field** | Select a metadata field using the  icon to select a metadata field:<br>**Please note.**<br>A **Document Property** can be used to filter the document selection by a user name or user attribute. For more information, see VALUE. |
| **Operator** | The arrow takes you to the drop-down menu with the following options for the operator between metadata field and value:<br>**Note.**<br>If you filter by a **Document Property**, only the options '=' and '!=' are available here. |
| **Value** | The agreed value is entered manually.<br>Strings as well as nodes coming from data providers and combinations of them can be specified. Available data providers are $CurrentUser, $Roles and $Users. To indicate that the data node name is completed, enter two dots "..".<br>**Example.** |
| **Description** | The description is displayed next to the folder at runtime. It can be localized. |

<a id="section_wk5_y3b_kcc"></a>

#### Filter documents by user roles

In the lower area of the folder *content*, the documents of the folder are selected by user roles.

Click on to select one or more from a list of M//USER roles. This way, at runtime, the folder is displayed only to users who have permission for the selected role.

[Text Administration chapter index](README.md)
