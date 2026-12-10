<a id="chapter_afd_wqm_myb"></a>

# Create attachments

Users have the ability to add attachments to a document in the End User Editor. There are several ways to do this.

- Add fixed prepared attachments to a document template as in [Add attachments and preset form fields](#section_rmv_4mv_lhb).
- Prepare the attachments already in the document template and enclose them with a selection element. This way users can select from the prepared attachments. An implementation of this can be found in [Adding attachments dynamically via models](#section_zjb_2yq_gsb).
- Let users add attachments from the resource store or the file system. To do this, you need do nothing more than set appropriate EDIT permissions on a DocumentPart. (You can restrict these rights again at a subordinate level.) By default, users have two ways to insert attachments: Via the Insert - Attachment menu, via drag and drop, or via the Navigator view and the paperclip icon. When inserting via the menu or drag&drop, the attachment is placed at the "closest" allowed position. The format and style properties of the attachment are the same as the default.
- You can prepare an empty attachment section that changes the insertion of attachments from the user editor as follows: Attachments can then be inserted only in the places where empty attachment sections are prepared. You can prepare format settings, style properties and other properties. This is shown in the [Prepare attachments for the end user](#section_rfd_wqm_myb).

<a id="section_rmv_4mv_lhb"></a>

## Add attachments and preset form fields

This example shows how to attach attachments to a document and pre-populate values in fillable PDF documents.

<a id="section_a4v_4mv_lhb"></a>

### Requirements

- A one-page fillable PDF form and subsequently a multi-page fact sheet are to be attached to a document.
- The output of the form is to be simplex, the output of the leaflet duplex, with the leaflet starting on a front page.
- The fifth page of the leaflet should not be output.

<a id="section_epv_4mv_lhb"></a>

### The implementation

**The following elements must be prepared:.**

- A style collection *Default.styleCollection*
- Document template with customer data for the document to which the attachments are to be added.
- A fillable PDF form
- A multi-page leaflet

1. Open the *Default.styleCollection*.
1. Add an AttachmentSectionString via  in the upper right corner to add an *AttachmentSectionStyle*.
1. Focus on the AttachmentSectionStyle in the left window. Add via  to the right of the element name to add the *Name* attribute. Assign a name, for example, AttachmentDuplex.
1. Further add the *DuplexMode* property to the *AttachmentStyleSection* and set the value *Duplex, Binding long side*.
1. In the same way, add another *AttachmentSectionStyle* *AttachmentSimplex* with the property *DuplexMode=Simplex*.
1. Save the *Default.styleCollection.*
1. Open the document template, focus the document in the *structure tree* and use the context menu *Insert - Attachment* to insert the PDF form.
1. Focus the attachment in the *structure tree* and assign the basic style *AttachmentSimplex* to the *AttachmentSectionStyle* in the *properties window*.
1. Click on the three dots next to the *PDF form field assignment*. The form fields defined in the PDF will then be displayed. In the *Field Value* column, you can click on the three dots to select the desired values from the data defined in the document with which the form fields are to be preset. It is also possible to define the field content using a JavaScript that returns a string.
1. If fields are defined in the form for which a value list is stored, these values are offered via a selection field.
1. Repeat steps 9 and 10 and include the multipage attachment.
1. Focus the multi-page attachment in the *structure tree* and enter pages 1-4 in the *Pages to be output* (n,m-n,...) field in the *Properties* view. The fifth page will no longer be output.

<a id="table_hv2_rv5_gpb"></a>

**Good to know...**

|   |
| --- |
| - In case of problems with fonts: There are cases where the renderer has to embed a new font in the PDF attachment for the fillable form fields. For example, if not all fonts are already embedded in the attachment. In this case, the required font is searched in the font set specified in the *mtext.conf.xml* file under *Bitmap Generating Font Set* (bitmap-generating-font-set).<br>&nbsp;&nbsp;&nbsp;&nbsp;Add a *Bitmap Generating Font Set* in the destination in *mtext.conf.xml*. For error-free display in M/Workbench, the specification must be made in the destination *preview* or in the *Destination Defaults*. Within the specified font set, create a *Font Name Alias* specified in the attachment.<br>&nbsp;&nbsp;&nbsp;&nbsp;In the following example, the Arial MT font is missing from the attachment. Therefore, a corresponding Alias and *Bitmap Generating Font Set* is added in the file *mtext.conf.xml*.<br>- The specification within the URL for the attachment can also be done with the use of a tilde.<br>&nbsp;&nbsp;&nbsp;&nbsp;How to proceed: Add attachment in the structure tree. To test in M/Workbench, an object name must be added in the test case under "Objects to embed", such as **AttachmentXX.pdf .**  A PDF file with any name must be in the workspace. Select the attachment element in the structure tree and then enter the value **~/AnlageXX.pdf**  under the properties. This also works if a document is created via API and the embedded object **AttachmentXX.pdf** is specified. If the name that comes along in the API should be different (depending on the XML/JSON), then the name must be assembled in a data model node. This name must then also begin with ~/. The node is then entered into the attachment property "Data URI".<br>- Attachments are treated as independent sections, which are printed by default in DuplexMode with the property **duplex_long_edge**. In the style collection *Default.styleCollection*user-defined *AttachmentSectionStyles*can be created to set e.g. the *DuplexMode* to *simplex*. More information about styles can be found in [Properties and styles](08-properties-and-styles.md#section_dwq_y2m_zcb). |

<a id="section_zjb_2yq_gsb"></a>

## Adding attachments dynamically via models

Local data model nodes of the highest level can be marked as *Published*. This allows them to be referenced from the entire document template. For example, this allows a model to generate both text at one point in the template and an attachment at the end, as shown in the following example.

<a id="section_szb_sts_jwb"></a>

### The requirements

- Attachments are to be added to a document depending on the models present in the document.

<a id="section_tzb_sts_jwb"></a>

### The implementation

**The following elements must be prepared:.**

- Template for a cover letter
- Different content models, which can be selected by the user via a selection (*PartSelector*) in the template. Up to now, the models contain text only and will be further processed in the context of this example. For information on creating the model selection, see [Insert model selection](22-embedding-data.md#section_xp2_fpz_4tb).

1. Open one of the content models that outputs a text in the document.
1. To ensure that an attachment is also output with the model, open the Data view.
1. Create a new local data model node.
1. Assign a name for it (in the example **attachmentFile**). As a script, store the path to the attachment and select the *Published* field.
1. Repeat the step for the other content models. The name of the local data model node should always be the same**(attachmentFile**), the path to the attachment should be model-specific.
1. Open the template.
1. To insert the attachment dynamically, an attachment must be created first. To do this, select *Insert - Attach*ment in the context menu of the document.
1. In the *Dynamic URI*tab, select any data model node. This serves only as a placeholder.
1. Once you have created the attachment, modify it so that it points to the correct file. To do this, focus on the attachment in the structure *tree* and open the Properties view.
1. Overwrite the value for *Dynamic URI* there with

    ```
    $<Datenmodellknoten>
    ```

    As *&lt;data model node&gt;*, select the data model node that you defined in the model and that points to the attachment file ( **$attachmentFile** in the example).
1. To allow any of the models to trigger the creation of an attachment this way, create a loop over the attachment. To do this, focus on the attachment in the structure tree and surround it with a loop ( *Logic - Loop* context menu). Focus on the loop in the structure tree and open the Properties view.
1. Enter the following value under *Loop over*:

    ```
    $publishedData.document.<Datenmodellknoten>
    ```

    As *&lt;data model node&gt;*, select the data model node that you defined in the model and that refers to the attachment file ( **attachmentFile** in the example).
1. For each model selected in the editor via the selection, the appropriate attachment is now attached to the document.

**Good to know...**

|   |
| --- |
| - The search range of **$publishedData** can be specified as follows:<br>&nbsp;&nbsp;&nbsp;&nbsp;The **$publishedData.document.&lt;data model node&gt;**object searches for the data model node in the entire document, while the **$publishedData.logicalDocument.&lt;data model node&gt;**object searches for the data model node only within the logical document.<br>- If there is no model in the template that creates the attachment, $publishedData.document.&lt;data model node&gt; returns an undefined value and an error is returned. To change this, surround the loop with a visibility condition. Focus the loop in the structure tree and select *Logic - Condition* in the context menu.<br>&nbsp;&nbsp;&nbsp;&nbsp;In the *Properties* view, enter the following value under *Visible if*:<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;$publishedData.document.<Datenmodellknoten> != '';<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>- Other operations such as reading the value of the data model node via *$publishedData.document.&lt;data model node&gt;.valueOf()* should also only be performed after checking whether the data model node is defined at all.<br>- Note on performance: The use of TIFF attachments instead of PDF attachments is often useful to increase renderer performance. From a performance point of view, the use of PDF attachments makes sense if the document is output as a PDF. |

<a id="section_rfd_wqm_myb"></a>

## Prepare attachments for the end user

<a id="section_sfd_wqm_myb"></a>

### The requirements

- In a three-part document (cover letter, contract, T&C), it should be possible to insert attachments after the Contract section.
- Attachments inserted there should extend over the entire page and have a "Scan" marking in one corner.

<a id="section_tfd_wqm_myb"></a>

### The implementation

**The following elements must be prepared:.**

- Template for a document with cover letter, contract and terms and conditions sections.

1. First, a layout for the attachment is to be created. To do this, open the context menu in the *Layouts* folder and select *New - TONIC Layout Package*.
1. Assign a meaningful file name, e.g. **AttachmentScan**.
1. Drag the *Body* region across the entire page.
1. Create a new region **marking** in the upper right corner. This is where the *Scan* marker will be applied later.
1. The layout package is now to be included in an attachment section style. To do this, open the *default.style.collection* file and define a new *AttachmentSectionStyle* as follows:
1. Open the document template.
1. For configuring the possibility to basically insert attachments in the user editor, add a Part after the Contract section. Assign EDIT rights to this part. (Focus part in structure tree, open *Properties* view, property *Modification rights - Allowed* edit and set EDIT= Allowed).
1. Now the user is able to insert attachments behind the section *Contract* in the application editor. An attachment would be inserted in a standard layout.
1. To specify a specific layout for the attachment, insert an attachment in the section via the context menu. Choose a placeholder file under *File Name*. This file will not be output later, but it simplifies the insertion of the label **Scan**.
1. Focus on the attachment in the structure tree and open the *Advanced* tab in the *Properties* view. Under *Applied Styles*, select AttachmentSectionStyle **AttachmentScan** as the *Parent style*.
1. Focus the attachments in the structure tree.
1. Select *Insert - Static Container* from the context menu to create the container for the "Scan" imprint. The static container appears in the content window.
1. Focus the container in the content window and enter the text **Scan**. This will be output at runtime above an attached attachment.
1. Focus the attachment in the structure tree and delete the specified URL in the *URL* property in the *Properties* view.
1. The user now has the possibility to insert attachments at the designated place in the document. These will be labeled **Scan**.

**Good to know...**

|   |
| --- |
| - You can assign a style to attachments in the *Default.styleCollection* depending on the orientation and size of the actual attachment pages. This allows you to define prepared page layouts, e.g. for portrait or landscape attachments (see [Attachments](36-reference.md#section_ad1_2fp_3wb)). |

[Text Administration chapter index](README.md)
