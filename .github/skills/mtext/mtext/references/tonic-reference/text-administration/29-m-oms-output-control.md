<a id="section_lb3_pbw_glb"></a>

# M/OMS Output control

The output management system M/OMS controls all possible types of written corporate communication - digital as well as physical, individual as well as standard.

At the end of a document process, the required content is generated in the appropriate format and transferred to the desired dispatch channels (mail server, portal, external print service, archive, etc.). Whether the end result is an SMS, an e-mail, an accessible PDF/UA document for the customer portal or a non-paged HTML message with optimized display on mobile devices can be decided on a customer-specific basis.

<a id="section_jf1_pqv_2lb"></a>

## General

In order to pass MTEXT documents to M/OMS for further processing, output controls are necessary. These output controls can be contained in M/TEXT TONIC document templates, in M/TEXT models, if they are on the *document* level (&lt;DocumentPart&gt;), and in referenceable resources **\*.outputSettings**.

M/OMS gets the necessary control information via the control job (MCJ).

**Please note.**

- Output controls are possible in the DocumentObjectModel at the locations &lt;Document&gt;, &lt;DocumentPart&gt; as well as &lt;Section&gt;.
- Output controls act in the scope of the selected object. For example, the output control at the *Document* level processes all pages created within the structure introduced by &lt;Document&gt;.
- Output targets can be dynamized by foreach*(loop over*) and visibleIf*(visible if*).
- The smallest unit is the &lt;section&gt;*(section*). It is part of the rules of sections in M/TEXT TONIC that each new section starts a new page, ensuring that only complete pages can enter an output target.
- There must be at least one output control in the document for the subsequent split process to take over the job.

<a id="section_em1_pqv_2lb"></a>

### The output controller and its properties

An output control can be defined both at the document level and at the section level. Defining it at the document level makes it easier to define output targets for multiple sections, and allows entire sections to be swapped out into models without defining output targets, and used in documents with different default output targets.

The general properties can be used to make settings for e.g. stapling sheets or for parameter control.

.

**Note.**

- Parameters assigned at the Output Control level apply to all output targets within that Output Control.
- An output control can be swapped out so that it can be reused (referenced) in other templates or models.

<a id="section_br1_pqv_2lb"></a>

#### Stapling

Stapling is the process of joining sheets together in a mail processing system using a "staple". For this, the markings on the sheets must contain commands that say when the stapling is to begin or end. In the output control, the *Staple* property is set to the value *true*for this purpose.

<a id="section_pv1_pqv_2lb"></a>

### The output targets and their properties

Output targets are used to generate M/OMS split targets from a document.

At the *Document* level, you can add output targets that then apply to the entire document. Output targets are always added to an output control that can be outsourced.

Various settings can be made via the general properties, such as replacements (Replace function), the medium to be used, copies or output target parameters.

.

<a id="section_h1b_pqv_2lb"></a>

#### User-defined instance ID

The number of split targets generated in M/OMS depends on the entries in the *Medium* and *Custom Instance* ID properties.

From a document, new M/OMS split targets are generated for each medium and for each instance of a medium

For example, multiple e-mails can be generated from a single document, all of which have the same MAIL entry in the medium, but differ in the *instance ID*.

<a id="section_bfb_pqv_2lb"></a>

#### Text substitutions

Replacements provide the ability to replace text within an output target or within copies. The *area* in which the replacements should take effect can be selected, as well as the *replacement type*. Furthermore it is possible to select via *loop over a* data model node by means of which then over the selected element M/OMS replace statements are generated for all values of the data model node.

The *Replace with M/OMS parameter* property can be used to read the content of the replacement from an M/OMS parameter.

Text replacements only work within a TONIC element, such as a span or paragraph element, or within a data element. If text spans two paragraph elements, it will not be replaced.

.

**Note.**

M/OMS cannot reformat text for text replacements. In the case of proportional fonts, the new text parts can significantly change the text appearance.

