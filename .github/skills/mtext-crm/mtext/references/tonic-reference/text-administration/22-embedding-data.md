<a id="section_tj3_mvw_jhb"></a>

# Embedding data

This chapter will show how to implement the inclusion of data in a document template.

<a id="section_zk3_mvw_jhb"></a>

## Insert address data into a letter

This example shows how to automatically include data in a document template.

<a id="section_gm3_mvw_jhb"></a>

### The requirements

- The data in the address field of a letter should be filled automatically from a data source.

<a id="section_kn3_mvw_jhb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter containing a static container for the address (see [Creating a layout for a letter](20-define-layouts.md#section_ey1_cv4_jhb) and [Including layouts in the document template](20-define-layouts.md#section_rft_jsx_43b)).
- Data model and data mapping for an address.
- Test data that matches the data model and mapping.

1. Open the document template of the letter.
1. In the *Data* view, add a *data* definition using the button *(Add data definition*) button to add a data parameter.
1. In the following dialog, enter **Address** as the name.
1. In the fields for *data model*and *data mapping*, enter the paths to the corresponding data model or mapping (e.g. **\\Allgemein\\DataModels\\Address.datamodel** and **\\Allgemein\\Mappings\\Address.mapping**).
1. Specify the name of the passed *data* source as the data source.

    The entry of the Name field is automatically entered as data source. If this is not the name of the data source, the entry must be overwritten.
1. To test the data supply in M/Workbench, a test case is created. Add a test case in the views *data* in the upper row via the button *(Add* test case). In the dialog that follows, assign it a name that is as meaningful as possible and select the path to a data source with suitable content as the address of the data source. Confirm with *OK*.
1. Now focus on the static container for the address in the content window and select the corresponding data model nodes in the context menu via *Insert - Data*.
1. To prevent the paragraph containing the street from being wrapped at the end of the line, focus on this *paragraph* in the *structure tree*and select the button in the *Properties*view in the *Advanced* tab under *Applied Styles*  *(Add style property)*. Select the *Allow Line Wrapping*property and set its value to *No.*
1. Now, if the length of the line in this paragraph is exceeded, an error will be issued. To avoid this, change the value of the *Horizontal Overflow* property of the static container. To do this, focus on the static container "Address" in the *structure tree* and in the *Properties* view, on the *Advanced* tab, under *Applied Styles*, select the button  *(Add style property)*. Select the *Horizontal Overflow* property and set its value to *Truncate*.

    This will truncate the content of the paragraph that extends beyond the width of the container.
1. The address field of the letter will now be automatically populated from a data source and displayed correctly.

**Good to know...**

|   |
| --- |
| - It makes sense to set up different test cases with as different a data basis as possible. This way, you can immediately see what effects the different data has on the document template. For example, for a test case on the address, you can create a test case with a particularly long street name.<br>- Using the icon  icon in the toolbar can be used to switch the design mode on and off. In design mode, the data model nodes that have been inserted into the document template are displayed. If the design mode is switched off, the WYSIWYG mode is active, under which the values of the data model nodes of the active test case are displayed.<br>- The template selection dialog now displays the list of data sources required by the template in the template details area. It is possible to assign files from the file system to the data sources and use them during document creation.<br>- You can jump directly from the template *data* view to a data model to edit it. To do this, select *Edit data definition* in the context menu of a child node.<br>- Use the *$Data model node* syntax to access the value of a data model node. A value can also have a description. For this the data model node must be defined with the possible values *value list* or as *value list from data model* nodes, whereby here the data model nodes must be metadata nodes. Then it is possible to access the description of the value using the JavaScript function *valueDescription()* .<br>&nbsp;&nbsp;&nbsp;&nbsp;In order to include the description of the value in a template, a local data model node must be created that references the description, since it is not possible to enter JavaScript functions in the TONIC element *data*.<br>&nbsp;&nbsp;&nbsp;&nbsp;Also note that local data model nodes are computed at the point of their definition. Accordingly, localization is also based on the location of their definition, and thus does not necessarily correspond to the language setting at the location where a node is referenced.<br>&nbsp;&nbsp;&nbsp;&nbsp;For more information about the JavaScript functions in M/TEXT, see the online documentation, which can be found in the **/target/bin/API/mtextJsDoc** folder after successful assembly or on kwconnect. |

