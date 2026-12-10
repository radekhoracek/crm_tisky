<a id="section_pkd_cmw_nvb"></a>

# Integration into a superordinate workflow

<a id="section_v4h_b5z_jw"></a>

## Metadata definition at the template

This example describes the general definition of metadata on a template.

<a id="section_h5q_3hd_sz"></a>

### The requirements

The documents created from the templates of a project should

- use as **document language**, the language that is passed in the data source,
- receive the **status** *Created* after the document has been *created,*
- be displayed in the **inbox of** the user who created the document,
- be displayed in the **group mailbox** of the *department manager*, and
- **not be versioned**.

The templates should be available only to the members of the role *Business User* and *Department Manager.*

The document type with consecutive numbering should be suggested to the user as the **default name** when saving the document.

By default, the document should be provided with the **description** *Document type and First and last name of the addressee*, which is passed in the data source.

<a id="section_g2z_ss4_rz"></a>

### The implementation

**The following elements are prepared:.**

- a **data model** defined in the template, into which the data from the data source is mapped (in the following example, the data model **Customer** with the nodes *document language*, *first name* and *name*).
- a data source **DataSource** with values for the data model **Client***(documentLanguage*, *firstname* and *name*).
- a mapping of the **DataSource** to the **Client data model**.
- a **user-defined metadata** available in the template and in the document, pre-populated in the templates with a document type name ( *DocType* in the following example).

1. The document language is formed by JavaScript from the node *documentlanguage* in the data model **customer**. If the node does not exist or is empty, the default *ENG* is set.
1. For the **State** metadata, a list of possible values is created and *Created* is set as the initial value.
1. As **Assignee** *&lt;Current User&gt;* is selected from the list of users defined on the server.
1. The **GroupAssignee** is set from the list of roles defined on the server.
1. To make the template available only to users with the role of *Department Manager* and/or *Business User*, the **TemplateRoles** metadatum is assigned the roles of *Department Manager* and *Business User* from the list of roles defined on the server.
1. The default name of the document when saving should be the document type entered at the template with consecutive numbering. This is defined via JavaScript.
1. The default description consists of the document type entered in the template and the first and last name of the customer. It is also defined via JavaScript.
1. The metadata defined in the *project.metadata*file is inherited with its values by the resources in the current and referencing projects. Thus, if a template is created in one of these projects according to the above example definition, it will automatically have the metadata and values defined in the *project.metadata* file.
1. The metadata *ModelRoles* is not displayed here, because it is only used in models, not in templates. So the display is always related to the resource type.

    Metadata whose values were taken from the *project.metadata* file are displayed in normal font, metadata changed or calculated in the resource are displayed in bold font.
1. A template-related document type is now assigned to the *DocType* metadata at the template.

    This also automatically changes the values of the *DefaultDocumentName* and *DefaultDocumentDescription* metadata, since these values are calculated from the value of the *DocType* metadatum.
1. In a template, the values of the metadata stored in the document can be accessed via `$Metadata.metadatenname` and these values can also be output in the document.
1. When saving the document in the M/TEXT TONIC user editor, the predefined document name is suggested to the user.
1. The description of the saved document corresponds to the evaluation in the JavaScript at the *DefaultDocumentDescription* node.

<a id="section_osy_zp5_rxb"></a>

## Document requiring approval

This example shows how a simple approval workflow can be implemented in M/TEXT TONIC.

<a id="section_a2x_bzv_rxb"></a>

### The requirements

A document may only be printed if it has been approved by the superior.

The clerk should have an action link **Forward to superior - for approval** in the guide.

The superior should then have the document in his or her inbox and either send the document to the client or return it to the clerk via an **Approve** dialog.

<a id="section_b2x_bzv_rxb"></a>

### The implementation

**The following elements are prepared:.**

- a custom metadatum **Creator** available in the template and in the document
- a value list for the metadatum **State** with the values *Created*, *ToBeApproved* and *Finished*
- a user interface configuration in which the buttons and menu items for printing have been removed

1. In the template metadata, assign

    - the value *Created* to the metadatum **State**,
    - the value *&lt;Current User&gt;* to the **Assignee** metadatum.
1. Create an action link that is only visible when the **State** metadatum has the *Created* value.

    This action link

    - assigns the superior of the clerk to the **Assignee** metadatum,
    - assigns the *ToBeApproved* value to the **State** metadatum,
    - stores the GUID of the current user in a custom metadatum **Creator** and
    - saves and closes the document.

    The *action script* looks like this:

    ```
    $context.setDataValue($Metadata.Assignee, $CurrentUser.ReportsTo.guid.valueOf());
    $context.setDataValue($Metadata.State, 'ToBeApproved');
    $context.setDataValue($Metadata.Creator, $CurrentUser.guid.valueOf());
    $context.save();
    $context.close();
    ```

    In all documents that have the *Created* status, the action link is displayed in the user editor. With one click, the metadata is set according to the specifications. The document is then automatically displayed in the virtual folder *Mailbox* of the supervisor.