|  | Explanation |
| --- | --- |
| **Replacement type** | With the **replacement type** different rules are offered, how the text replacement is to be carried out |
| INSERT | The new text replaces the old text. The text that follows is moved accordingly forward or backward if it is located within the same element (span or data element). Please note that no reformatting takes place. This means that line breaks are not adjusted, and the text may extend beyond the page if the replacement text is too long.<br>Text that is not located within the same span or data element remains unchanged, which may result in gaps or overlaps. |
| OVERWRITE | Text_old*&gt; Text_new:*The new text is padded to the length of the old text with spaces<br>*Text_old &lt; Text_new:*The new text overwrites the old text as well as additional text. The following text, which is located in a different paragraph or data element, is overlaid. |
| SAME LENGTH | The new text must not exceed the length of the old text, i.e.:<br>Text_alt*&gt; Text_new:*the new text is padded to the length of the old text with spaces .<br>Text_alt*&lt; Text_new:*The new text will be truncated at the length of the old text. |
|  |  |
| **Area** | The **range** specifies where the text should be replaced: Everywhere, only in the partial orders themselves, or only in the duplicates. |
| ALL | Represents the entire output target, i.e. the original and its possibly added copies . |
| ORIGINAL | Represents the first created copy of the output target. |
| COPY | Represents the created copies of the output target. |
|  |  |
| **Loop over** | Selection of a data model node over whose values the loop iterates. |
| Replace with M/OMS parameter | Specifies whether to be replaced by an M/OMS parameter.<br>If the value is set to *false* and an M/OMS parameter is selected under *Replace with*, the name of the respective M/OMS parameter appears as the result.<br>**Note.**<br>Selection of an existing M/OMS parameter in moms.conf.xml, which is used for the replacement.<br>. |

The following table shows how the text "ABCDEFGH" is changed in each mode when the string to be replaced is "ABC" and the new string is "VWXYZ" or "X," respectively.

| Case | Replacement Type | Original text | string to be replaced | Replacement string | Result |
| --- | --- | --- | --- | --- | --- |
| The new string is longer | INSERT | ABCDEFGH | ABC | VWXYZ | VWXYZDEFGH |
|  | OVERWRITE | ABCDEFGH | ABC | VWXYZ | VWXYZFGH |
|  | SAME LENGTH | ABCDEFGH | ABC | VWXYZ | VWXDEFGH |
| The new string is shorter | INSERT | ABCDEFGH | ABC | X | XDEFGH |
|  | OVERWRITE | ABCDEFGH | ABC | X | X··DEFGH |
|  | SAME LENGTH | ABCDEFGH | ABC | X | X··DEFGH |

(· = space)

**Example.**

Text substitution with the "Insert" substitution type

```
Dies ist Seite 1 im Original des Dokumentes
```

```
Dies ist Seite 1 im ersten Exemplar für den Empfänger des Dokumentes
```

<a id="section_rjb_pqv_2lb"></a>

#### Copies

Copies offer the possibility to create copies within an output target, which remain part of the respective output target.

Copies are appended to the end of the respective output target.

<a id="section_g4b_pqv_2lb"></a>

#### Passing parameters

Parameters have an important control function in M/OMS. For example, they are used as selection, sorting and grouping criteria in stack definition.

All parameters must be defined in M/OMS. Some parameters are predefined in the system. You can add as many parameters as you like.

Basically, parameters can refer to all jobs within an output control or to individual jobs.

**Please note.**

- Parameters that are set for multiple output targets can be overwritten by output target-specific parameters.
- If no value for a parameter or only blanks are supplied during output control, NULL is set in the column of the MOMS_SPLIT_DOC table for indexed M/OMS parameters.

<a id="section_mfh_fhp_gpb"></a>

#### Page binding

Which type of document should be provided (formatted document, frozen DOM, or both) is controlled in the output control for each output target via the **page binding**property of **the content**.

The following settings are possible:

| Option | Explanation |
| --- | --- |
| page-bound | Only page-based output formats (e.g. AFP, PCL, PDF) are generated for the output target. Only the **formatted document** is provided in the transfer data structures. |
| Pageless | Only non-page-based output formats are generated for the output target (e.g. HTML). Only the **frozen DOM** is provided in the commit data structures. |
| unknown | Both page-based and non-page-based output formats can be generated for the output target. In the commit data structures, the **formatted document and the frozen** DOM are provided. |

**Note.**