<a id="section_mq5_4mv_lhb"></a>

## Insert fields for manual data entry

This example shows how to create an input dialog for the date in a document.

<a id="section_cs5_4mv_lhb"></a>

### The requirements

- The clerk should be able to enter the date of the letter to which a letter refers at a predefined position in the reference line.

<a id="section_ht5_4mv_lhb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter that includes a static container for the reference (see [Creating a layout for a letter](20-define-layouts.md#section_ey1_cv4_jhb) and [Including layouts in the document template](20-define-layouts.md#section_rft_jsx_43b)).

1. Open the view *Data* in the document template.
1. Since the date of the last letter received is not to be included as a node in any of the (subject) data models already present in the system, a local data model node is introduced that is used only within the template. Add this in the views Data using the button *(Add data definition*) button.
1. In the following dialog, give the local data model node the name **YourWriteFrom**. Do not specify an associated data model and select as *type*: *date and time*.
1. Use the *Format* tab to shorten the date input format from the data source to a pure date specification and select the value *Date* for the output format in the *Date/Time* field.
1. Confirming the input creates a new local data model node **YourWriteFrom**. Give it a value in the **Data** view for testing purposes.
1. Focus the static container *Reference* in the content window or via the *structure tree*. In the first paragraph, enter the name of the field to be filled in manually by the clerk: **Your letter from**.
1. In the second line, the corresponding local data model node is to be inserted. To do this, focus on the line and use the context menu *Insert - Data* (or the shortcut &lt;Ctrl&gt; + &lt;space&gt;) to select the associated data model node. The check mark at the field *Editable* must be set, otherwise the data model node cannot be filled "inplace" by the user department.
1. The date can now be selected in the user editor.

**Good to know...**