1. Create a local datamodel node **ApproveDocument** with a list of values *Approved* and *Rejected*. This selection should be offered to the superior in a modal dialog.
1. Add this datamodel node to a field group in the *User Interaction* area and give the field group an ID (e.g. **DocumentAppovalDialog**). The field group will then be displayed in a modal dialog opened via an action link (see 5.).
1. Create another action link that is only visible if *$Metadata.State == 'ToBeApproved' && $CurrentUser.valueOf() == 'boss';*.

    This action link initially opens the datamodel node **ApproveDocument** in a modal dialog. If the superior has approved the document, it is to be forwarded to the OMS. If he does not approve the document, it will be returned to the clerk, who will see it in his virtual mailbox. The script for this action link is:

    ```
    if($ApproveDocument == 'Approved'){
      $context.setDataValue($Metadata.Assignee, '');
      $context.setDataValue($Metadata.State, 'Finished');
      $context.print('OMS');
      $context.save();
      $context.close();
    }
    if($ApproveDocument == 'Rejected'){
      $context.setDataValue($Metadata.Assignee, $Metadata.Creator);
      $context.setDataValue($Metadata.State, 'Created');
      $context.save();
      $context.close();
    }
    ```

**Gut zu wissen...**

|   |
| --- |
| - You can also allow document annotations in your document workflow. Users can then leave annotations in a document to draw the attention of subsequent users (e.g. superiors) to specific text passages. Use the metadata **$Metadata.Editor.Annotations.HasPending** to query whether all annotations have been closed / completed and the document can therefore be printed.<br>&nbsp;&nbsp;&nbsp;&nbsp;Example: Hide an action link for sending until all annotations have been completed by entering when in the *Visible if* property of the action link:<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;$Metadata.Editor.Annotations.HasPending == false<br>&nbsp;&nbsp;&nbsp;&nbsp;``` |

<a id="section_l54_5jp_rz"></a>

## Structured model search tree (Hierarchical metadata)

This example describes how to create a structured model search tree that provides plain text models. Dynamic template search trees are built in the same way using metadata.

<a id="section_kxr_c3d_sz"></a>

### The specifications

Users are to be provided with plain text models in the document. The selection of the plain text models is to be done via a structured search tree that is built up dynamically, here in the example the claims processing of an insurance company.

<a id="section_j4y_c3d_sz"></a>

### The implementation

1. A basic node **Processing**is defined with the usage type *Model*. Since the value of the node is to be different in the respective models and can also occur several times in a model, the options *Modifiable in inheriting elements* and *Multiple* are set.

    The searchability is set to *Hierarchical search*, the structure for the display should be hierarchical.
1. Below the node the node *Product* and below Product the node *Service* is defined. Both nodes inherit the properties of the base node *Editing*, Usage and Searchability are not changeable in the subnodes.

    These subnodes should also have different values in the respective models and should also be able to occur more than once in a model, so the *Modifiable in inheriting elements* and *Multiple*options are set.

    In contrast to metadata defined with *Not searchable* or *Simple search*, values can also be assigned to folder nodes when **Hierarchical search** is selected.
1. Since all nodes have been defined as multiple nodes, they can be added and assigned values as often as desired in the models at each level.
1. The display of the models in the document is based on a metadata-based model search tree. The hierarchical metadatum **Machining** is selected as the metadatum on the basis of which the search tree is to be built up dynamically.

    The system generates a *Metadata.Processing{Product.Service}(Hierarchical)* entry from this selection, thus listing all subnodes defined under the hierarchical metadatum **Processing**.
1. When the model search folder is called in the document, the folder structure is automatically generated from the values defined in the models in this metadata.

    Under the folder structure, the models contained in the respective folder are displayed. If the user moves the mouse pointer over a model, a preview of it is displayed in the document. If he clicks on it, the model is inserted into the document.

    **Note.**

    The procedure explained here corresponds to the procedure for setting up a dynamic template search tree. The metadata must then be defined for use in templates and set in the *templatetree.mst* resource for building the search tree.

<a id="section_ysn_lwt_rp"></a>

## Define metadata for data sources

For complex use cases where OM-Adapter or access via M/TEXT API needs to parse the data sources assigned to a template, data sources can also be defined as external resources/files. This allows domain-oriented metadata to be defined for the data source objects. This allows additional information beyond the data source name to be returned, enabling the calling application to retrieve the correct data. External data source objects are mainly used in the development of generic data retrieval modules.

<a id="section_b5n_lwt_rp"></a>

### Defining external data sources

A Wizard is available for defining an external data source. Proceed as follows:

1. Select a project.
1. From the menu, select *File - New - Other*... - *M/TEXT Data modeling - Data source* or in the *context* menu New - Other... - *M/TEXT Data modeling -* Data source.
1. Enter a container name or select it via *Browse*.
1. Enter the name of a new data source and confirm with *Finish*.

The data source editor opens.

Under *Metadata*, all metadata of the current project or the linked projects are displayed for which the use *Data source* was selected when defining the metadatum.

Use *Value* here to adjust the metadata so that the information required for data selection is returned to the application.

[Text Administration chapter index](README.md)