For more details, see [Page binding of the content](18-output-control.md#section_vk5_5hn_fpb).

<a id="section_usb_pqv_2lb"></a>

### Printer control

In M/TEXT, printer controls, such as duplex and/or simplex printing, take the form of styles for sections and properties of the layout. The parameters Basic style, Duplex mode, Page type, Force blank reverse are available for this purpose.

|  | Explanation |
| --- | --- |
| Duplex / Simplex Control | The following options are available<br>- Simplex<br>- Duplex: Binding short side<br>- Duplex: Binding long side |
| PAGE TYPE | *Front&#124;Back&#124;Following* page<br>The first page of the document section is output on the sheet side specified here. The selection front or back side is only relevant for the duplex mode Binding long side. |
| PAPERSOURCE = PAPER SOURCE | Logical name of the paper source of the printer (feeder) to be used for the output of the document section.<br>The logical name is mapped to a real value in the M/TEXT configuration file for each destination.<br>The paper feed is a property of the \*.pageLayouts resource. |

<a id="section_pxb_pqv_2lb"></a>

### Moving from M/TEXT Classic to M/TEXT TONIC

If you are moving to M/TEXT TONIC, the following table gives you an overview of .OCL MSPLIT statements from M/TEXT Classic on one side and the implementation with M/TEXT TONIC on the other side.

**Please note.**

Please note that not all .OCL MSPLIT statements have been implemented to TONIC.

| M/TEXT Classic command | Corresponds in M/TEXT TONIC | Remarks |
| --- | --- | --- |
| .OCL MSPLIT *target medium*<br>ORIG &#124; COPY (TYPE_FLAG)<br>Nn (TYPE_NUM) order alias (optional)<br>```<br>.OCL MSPLIT PRINT ORIG<br>&nbsp;&nbsp;&nbsp;&nbsp;01 P01 ON<br>``` | Output target | For each target medium in M/TEXT Classic, create an output target with corresponding *medium* in M/TEXT TONIC.<br>You create an output target by focusing the document, section or output control in the structure tree and then selecting *Insert -* Output Target in the context menu. |
| .OCL MSPLIT ON &#124; OFF &#124; CLOSE &#124; DEFINE | Output target is inserted in different areas | Output targets act in the area of the selected object. Possible insertions are at the Document, DocumentPart and Section levels. Output targets are always embedded in an output control. |
| .OCL MSPLIT PARA | Output target property *parameters* | For each output target several parameters can be specified which act within the output target.<br>To create parameters for an output target, focus on the output target in the *structure* tree and select the button in the Advanced tab of the *Properties* view.  button in the *Parameters* field. Via the symbol  icon creates a new entry in the *Output Destination Parameters* dialog. |
| .OCL MSPLIT DUP | Property *Copies of* the output target | The number of copies is defined for each output target in the *properties* view. Numerical values are possible, which can also come from data model nodes.<br>Focus on an output target in the structure *tree* and open the Advanced tab in the *Properties*view. |
| .OCL MSPLIT REPL | Property *Replacements of* the output target | For each output target, you can specify multiple replacements that act within the output target.<br>To create replacements for an output target, focus on the output target in the *structure* tree and select the button in the Advanced tab of the *Properties* view.  button in the *Replacements* field. Via the symbol  icon creates a new entry in the *Output Target Substitution Operations* dialog. |
| .OCL MSPLIT Stapling Control | *Stapling* property in the output control | For each output control, the *Stapling* entry can take the values *true* or *false.* The setting takes effect in the area where the output control is defined, unless overridden in a child element.<br>Focus on an output control in the structure tree and open the *Advanced* tab in the *Properties* view. |
| .OCL MSPLIT SPLIT_SYNC | Property<br>OMS options | The document should be split synchronously, which means that the client waits for the split process to finish. This may be slower for the client, but in return errors during splitting are immediately reported to the client.<br>Focus on an output control in the structure tree and open the *Advanced* tab in the *Properties* view. In the *OMS Options*field, select . In the dialog  a new entry is created. |
| .OCL MSPLIT CONFIDENTIAL | Property<br>OMS options | The document is classified as confidential and may not be displayed in the M/OMS administration interface M/OMS Cockpit. It is also not possible to download the resource. The controljob is displayed.<br>Focus on an output control in the structure tree and open the *Advanced* tab in the *Properties* view. In the *OMS Options*field, select . In the dialog  a new entry is created. |
| .OCL MSPLIT ISTACK_THROW_EXCEPTION | Property<br>OMS options | If an exception is to be thrown to the client when an error occurs in order to inform the M/TEXT formatter of the error, this OMS option must be used.<br>Focus on an output control in the structure tree and open the *Advanced* tab in the *Properties* view. In the *OMS Options* field, select . In the dialog  a new entry is created. |
| **Simplex/duplex control**:<br>.SECTION duplexMode=Simplex&#124;DuplexLongEdge&#124;DuplexShortEdge | Style property of a section | The *duplex mode* style property can be defined for a section. To do this, focus on the section in the structure tree and select the new style property in the *Advanced* tab of the *Properties* view by clicking the icon  icon to select the new style property.<br>**Note.**<br>Next to the icon  icon indicates where the style property is defined, for example, in the template, in the style collection, or in a model (see [Dealing with styles](21-dealing-with-styles.md#section_bmc_kvk_kkb)). |
| .SECTION emptyBackPageLayout | Style property of a section | The style property Force *empty back page* can be defined on a section. To do this, focus on the section in the structure tree and select the new style property in the *Advanced* tab of the *Properties* view by clicking the  icon to select the new style property.<br>**Note.**<br>Next to the symbol  icon indicates where the style property is defined, for example, in the template, in the style collection, or in a model (see [Dealing with styles](21-dealing-with-styles.md#section_bmc_kvk_kkb)). |

<a id="section_xfk_yms_wjb"></a>

## Create different output targets

This example shows how to route documents to different output targets.

<a id="section_iwl_mtr_rhb"></a>

### The requirements

- A document is to be printed and saved in the archive by default.
- The **AGB** section of the document template should not be saved in the archive.

<a id="section_cyl_mtr_rhb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with at least two sections, one of which is called **AGB.**
- The file **moms.conf.xml**, which contains the M/OMS parameters **insurance type** and **insurance number**
- A **project.metadata** file, in which the **$Metadata.OMS.Print** and **$Metadata.OMS.Archive** data model nodes are defined as Boolean metadata nodes.
- A **Letter Data** data model containing the **$Letter.LetterData.InsuranceType** and **$Letter.LetterData.InsuranceNumber data**model nodes.

1. Open the document template.
1. In the *structure tree*, focus on the *document* and in the context menu *Insert - Output Control*, add an output control to the document.
1. In the context menu of the output control, select *Insert - Output target*.
1. Focus on the output *target* and specify the Print *medium*in the *Advanced* tab of the *Properties* view.
1. Also in the *Properties* view on the *Advanced* tab, select the button  button in the *Parameters*field.
1. In the following dialog window, use the button  button to add relevant output destination parameters. Select the **Insurance Type** value stored in the **moms.conf.xml** file as the *name* and provide the parameter with the corresponding data model node **$Brief.Briefdaten.Versicherungs** art as the *value*.
1. Create another output destination parameter with the name **Insurance number** and the corresponding data model node **$Brief.Briefdaten.Versicherungs** nummer and close the dialog by confirming with *OK.*
1. Define another output target to which the *medium* **Archive** will be assigned. The same or other parameters can be assigned here.
1. In order to be able to use the output control also in other templates in the project, it is swapped out into a separate file. To do this, focus on the *output control in* the *structure tree* and select Extract *output control* from the context menu.
1. It makes sense to select a superordinate, generally referenced project as the *container*. Enter **Brief** as the *name*. The file is now saved as **Brief.outputSettings.**
1. The **AGB** section of the document template should not be saved in the archive. Therefore, create a separate output control in the**AGB** *section of*  the *structure tree* using the context menu *Insert - Output Control*. Insert only one output target into this control, to which you assign the *medium* **Archive**. Specify **iffalse** as the visibility condition under *Visible* here to exclude the section from storage in the archive. As described in [M/OMS parameterization](18-output-control.md#section_mzq_y2m_zcb), the output targets of the section and the document are combined, whereby the output targets defined on the section have higher priority than the output targets defined on the document.
1. The document is now printed and placed in the archive, omitting the T&Cs.

**Good to know...**

|   |
| --- |
| - As described in [M/OMS parameterization](18-output-control.md#section_mzq_y2m_zcb), output control can be defined both at the document level and at the section level. Defining at the document level makes it easier to define output targets for multiple sections, and allows entire sections to be swapped out into models without output target definition, and used in documents with different default output targets.<br>- Output targets are used to generate M/OMS split targets from a document (implemented in M/TEXT Classic by the .OCL MSPLIT ... instruction).<br>- An outsourced output control can be referenced from other templates by selecting *Insert - Output Control* *(referenced)* from the context menu instead of *Insert - Output Control*.<br>- If settings of an outsourced output control are changed in the template, the changes are passed centrally to the output control (in the example **Brief.outputSettings**). All templates that reference the output control now also reference the changed settings.<br>- Dynamize the use of an output target via the *Loop* over and *Visible when* properties. Here you can specify a script and have access to data model nodes. |

<a id="section_vyl_yms_wjb"></a>

## Create multiple instances of an output target

This example shows how to work with multiple instances of an output target.

<a id="section_cjn_yms_wjb"></a>

### The requirements

- The customer should receive a letter, a contract and the GTC.
- Everything except the GTC should be archived.
- The *contract* department should only receive the contract as a printable file.

<a id="section_yq4_yms_wjb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with the sections **letter**, **contract** and **GTC.**
- The file **moms.conf.xml**, which contains the M/OMS parameters **insurance type** and **insurance number**
- A **project.metadata** file in which the **$Metadata.OMS.Print** and **$Metadata.OMS.Archive** data model nodes are defined as Boolean metadata nodes.
- A **Letter Data** data model that contains the **$Letter.LetterData.InsuranceType** and **$Letter.LetterData.InsuranceNumber data**model nodes.
- The document template already has document-level output controls with output targets **Print** and **Archive**, and the **AGB** section has output controls that specify that the section is not archived (see [Create different output targets](#section_xfk_yms_wjb)).

1. Open the document template.
1. Add an *output control* to the **Contract** *section*. To do this, focus on the *section* in the *structure tree* and select *Insert - Output control in* the context menu.
1. Several M/OMS split targets can be created for an output target with the same *medium*. The parameter *User-defined instance ID of* the output target is used for this purpose. A split target is created for each instance of a medium.

    Add an output target to the output controller and assign it the *medium* **Print** and a *User-defined instance ID* for the department in the *Properties* view. The *User Defined Instance ID* can be numeric or alphanumeric.
1. So that the section is printed not only for the specialist department, but further also for the customer, you create an additional *output target* **Print** in the *output control of* the *section*contract. Give this the *user-defined instance ID* **'customer'**.
1. Assign the *Custom Instance ID* **'Customer'** to the **Print** *output target*at the document level as well to keep the **Contract** *section*together with the rest of the document for the customer in one M/OMS split target.

**Good to know...**

|   |
| --- |
| Note that changes you make to a centrally stored output control used by multiple templates are reflected in all referencing templates. |

<a id="section_i5j_n5d_1lb"></a>

## Creating and stapling copies

This example shows how to create copies of a document and make text replacements.

<a id="section_azj_n5d_1lb"></a>

### The requirements

- The customer is to receive a letter, a contract, a copy of the contract and the terms and conditions.
- The placeholder XXXXXXXXXX is to be removed on the original and overwritten with 'Copy' on the copy.
- The specialist department is to receive the original and a 'copy specialist department'.
- The contracts and also their copies are to be stapled.

<a id="section_ldk_n5d_1lb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with the sections **letter**, **contract** and AGB. The contract contains as placeholder the expression XXXXXXXX.
- The **document** template already has an output control at document level with the output target **Print** with the *user-defined instance ID*Customer (see [Create different output targets](#section_xfk_yms_wjb)).
- The **Contract** section has the **Print** output target twice, one of which has the *User*Defined *Instance ID* **Department** defined, and the other of which has the *User Defined Instance ID* **Customer** (see [Create multiple instances of an output target](#section_vyl_yms_wjb)).

1. Open the document template.
1. In the Output Control of the **Contract** section, focus on the **Print** **output** target with the Custom Instance *ID*Customer.
1. In the *Properties* view, on the *Advanced* tab, enter 1 under *Copies*. This will create a copy in addition to the original. (This corresponds to the M/TEXT Classic statement .OCL MSPLIT DUP).
1. Open the dialog under *Replacements*by clicking the button .
1. Enter the following information in the dialog (the icon  icon will create a new entry):

    These specifications will replace the placeholder XXXXXXXXXX in the original contract with an empty string of the same length, in the copy the placeholder will be overwritten with the string **Copy**.
1. In the output control of the **Contract** section, focus the output target **Print** with the *User-defined instance ID* **Department**.
1. In the *Properties*view, specify 1 under Copies and make the following settings in the Replacements area:

    For text replacements, always keep in mind that M/OMS cannot perform formatting at this point. In the case of proportional fonts, the new text parts can significantly change the text image.
1. To have the contracts and their copies stapled, focus the *output control in* the **Contract** section of the structure tree.
1. In the *Properties*view, set the value of the *Staple* field to *true*.
1. The contract will now be copied and the copy will have an appropriate imprint. The section with the note *Copy* for customer will be printed behind the GTC.

**Good to know...**

|   |
| --- |
| - The number of copies can also be controlled by data. Using the button  button in the *Properties* view allows you to select a data model node.<br>- The value in the *Replace with* specification can also come from data or access the current loop element that is defined in *Loop over*. For example, to insert TAN numbers into the document in plain text as late as possible, first specify an alias in the template, e.g. a TAN ID, which you then have replaced by the actual TAN in M/OMS:<br>- The replacements correspond to the M/TEXT Classic statement .OCL MSPLIT REPL. |

<a id="section_mm3_pbw_glb"></a>

## Defining renderer metadata

This example shows how to specify document metadata for a renderer.

<a id="section_by1_vbw_glb"></a>

### Requirements

- Large AFP collect files are to be printed in a print data center.
- The AFP metadata is to be used to identify which documents are sent to which customers. This way, different documents can be sent to the same customer in one letter.
- The AFP metadata should also determine for each page whether it is printed on logo paper (first pages) or on blank paper (subsequent pages).

<a id="section_rdb_vbw_glb"></a>

### Implementation

**The following elements must be prepared:.**

- Document template and associated layout package **Letter.**
- In the document template, the data model **Letter** is referenced with the data model nodes **$Letter.Address**. **FirstName, $Letter.Address.LastName** and **$Letter.LetterData.PolicyNumber**.

1. Renderer metadata can be defined in document templates in an output control. Open the document template and focus on the document in the *structure* tree.
1. In the context menu, select *Insert - Output Control*.
1. Focus on the *output controller*and open the *Advanced* tab in the Properties view.
1. In the *Renderer metadata* entry, use the ... button to open the dialog for specifying renderer metadata.
1. Create a new entry using the  icon to create a new entry.
1. Enter the value **FirstName** as *Name*, the *validity area* **Document** and select the data model node **$Brief.Address.FirstName** as *value*.
1. Create two more entries and populate them as follows:

    The defined renderer metadata now applies to the entire document.
1. To define page-specific renderer metadata, open the **Letter** layout package.
1. Switch to the first page using the tab at the bottom left of the Layout Designer.
1. Focus on the page itself by clicking in the background (not in a region).
1. In the *Properties*view in the *Advanced* tab, use the ... button in the *Renderer metadata* field to open a dialog again for specifying renderer metadata.
1. Enter **Paper Type** as the *name*and  **Logo Paper** as the *value*.
1. Switch to the default page via the tab at the bottom left of the Layout Designer and focus the page itself by clicking in the background.
1. Open the dialog for specifying metadata again and set **Paper Type** as the *name*and **'Blank Paper'** as the *value*.
1. The document will now be rendered according to its metadata and output on specific stationery, for example.

<a id="GutZuWissenDollarSystem"></a>

**Good to know...**

|   |
| --- |
| - It is also possible to define specific renderer metadata only for the pages of a single section. These are created in the output control of a section and are given the value Page as their scope.<br>- The *Ignore if empty* option in the Renderer metadata configuration can be used to specify whether keys with a non-existent or empty string should be ignored, i.e. for example not transferred to the MFD.<br>- Values for renderer metadata in a template can include JavaScript statements and any data model nodes that the section or document has access to. Furthermore, metadata and the system variables **$system.PageNumber** (page number), **$system.DocumentPageNumber**(page count), $system **.PageCount** (number of pages in the current section) and **$system.DocumentPageCount** (number of pages in the entire document) can be specified. |

[Text Administration chapter index](README.md)