|   |
| --- |
| - Local data model nodes or parameters are either of the type *Text, Numeric, Date, Boolean* or they are of the type of a data model, e.g. of the type Address data model.<br>- Setting the *Editable* flag only causes the data model node to be editable "inplace", i.e. at the point where the output occurs in the document. Even without setting this flag, the data model node is editable via the data input area (if it is included there).<br>- The editability of the data model node can also be changed afterwards. To do this, the data model node *Data* is focused in the structure tree. In the *Properties*view in the *Advanced*tab, the value of the *Editable* field can be set to **true**.<br>&nbsp;&nbsp;&nbsp;&nbsp;However, a data model node that has been defined as editable cannot be filled at runtime if corresponding INPUT rights are *denied*. For more information, see [Assign permissions](30-assign-permissions.md#section_yzl_mtr_rhb).<br>- To insert data into a template, the selection *Insert - Data* can be used via the context menu or the shortcut &lt;Ctrl&gt; + &lt;space&gt;. |

<a id="section_o55_4mv_lhb"></a>

## Inserting content links to data model nodes in user interaction

This example shows how to create a data entry window in the user editor.

<a id="section_sv5_4mv_lhb"></a>

### Requirements

- The date of the last letter received should be able to be filled in by the clerk in the M/TEXT TONIC editor in a separate data entry window (see [Data input area](13-interactivity.md#section_a2t_jkp_fdb)).
- The clerk should be guided through the *guide* (see [Guide](13-interactivity.md#section_zdt_jkp_fdb)).

<a id="section_mx5_4mv_lhb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter containing a static container for the reference (see [Creating a layout for a letter](20-define-layouts.md#section_ey1_cv4_jhb)and [Including layouts in the document template](20-define-layouts.md#section_rft_jsx_43b)).
- A local data model node **YourLetterFrom**, which is inserted in the static container **Reference** (see [Insert fields for manual data entry](#section_mq5_4mv_lhb)).

1. Open the document template.
1. In the document template, in the *structure tree*, focus on the *document*and add a user interaction using the context menu *Insert - User Interaction*. This appears in the structure tree and in the user interaction designer.
1. Open the user interaction designer via  in the toolbar.
1. The data input area is located in the lower part of the user interaction designer. Add a new data input field here using the context menu on the document name with *Insert field*. In the following dialog, select the data model node **YourWriteFrom**. At runtime, a user can now enter the corresponding date either in the data entry area or at the corresponding location in the document.
1. Focus on the data entry field and name it in the *Properties* view in the *Advanced* tab using the *Name* field (e.g. **Date of last** letter received). The label will appear later in the M/TEXT TONIC editor and should therefore be as meaningful as possible.
1. The upper area of the User Interaction Designer is used to populate the *Guide* for the M/TEXT TONIC Editor. Insert a content link here using the context menu on the document name with *Insert content* link.
1. Focus on the content link and enter a *name* in the *Advanced* tab of the *Properties* view, e.g. **Enter date of last letter received**.
1. Select the *data model node* **YourWriteFrom**again here in the *Data* model node entry. If the entry is clicked in the M/TEXT TONIC editor when the document is created, the data model node defined here will be focused in the data entry area.
1. In the user editor, the date can now be entered via the field created.

**Good to know...**

|   |
| --- |
| - In the toolbar, the User Interaction Designer is displayed via the icon *(Show/hide user interaction* designer) icon to show or*hide* the user interaction designer.<br>- For the sake of clarity, individual data input fields can be combined into field groups by creating a field group in the User Interaction Designer via the context menu into which individual data fields can be inserted.<br>- For the label of a data input field: If you leave the *Label* value empty, the label set in the data model node will be used for display in the user editor. |

<a id="section_k4p_zg3_thb"></a>

## Insert content link for free text input

This example shows how to create a link from the *guide* to the free text input area.

<a id="section_e1q_zg3_thb"></a>

### Requirements

- A user is to manually enter free text in a designated area in the M/TEXT TONIC editor at runtime. He should be guided through the *guide* (see [Guide](13-interactivity.md#section_zdt_jkp_fdb)).

<a id="section_wfq_zg3_thb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter, which contains a container for free text (see [Creating a layout for a letter](20-define-layouts.md#section_ey1_cv4_jhb) and [Including layouts in the document template](20-define-layouts.md#section_rft_jsx_43b)).
- The container for free text is freely editable at runtime (see [Assign permissions](30-assign-permissions.md#section_yzl_mtr_rhb)).

1. Open the document template.
1. In the *structure tree*, focus on the container that is intended for free text and has the corresponding editing rights. Enter free **text** as the *ID*in the *Advanced* tab of the *Properties* view in order to be able to refer to the container from the user interaction.
1. To be able to create the *guide entry* that will guide the user at runtime, a new user interaction is created. Focus on the *part* containing the container **free text** in the *structure tree* and select *Insert - User interaction* in the context menu.
1. To create the *Guide* entry, select *Insert content link* in the *user interaction* in the upper *Guide* section in the context menu on the document name.
1. Focus on the content link and enter Enter free text as the *name*in the *Advanced* tab of the *Properties* view.
1. In the *Linked content item ID* entry, enter the ID of the container, free **text**. By clicking on the Guide entry at runtime, the focus in the M/TEXT TONIC editor jumps directly to the free text area.

**Good to know...**

|   |
| --- |
| - In the toolbar, the *user interaction* is activated via the icon *(Show / Hide User Interaction Designer*) icon to show or*hide* the user interaction.<br>- A user interaction can be created on the *document* itself. However, it makes sense to define a separate user interaction on the *part* if this is to be outsourced to a reusable model. If the user interaction is defined directly in the model, it does not need to be recreated in each referencing template.<br>- Within the Guide designer, there are several areas that relate to the document template itself and referenced modules or parts. In this example, there is only the Letter template area.<br>- You can mark the location in the document intended for free text, for example by entering the text \[Free text here\] in the free text container. In this case, use the *Select content on call-up* property for the content link. This will select the entire text \[Free text here\], allowing the user to directly enter their free text and overwrite the existing text.<br>- To specify a specific initial processing position in a document within the user editor, create a content link. To do this, use a content link that points to the corresponding position in the template and set the property [Run on open](36-reference.md#Eigenschaft_BeimOeffnenAusfuehren) to *Always*. |

<a id="section_xph_d1j_1kb"></a>

## Validate data entries

This example shows how to validate data input in a document and output an error accordingly.

<a id="section_i5h_d1j_1kb"></a>

### Requirements

- During document creation, an error is to be output if the document is to be sent by e-mail, but no e-mail address of the customer is available.

<a id="section_eyh_d1j_1kb"></a>

### The implementation

**The following elements must be prepared:.**

- A document template of a letter
- A data model **Letter**, which contains the child data model **Address** and in it the node **EMail**.
- An output control that contains the output targets **Print**, **Archive** and **Email**. The document is assigned to an output target only if the corresponding metadatum **OMS.Print**, **OMS.Archive** or **OMS.Email** has the value *true* (see [Finalization of a document](25-designing-action-links.md#section_plq_zg3_thb)).

The definition of validation rules for multiple data model nodes is done as a JavaScript expression to *Parts*. Validation can involve data models that are accessible in the Part. Global data such as *$document* and *$root* can also be included.

1. Open the document template.
1. Create a part around the **Letter** section by focusing on the *section* in the *structure tree*and selecting *Logic/Part*from the context menu.
1. In the *structure tree*, add a *user interaction* to the *part* using the context menu.
1. In the *Data* section of the User Interaction Designer, insert two field groups that contain the shipping options and some customer data, including the email address, respectively. Also, add content links in the *Guide to* draw the user's attention to the data entry area (for implementation, see [Inserting content links to data model nodes in user interaction](#section_o55_4mv_lhb)).
1. Focus the *part in* the structure tree and add the following expression in the *Properties* view under *Advanced* at *Validation*:

    ```
    if($Metadata.OMS.Email == true && $Brief.Adresse.EMail == ""){
    throw validationError($Brief.Adresse.EMail, "Bitte fügen Sie eine E-Mail-Adresse
    ein, um das Dokument per E-Mail zu versenden.");
    }
    ```
1. In the user editor, the error message will now be displayed in the *guide* and at the data model node **$Letter.Address**.Email in the *Data* section if the value of the  **metadata $Metadata.OMS**.Email is *true* and at the same time the data model node **$Letter.Address.Email** is empty.

**Good to know...**

|   |
| --- |
| - Validation rules that apply only to a single data model node are specified in the data model (see [Node validation](37-define-data-models.md#section_pkg_nlz_1r)).<br>- The<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;validationError(targetElementId, message)<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;function informs the user about violated validation rules at the *targetElementId* element with the *message* message. This can be either a data model or the ID of an element of the document model. After closing the dialog in the user editor, the *targetElementId* element is focused.<br>- The user interaction designer is activated via the button *(Show / Hide User Interaction Designer*) button in the toolbar.<br>- All scripts used in the context of the template can be found and edited in the *Scripts* tab of the designer. The tabs can be found at the bottom left of the Designer. |

<a id="section_off_cqk_3sb"></a>

## Inserting formatted text from previous systems

This example shows how text that has been entered and formatted in a pre-system can be inserted into M/TEXT TONIC documents.

<a id="section_xlf_cqk_3sb"></a>

### The requirements

- Text from a pre-system is to be transferred with all formatting into a document template.

<a id="section_jrf_cqk_3sb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter
- A data model **$Dynamic** with a data model node **$Dynamic.Text**, which takes the text from a pre-system. The output of the data model node must conform to the TONIC XML format. The first element must be a *ContainerPart* or *ParPart*.

    In this example, the following content is used:

    ```xml
    <ContainerPart>
        <Par>
            <Span> <Text>herzlichen </Text> </Span>
            <Span>
                <Style> <FontStyle>bold</FontStyle> </Style>
                <Text>Glückwunsch</Text> </Span>
            <Span>
                <Text> zur Geburt Ihrer Tochter, </Text>
                <Data>$Brief.Adresse.Anrede</Data>
                <Text> </Text>
                <Data>$Brief.Adresse.Nachname</Data>
                <Text>!</Text>
            </Span>
        </Par>
    </ContainerPart>
    ```

1. Open the document template.
1. Open the *Data* view and add the **$Dynamic** parameter using the button *(Add data definition*) button.
1. Add a model to the *Body* container in the structure tree (context menu *Insert -* Model).
1. In the dialog that opens, switch to the *Dynamic Content* tab.
1. Select the **$Dynamic.Text** data model node here.
1. The content of the data model node is now displayed in the content window and in the structure tree as if it were the "normal" content of a model, but it cannot be changed in M/Workbench. In the user editor the content is editable if the user has the editing rights in the corresponding part of the document. Editing resolves the model reference in the same way as editing a "normal" model reference would. No editing rights can be defined in the data content, but you can enclose the model reference with an additional model if necessary and define the access rights there accordingly.

**Good to know...**

|   |
| --- |
| - For detailed information about the structure of the TONIC XML format in the incoming data, please refer to the "Reference" section under [Dynamic content](36-reference.md#Eigenschaft_DynamischerInhalt). |

<a id="section_xp2_fpz_4tb"></a>

## Insert model selection

There are models that are often selected together by the user because they belong together thematically. M/TEXT TONIC provides a convenient way to select one or more models (or parts) from a selection in the data entry area (AND selection). It is also configurable that from a selection of models only one may be selected (OR selection). This example shows how to configure a simple selection.

<a id="section_pcf_fpz_4tb"></a>

### The requirements

- In the data entry area of a template, the models (A), (B) and (C) should be selectable via checkboxes.
- Selected models are to be output in the document.
- Model (A) should be preselected.
- Data input fields that a model contains should only be displayed if the model is selected.

<a id="section_qcf_fpz_4tb"></a>

### The implementation

**Prerequisite.**

The following elements must be prepared:

- Document template
- Thematically related models (A), (B) and (C)

1. Open the document template.
1. Insert a *selection* into a container (context menu *Insert - Selection*).
1. *Drag and* drop the three models (A), (B) and (C) into the *selection*(alternatively: context menu *Insert -* Model).
1. Focus the *selection* in the structure tree. Enter a *name* in the *Properties* view (in the example *Select* your models). This will be displayed in the user editor.
1. Model (A) should be preselected in the user editor. Focus on it in the structure *tree* and open the Properties view. Select the value **Yes** under *Selection - Pre-selected*.
1. To ensure that the models in the user editor have a name, make sure that the *part* within the models has a value in the *Name* property. This can be localized so that it adapts to the language of the user or the document.
1. The user editor will now display a selection of the three models with model (A) preselected.

**Good to know...**

|   |
| --- |
| - Instead of a selection over several models, the selection can also be created over simple parts.<br>- To create an OR selection where only one model / part can be selected from the selection, focus the *selection* in the structure tree and select the value *Only one*can be selected in the *Properties* view under *Selection - Condition.*<br>- An element of the selection that has the value **Mandatory** under *Selection Membership - Preselected* is not displayed in the selection in the User Editor.<br>- You can also move parts or models that already exist in a template to a selection by focusing on them in the structure tree and choosing Logic - Selection. |

[Text Administration chapter index](README.md)
