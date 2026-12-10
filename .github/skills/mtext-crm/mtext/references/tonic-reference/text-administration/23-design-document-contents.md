<a id="section_ry5_4mv_lhb"></a>

# Design document contents

<a id="info_mzs_rts_jwb"></a>

<a id="section_t2v_4mv_lhb"></a>

## Insert visibility conditions

This example shows how to output parts of the document only under certain conditions.

<a id="section_dgv_4mv_lhb"></a>

### The requirements

- In the document template of a letter there should be two different paragraphs, which should be printed only under certain conditions.
- The first paragraph should be printed if the customer has entered an e-mail address. The second paragraph is to be printed if the customer has not entered an e-mail address.

<a id="section_jhv_4mv_lhb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter, which contains the container **Body** for continuous text.
- Data model containing an **EMail**node, an associated mapping and associated test data.

1. Open the document templates.
1. In the container **body**, focus on the place where the first paragraph should be printed and add the text **Thank you for providing us with your email address. Electronic communication protects the environment.**
1. Focus the *paragraph* in the *structure tree* and insert a visibility condition using the *Logic - Condition* context menu. This way the whole paragraph is nested in the visibility condition.
1. The focus automatically jumps to the *Properties* view in the *Visible* if field. Select the data model node *Letter - Address - Email*, **$Address.EMail** here.
1. In design mode, the paragraph is now visible. In WYSIWYG mode, the visibility depends on the current test case, or the current value of the **$Address.EMail** data model node. In the *structure tree*, manually simulate the outputs of the two possible cases (condition met - condition not met) using the checkbox in front of the visibility condition.
1. For the second paragraph, which should only be visible if the data model node **EMail** is empty, a new paragraph is inserted first. To do this, select the IF condition in the structure tree and create a new paragraph via the context menu Insert after - Paragraph.
1. In the newly created paragraph, insert the text **If you prefer to be contacted via e-mail, please provide us with your e-mail address via our homepage.**
1. Focus the paragraph in the *structure tree* and embed it in an *OTHER condition* via the *Logic - OTHER* condition context menu.
1. For test purposes, one of the two opposite cases can now be displayed via the checkboxes. The case that does not match the current test data can also be displayed. In WYSIWYG mode, the checkbox is marked with a black checkmark if the case was displayed manually contrary to the data situation. If the checkbox is marked with a gray checkmark, the active case matches the test data.
1. Depending on the input, one or the other paragraph is now output.

**Good to know...**

|   |
| --- |
| - Individual table columns can also be assigned a visibility condition under *Visible if*. If the JavaScript expression specified there is `false`, the entire table column becomes invisible.<br>- By default, a data model node that is inserted into a visibility condition is extended with the JavaScript method **.notEmpty()**. If you enter a data model node with a boolean value, it is extended by the JavaScript method **.valueOf()**.<br>- The visibility conditions can also be complex. They are specified as a JavaScript expression. To change the expression, click in the *Visible if* field. Longer JavaScript expressions can also be edited in the *Scripts*tab.<br>- Debugging of JavaScript is supported. Set breakpoints and start debugging by clicking the  icon in the Data view.<br>- *Debug* configurations can be managed in the *Debug* perspective in the *Run* menu. For more information, see [Testing templates and other resources](15-testing-templates-and-other-resources.md#chapter_pky_gnf_fvb).<br>- Styles can also be used dynamically. If a paragraph is to be assigned a paragraph style only under certain conditions, it is focused in the *structure tree* and the *Defined* Styles tab is opened in the *Properties* view in the *Advanced*tab at the bottom. Here you can find the button *(Add dynamic style*), which enables a dynamic style reference for the corresponding object. Now a paragraph style is selected and a visibility condition is specified in JavaScript form in the *Visible If* field. |

<a id="section_mds_g1k_w1c"></a>

## Insert switch

This example shows how, depending on the data assignment, only certain parts of the document are output.

<a id="section_d2s_g1k_w1c"></a>

### The requirements

- Several different paragraphs should exist in the document template of a letter, which should only be printed under certain conditions.
- Depending on the country in which the customer lives, the relevant legal situation should be briefly described in a paragraph.
- If the customer lives in a country for which no corresponding text has been prepared, an alternative text should be output.

<a id="section_e2s_g1k_w1c"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter that contains the container **body** for continuous text.
- Data model in which a **Partner.Country** node exists, an associated mapping and associated test data.

1. Open the document template.
1. In the container **body**, focus on the place where the first paragraph is to be printed and insert the text that briefly explains the legal provisions in Germany (**The legal provisions in Germany state that ...**).
1. Focus on the *Paragraph* in the *Structure tree* and select *Logic - Case* from the context menu. In this way, the paragraph is nested in a *Case*.
1. The focus automatically moves to the *Case* field in the *Properties* view. Enter 'DE' here for the data model node value for Germany.
1. Focus on the *Case* in the *Structure tree* and select *Logic - Switch* from the context menu. In this way, the entire case is nested in a *Switch*.
1. Select the **$Partner.Country** data model node here. This specifies the data model node that decides which predefined case is output in the document.
1. In the structure tree in the *Switch* element, add further cases via the *Logic - Case* context menu and enter a value for the *Case* property and a suitable paragraph text in each case.
1. In WYSIWYG mode, the visibility depends on the current test case or the current value of the **$Partner.Country** data model node. In the *Structure tree*, use the checkbox in front of the cases to manually simulate the output of all possible cases (condition fulfilled - condition not fulfilled).
1. A ELSE condition is created for the alternative paragraph, which should only be visible if the value of the **$Partner.Country** data model node does not accept any of the defined cases. To do this, select the switch in the structure tree and create the paragraph in the ELSE part via the *Logic - ELSE Switch* context menu.
1. Insert the alternative text into the newly created paragraph (e.g. **There are very different regulations worldwide. We will be happy to inform you**).
1. Depending on the data situation, one of the paragraphs is now output.

<a id="section_v3v_4mv_lhb"></a>

## Create and swap a Greeting model with signature

This example shows how to create a signed model for reuse.

<a id="section_bkv_4mv_lhb"></a>

### The requirements

- A greeting with a clerk's signature is to be created for a letter.

<a id="section_flv_4mv_lhb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter, which contains the container **Body** for continuous text.
- Data model **Clerk**, which contains a node **Name** with the name of the clerk, an associated mapping and associated test data.
- Another calculated node **Signature graphic** in the data model **Clerk**, which contains the path to the signature graphic.
- A graphic containing a signature matching the test data.
- A **model** folder in the project folder.

1. Open the document template.
1. Insert the text **Sincerely,** into the **Body** container.
1. In the *Text* tab of the *Properties* view, assign the style properties *Spacing Before* with a value of 0.5cm and *Spacing After* with a value of 0.2cm to the paragraph.
1. Now insert a graphic in the content window using the context menu *Insert - Graphic*.
1. In the *Insert Graphic*dialog, open the *Dynamic URI* tab.
1. Select the data model node *Clerk - Signature Graphic,* **$Clerk.Signature Graphic**, which contains the path to the clerk's signature graphic and close the dialog. The graphic corresponding to the test case is now visible in the WYSIWYG mode of the designer, it is not visible in the design mode. The mode can be changed via icon *(Design mode*) icon in the toolbar.
1. In the next paragraph, use the context menu *Insert - Data* to insert the data model node *Clerk - Name*, **$Clerk.Name** and provide it with a paragraph style *Spacing Before of* 0.2cm.
1. To be able to reuse the greeting formula, move it to a model. Select the two paragraphs and the greeting graphic in the *structure tree* and choose Extract *Model* in the context menu. In the following dialog, select the **Model** folder as the *container* and assign the *file name* **Greeting Formula**.
1. The model can now be inserted into a container in other document templates. To do this, select *Insert -*Model... in the context menu of a suitable location in the content window.

<a id="table_pvm_vw5_gpb"></a>

**Good to know...**

|   |
| --- |
| - Each TONIC model (.model) can be given a name and a description via the *Properties - Advanced* view. These will then be displayed in the TONIC editor when inserting a model.<br>- Please note that changes made to elements of the model in the document template are also saved in the model. Thus, they affect all document templates that call the model.<br>- To prevent unintentional changes to the model contents, models that are saved in library projects can be saved using the button  or  button in the structure tree. Locked models cannot be modified or unlocked from a template. The structure tree does not display the contents of locked models, with the exception of content extensions. |

<a id="section_nwy_rzd_p3b"></a>

## Insert a Greeting model

This example shows how to include a model and provide it with the required data.

<a id="section_kkz_rzd_p3b"></a>

### The requirements

- An already created Greeting model is to be inserted into a new template for a letter.

<a id="section_m5z_rzd_p3b"></a>

### The implementation

**The following elements must be prepared:.**

- A document template of a letter, which contains the container **Body** for continuous text.
- A data model **Letter** that references a data model **Clerk** as well as the corresponding **data mapping** and test data.
- Greeting model in the **Modules** folder that references the **Clerk**data model (see [Create and swap a Greeting model with signature](#section_v3v_4mv_lhb)).

1. Open the document template of a letter that does not yet contain a greeting.
1. In the *Data* view, use the button *(Add data definition*) button in the Data view to include the **letter** data model with the corresponding data mapping. (A more detailed description can be found at [Insert address data into a letter](22-embedding-data.md#section_zk3_mvw_jhb).)
1. Focus on the *container* in the *structure tree* and select Insert - Model in the *context* menu.
1. In the following dialog, select the already created **Greeting** model.

    Since the Greeting model expecs a parameter **clerk**, the content designer asks for a value for that parameter.
1. Open the selection menu in the Value column at the entry Administrator by clicking the button .
1. Select the data model node **Letter.Clerk** and use it to pass the data mapped under **$Brief.Clerk** to the **Clerk** parameter defined in the model.
1. The Greeting model is integrated into your template.

**Good to know...**

|   |
| --- |
| - Data models used in modules can use the option *Provided: Lookup parameters in parent scopes if not explicitly set.*<br>&nbsp;&nbsp;&nbsp;&nbsp;If you insert the model into a template and supply it with data manually, this option has no effect. If the model is inserted into a template without explicit data supply, a parameter with the same name is searched for there and its data supply is taken over.<br>&nbsp;&nbsp;&nbsp;&nbsp;When adopting the data supply from higher-level data areas, only parameters of the highest level are taken into account.<br>&nbsp;&nbsp;&nbsp;&nbsp;All parent parts of the model are searched, starting with the nearest parent part up to the root part. The first parameter found with the same name is used.<br>&nbsp;&nbsp;&nbsp;&nbsp;If the found parameter has multiple instances, the first of them is used.<br>- There is an option to resolve a model previously inserted into the template. This copies the contents of the module in its current state to the template and breaks the link with the module.<br>- Models that are stored in library projects can be opened using the button  or  in the structure tree to unlock or lock them. Locked models cannot be changed or removed from the template. The structure tree does not display the contents of locked models, with the exception of content extensions.<br>- To display models in the context of a document when opening from the project explorer, you can create so-called editing templates. The configuration for this is described in the manual 'MWorkbench' in the section "Editing templates". |

<a id="section_vzt_dck_qpb"></a>

## Tabular preparation with summation

This example shows how to use tables to dynamically output repetitive structures and create subtotals at page break.

<a id="section_mq5_dck_qpb"></a>

### The requirements

- A list of all contributions of a depot is to be created.
- The sum is to be output at the end.
- If a page change occurs, a subtotal is to be calculated and output.
- This is to look at the end as follows:

<a id="section_nq5_dck_qpb"></a>

### Implementation

**The following elements must be prepared:.**

- Template that calls a data model of type portfolio and corresponding test data.
- Predefined paragraph and table styles.

1. Open the template.
1. Position the cursor in the content window and select *Insert - Data* (or *CTRL + Spacebar*).
1. Select the multiple data model node *position*and choose the prepared table style in the dialog under *Table*.
1. The table with table header and footer is automatically inserted into the template. The summation in the table footer works technically via *markers* and *marker references*, which are created automatically.
1. Select the amounts of a table row and choose the right-justified option under *Text* in the *Properties* view.
1. Also right-align the contents of the corresponding cells in the table header and footer.
1. Select the table footer in the *structure* tree and choose an appropriate base style (Subtotal in the example) in the *Properties* view under *Advanced*.
1. Enter **Subtotal** in the first cell of the table footer.
1. In the Properties view, open the *Table* tab and add another table footer. This one is intended to output the grand total.
1. Enter **Total** in the first cell of the second table foot.
1. In the last cell of the Sum table footer, choose *Insert - Data* from the context menu and insert the data model node that contains the grand total.
1. In the *Properties* view under *Table*, change the occurrence for Subtotal to *All Table Pages Except Last* and for Total to Last Table *Page*.
1. If there is a page break due to the number of contracts, the subtotal is now output at the end of the first page. Regardless of whether the invoice is single or multi-page, the total provided with the subject data is shown at the end of the table.

**Good to know...**

|   |
| --- |
| - Tables without table header and footer are treated as so-called layout tables in accessible formats (HTML, PDF/UA, PDF/A-1a). This means that they do not have any structural information that can be interpreted by a screen reader, but the content is read out based on the order in the source code.<br>&nbsp;&nbsp;&nbsp;&nbsp;To change this default, select the table in the structure *tree*, and on the *Advanced*tab of the *Properties* view, add the *Role in* Output Structure style property with the value Table.<br>- By default, the table header and footer are not output alone on one page, but with at least one other table row. It is not necessary to explicitly set the style properties *Keep together with next paragraph* or *Keep together with previous paragraph*. For tables without table header or footer, the first and last line can also be output alone on one page by default.<br>- If a layout table is to be created for structuring content, e.g. in a form, select the *Table without spacing* field when creating the table. The created table will then contain no internal spacing.<br>- The content of a cell in M/TEXT TONIC is nested in a container. When the table is output as a layout table, this container is ignored. You can change this by assigning the value *Div* to the container as *role in output structure*.<br>- The *Row span* and *Column span* properties of the table cell element support the use of a dynamic value from a data model node via a JavaScript expression. Please note that the spanned cells should not be output. For example, use a visibility condition that checks whether a cell is empty. The following graphic shows a table with dynamic row spans. The *Row span* value is calculated here in the data model node, which contains the number of spanned cells.<br>- The spacing before and after paragraphs in M/TEXT TONIC is not adjusted by blank lines, but by style definitions. If no corresponding paragraph styles are predefined, they can be adjusted in the editor in the *Properties* view in the *Text* tab under *Spacing & Indents*.<br>- The *Sum*operation is the default for marker references. But the operation *Concatenate* or the specification of a custom *JavaScript expression* are also possible.<br>- If a *script* is used in the marker reference, it will be called once for each marker that is found. Within the script the following variables are available<br>&nbsp;&nbsp;&nbsp;&nbsp;*value* - value of the current marker<br>&nbsp;&nbsp;&nbsp;&nbsp;*result* - current value of the MarkerRef output<br>&nbsp;&nbsp;&nbsp;&nbsp;*index* - zero based index of the markers<br>&nbsp;&nbsp;&nbsp;&nbsp;*count* - number of found markers<br>&nbsp;&nbsp;&nbsp;&nbsp;The format of the result depends on the format of the incoming data. The value *result* is initialized before the script is run.<br>&nbsp;&nbsp;&nbsp;&nbsp;For example, to sum up all markers with negative values, you can proceed like this for numeric data (initialization: 0):<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;value < 0 ? result + value : result<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;If marker data of type *text* or without specific format are given (initialization: empty string) , the script must be adapted accordingly:<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;value > 0 ? 1 * result + 1 * value : 1 * result<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;For example, for incoming data of type *date and time* (initialization: January 1, 1970, 00:00:00 GMT), the latest date can be determined as follows:<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;value > result ? value : result<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;For example, for incoming data of type *Boolean* (initialization: false), it can be determined as follows whether at least one of the incoming markers has the value true:<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;value &#124;&#124; result<br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>- Marker references: The *Occurrence* entry in combination with the *Scope* entry specifies which marker amounts should be summed - for example, only the first of the page, all previous of the table, or all marker amounts in the entire document? The default settings here are *All previous* in the *document*.<br>&nbsp;&nbsp;&nbsp;&nbsp;In combination with the occurrence of table footers, many scenarios can be implemented. If the table extends over several pages, a subtotal is output at the end of each page if all default settings are used *(All previous* marker amounts in the *document* are *totaled* and the table footer is output on *All table pages* ).<br>- The content of individual cells can be rotated using the [Content Rotation](36-reference.md#Stil_InhaltsdrehungContainer) style property, which you can apply to containers. |

<a id="section_fqv_4mv_lhb"></a>

## Bullets/numbering and multi-column text formatting

This example shows how texts are formatted in multiple columns and structured using bullets and numbering.

<a id="section_mrv_4mv_lhb"></a>

### The requirements

- The general terms and conditions of an insurance contract are to be prepared and structured in two columns.

<a id="section_psv_4mv_lhb"></a>

### The implementation

**The following elements must be prepared:.**

- A layout package with front and back page definition (logo, body regions) and a footer region for the front page and a footer region for the back page. The regions for the footers must have different names for the front and back so that they can be designed for specific page types.
- Default.styleCollection

1. Open *Default.styleCollection* and create the styles required for text formatting:
1. **NumberingStyle AGB**

    For the numbering of the paragraphs you create a NumberingStyle with four numbering levels. Define level 1 with the numbering type *Latin Alphabet (capital)* and enter **%1.** in the output format so that the capital letter is output with a dot as suffix.

    Define levels 2 to 4 with the numbering type *Arabic numerals*. In the Output Format field, enter how the values from this and previous levels are to be displayed.
1. **NumberingStyle AGB_Lowercase letters**

    For the lists with lowercase letters, create a NumberingStyle with a numbering level that uses the numbering type *Latin Alphabet (lowercase)*.
1. **ParStyle AGB**

    Base style for paragraph formatting, in which the font, font size, alignment and spacing of paragraphs are defined. All other styles are based on this style and are extended/adapted individually.
1. **ParStyle AGB_italic**

    Paragraph formatting of the italicized subheadings.
1. **ParStyle AGB_Header1**

    Paragraph formatting of the chapter heading with reference to the numbering TC.
1. **ParStyle AGB_Header2**

    Paragraph formatting of the headings within the chapters with reference to the numbering TC.
1. **ParStyle AGB_Header3**

    Paragraph formatting of the subheadings within the chapters with reference to the numbering TC.
1. **ParStyle AGB_Header4**

    Paragraph formatting of the fourth-level headings with reference to the numbering TC.
1. Finally, for the two-column format, define a ContainerStyle **AGBSpalten** with two columns and a spacing of one centimeter.
1. Save the *Default.styleCollection* and create a TONIC model. Enter at *Can be inserted in* the document, because later the General Terms and Conditions should form a separate section on the document level.
1. Assign your predefined layout to the section and content to the static container *logo*.
1. In the footer of a front page, use the *Insert* context menu to enter the page numbers (**page \[page number\] of \[number of pages\]**) right-aligned.
1. To enter the page number left-aligned for the footer of the back page, switch to design mode with . In the content window, you will now see the front page above the sheet display at the top right. Use the small arrow next to it to switch to the back page and enter the page numbers left-aligned in the static container for the footer of the back page.
1. Then create another container in the section so that you have two containers, each with a paragraph below it.
1. In the first container or paragraph, enter the text that is to be output in a single column on the page.
1. Then, in the second container, enter the text for your terms and conditions.
1. To assign the desired ParStyle to a paragraph, select *Paragraph* above the text in the structure tree and select the style in the *Properties* view in the *Text* tab under *Paragraph Style*.
1. For texts that are to be numbered and are not headings (numbering AGB_lowercase letters), proceed as follows: Select the paragraph to be numbered in the structure tree and select the numbering style in the Properties view under *Bullets & Numbering*.
1. To continue counting, uncheck the *Start new numbering* checkbox.
1. When you have entered all texts, select the container in the structure tree and assign it the ContainerStyle for column formatting.
1. The model is now ready and can be inserted into templates at document level.

**Good to know...**

|   |
| --- |
| - If enumeration characters are to be preassigned (e.g. for enumerations with minus), this is specified under *Output format*. Then only the character to be printed (e.g. **-**) is specified without the reference to a numbering level.<br>- Numberings are defined in M/TEXT TONIC within a container. If a numbering with consecutive counter is to run over several containers, for example over several cells of a table, the different containers or the table must be nested in a superior container. The definition of the numbering is then done within the parent container and can be referenced in all nested containers.<br>- The following styles can also be defined for numbering levels: *&lt;FontFamily&gt;, &lt;FontSize&gt;, &lt;FontStyle&gt;* and*&lt;TextColor&gt;*. This way the appearance of the bullets and numbers can be determined.<br>- The *Default Numbering Style* style property only takes effect if the paragraph style is selected as the paragraph style in the *Properties* view on the *Text* tab (or in the user editor). |

<a id="section_fs2_yg4_blb"></a>

## Creating a table of contents

This example shows how to create a table of contents.

<a id="section_ex2_yg4_blb"></a>

### The requirements

- A table of contents is to be created for the terms and conditions created in the previous chapter and output before the terms.

<a id="section_ccf_yg4_blb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template with a section **T&C** (see [Bullets/numbering and multi-column text formatting](#section_fqv_4mv_lhb)).

1. Open the *Default.styleCollection*and extend the SpanStyle in the ParStyle **AGB_Überschrift1** by the property *Include content in marker* and enter **content** as value.
1. Save the Default *.styleCollection*.
1. Open the AGB model and insert a further container between the two existing containers and a two-column table with one row and one header row into this container via the context menu. Activate the option *Table without border lines*.
1. Enter a **Content** heading in the header line.
1. Insert a marker reference in the table row in the first column using the *Insert* context menu. The cursor automatically jumps to the *Advanced* property window. Enter the value **Content** at *Name* defined in ParStyle here and overwrite the generated placeholder with a meaningful value, e.g. **Heading**. Change the scope to *Marker loop* and the occurrence to *First.*
1. Insert a *marker reference (page number)* in the second column via the context menu *Insert.* Assign the name Contents, the scope *Marker loop*, the occurrence *First* and enter e.g. 99 as placeholder for the page number.
1. Select the table row in the structure tree and choose Logic - Marker loop from the *context* menu. The cursor jumps back to the properties, where you again enter the name **Contents** for the marker.
1. The table of contents is then completed and displays the headings defined with the styles **AGB_Header1** and **AGB_Header2**, since the style **AGB_Header2** uses the style **AGB_Header1** as its base style.

**Good to know...**

|   |
| --- |
| - Marker references are formatted in two steps.<br>&nbsp;&nbsp;&nbsp;&nbsp;First, formatting is done with the "placeholder" value and when the formatting of the document is complete, the placeholders are replaced with the content contained in the referenced markers. Therefore, a marker reference cannot be formatted across multiple lines. An exception is the marker reference with the scope *marker loop*, as used for tables of contents, for example. These references are already resolved when the document is instantiated and can therefore be formatted over multiple lines. |

<a id="section_vfl_mtr_rhb"></a>

## Footnotes and cross references

This example shows how to define and output footnotes and cross references.

<a id="section_j3l_mtr_rhb"></a>

### The requirements

- Footnotes are to be inserted into the general terms and conditions.
- The chapter numbers for cross references within the terms and conditions are to be generated dynamically, so that they are still correct after changes/extensions to the terms and conditions.

<a id="section_ckl_mtr_rhb"></a>

### Implementation

**The following elements must be prepared:.**

- A model with the general terms and conditions (see [Bullets/numbering and multi-column text formatting](#section_fqv_4mv_lhb)).

1. Open the *Default.styleCollection*and define a style for the footnotes, specifying the numbering type, numbering format and font.
1. Extend the section style for the Terms and Conditions by adding the *FootnoteContainerStyle*property and specify the spacing you want the footnotes to maintain from the text, and also reference the *NoteStyle*T&C you just created.
1. Save the *Default.styleCollection* and open the model with the General Terms and Conditions.
1. Position the cursor in the text where you want to enter a footnote and insert a *note reference* using the context menu.

    The cursor will jump to the bottom of the page so that you can directly enter your footnote text.
1. In our example, the text in chapter A.1.1.1 refers to paragraph A.1.2.
1. This reference should adapt dynamically if, for example, a new, additional paragraph of the same level is inserted before A.1.2.
1. To do this, select the heading of the paragraph that was defined with the numbering (in the example **Who is insured**) and insert a marker via the context menu. In the *Properties* view, give this marker a name.
1. Then delete the written reference to the paragraph (in the example, the characters A.1.2 in paragraph A 1.1.1) and insert a marker *reference* (numbering) at this point using the context menu.
1. In the properties window, select the marker name you just assigned, set the *First* occurrence and enter a meaningful placeholder.
1. Select the value *true* for the property *Produce hyperlink* so that a hyperlink is automatically created in the PDF.
1. The text now contains the numbering of the paragraph you defined as a marker (in the example **A.1.2**). However, this numbering will be adjusted if, for example, you enter a line break before the paragraph with the marker (in the example **Who is insured**) and thus insert a new paragraph of the same level.

**Good to know...**

|   |
| --- |
| - Annotations are implemented as footnotes by default.<br>- If the annotations are not to be output on the respective page, but only at the end of the section, the *type* can be changed in the properties window for annotations focused in the structure tree. |

<a id="section_jqr_5g4_blb"></a>

## Client-specific letterhead, QR code and hyperlinks

In this example, the letterhead is prepared in a client-specific way.

<a id="section_lwr_5g4_blb"></a>

### The requirements

- The board bar in the letterhead is to be prepared client-specific and extended by a QR code as well as a hyperlink that leads directly to the homepage of the respective client.

<a id="section_rbs_5g4_blb"></a>

### The implementation

**The following elements must be prepared:.**

- Project with a letter layout that includes a region for the sender line and the company bar.
- Model with the contents for the letterhead
- Data models, mapping and two XML files with test data for letter creation (address etc.). The test data includes an element in which the client ( **South**or **North** in the example) is supplied.

1. Open the layout for the first page and add a new region **QRCode** to the left of the region for the company bar.
1. Create a template, define the data parameters and enter the base style at the section with the letterhead to be used.
1. Extend the Letterhead model with a Static Container and assign the newly defined target region *QRCode* to it in the Style properties.
1. At the document level, in the *Fragments* property, assign the data model node to which you mapped the client in the mapping you used. Save the template.
1. Create a fragment project in the project using the context menu *New - M/TEXT Application design -M/TEXT Fragment* project and give it a client-specific name, here **North** in the example.
1. Copy the model for the letterhead and save it in the fragment project according to the structure in your main project.
1. Repeat steps 5 and 6 for another client **Sued**.
1. Define two test cases **South** and **North** with the different clients on the document in the data view and select the test case with client **North** for the next step.
1. Change the sender bar above the address and the company bar below to the data of client **North**.
1. In the *QRCode* region, insert a barcode using the *Insert* context menu. In the *Properties* view, change the code type to **QR** and enter the destination address for the North client on the Internet in the *Data* field. If necessary, adjust the size using the Tile Size-X property.
1. Select the Internet address in the company bar and enter the homepage of the North client in the properties window at the *Hyperlink property* in the format **http://www.kwsoft.de**. Format the address using the *Underline (Hyperlink)* and *Text Color*(Hyperlink) properties.
1. Click the *Save all*icon to save the template and the modified **Letterhead** model in the North fragment project.
1. Switch to the South test case in the data view and repeat steps 9 to 12 for the South client.
1. When switching test cases, the sender line, company bar and QR code are now adjusted in the editor according to the selected test case. The value supplied for the document property *Fragments*decides which model **Letterhead** is used when creating the document.

**Good to know...**

|   |
| --- |
| - If your tenants have different corporate colours that appear in written documents, set a colour constant for the corporate colour in the *Default.styleCollection* style collection (e.g. **CDmajor** for the main colour of the corporate design). Reference the company colour in all styles that should highlight elements of writing in the company colour, such as a paragraph sub-style for highlighting. In the tenant-specific fragment projects, you only need to set the value of the colour constant (e.g. **CDmajor**) to the company colour of the tenant.<br>- The style properties for hyperlinks can also be defined in a paragraph part style in the style collection, so hyperlinks can have the same formatting in any template with one click (see [Dealing with styles](21-dealing-with-styles.md#section_bmc_kvk_kkb)).<br>- An internal link can be created by giving a paragraph part an ID that a hyperlink will reference. For example, if the paragraph part is given the ID link *target*, the hyperlink must then reference *"#linktarget"*.<br>- The content encoded in a barcode can also be specified using data model nodes. These are then automatically stored as *inline parameters*. Inline parameters can be viewed and defined in the *Properties* view in the *Advanced*tab. All defined inline *parameters* are selectable in the properties drop-down menus in the *Barcode* section. For example, you can use *$system.PageNumber + " **of** " + $system.PageCount* access the current page number to use in the barcode.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Background.**<br>&nbsp;&nbsp;&nbsp;&nbsp;During formatting, the formatter initially uses the current page number. When formatting is complete and the number of pages is known, the corresponding calculations are performed again and the value is updated.<br>&nbsp;&nbsp;&nbsp;&nbsp;Note that the formatter only updates the value in the previously formatted result. No attempt is made to create the barcode or update its size. If for some reason the barcode cannot be created after the value update, this will not be noticed by the formatter. The error will be reported later in the renderer, e.g. when creating a document in M/OMS. |

<a id="section_cnn_pbf_5kb"></a>

## Whitespace Management (Optional Containers)

This example shows how to use free space on document pages for marketing information.

<a id="section_hrn_pbf_5kb"></a>

### Requirements

- Free space at the bottom of a document page is to be printed with advertising.
- There are two graphics to choose from, the more important of which is in two different sizes and should be printed preferentially.

<a id="section_gvn_pbf_5kb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template for a letter (see [Creating a layout for a letter](20-define-layouts.md#section_ey1_cv4_jhb))
- Advertising graphics as described in the request.

1. Open the layout package **Brief.pageLayouts** in the **Layouts** folder.
1. On the first page of the layout package, use the context menu to create a new region and name it MarketingImportantLarge in the *Properties*view.
1. Place the region so that it occupies the lower part of the Body region.
1. Continue to create and name the **MarketingImportantSmall** and **Marketing** regions and position them accordingly.

    Make sure that the largest region, **MarketingImportantLarge**, appears in the Regions list on the left side of the designer before the other regions for Advertising. The order of the regions in the layout package determines which optional container will be printed in the template if more than one of them fit in the available space on the page. The regions can be selected using the arrow icons  and  above the regions list.
1. Copy the three regions for advertising, paste them also on the default page of the layout package and adjust their size and position. Save the layout package.
1. Open the document template.
1. In the template, insert the graphics into the containers using the context menu in the structure tree *Insert - Graphics* and adjust their sizes if necessary.
1. Focus the containers in the *structure tree* and change the container type to*Optional container* using the *Change* container type context menu.

    Optional containers are only displayed once in the document and only one optional container of the same ID is used at a time.
1. Therefore, in the properties window, assign the ID **Marketing1** for the preferred graphic, which is available in two different sizes, and the ID **Marketing2** for the other graphic.

    In this way, you ensure that the important graphic is output if there is sufficient space, and the less important graphic is output once on subsequent pages if necessary.

**Good to know...**

|   |
| --- |
| - Regions configured with the properties *Production on last page* and *Scope last page* can also be used as targets for optional containers. In this case, the corresponding containers are handled according to their scope in the order Section - Logical Document - Document, corresponding to the element nesting.<br>&nbsp;&nbsp;&nbsp;&nbsp;Example: You have two overlapping regions in a template with *Production on Last Page = Last Page Only*. One has the Last *Section* Page as the *Scope Last* Page, the other has the Last Page of the Logical *Document* as the *Scope Last* Page. When formatting a last page of the logical document, optional containers that reference the region on the last page of the section are handled first. If there is enough space for the region and its contents, it will be used. Optional containers referencing the region on the last page of the logical document are handled next. If the space is already occupied by the Optional Containers of the section, the Optional Containers of the Logical Document will not be used.<br>&nbsp;&nbsp;&nbsp;&nbsp;For more information about the *Last Page Production* and *Last Page Scope*  properties, see [Properties description](36-reference.md#section_vr4_5tw_xqb).<br>- Optional containers are ignored by the TONIC HTML Renderer and the TONIC Scriptable Renderer. |

<a id="section_p3s_g5y_vnb"></a>

## Creating dynamic charts

Charts of different types, such as pie charts, bar charts or XY charts can be created in M/TEXT TONIC. The data for the charts can be obtained from both static and dynamic data model nodes.

<a id="section_uzb_sts_jwb"></a>

### The requirements

- A pie chart is to be created from existing dynamic data of an invoice and inserted into the document.

<a id="section_vzb_sts_jwb"></a>

### The implementation

**Prerequisite.**

The following elements must be prepared:

- Document template of an invoice, as created in 3.4.4.
- Data model **Invoice**, in which a multiple occurring node **contract**contains the nodes **art** and **gross**, an associated mapping and associated test data.

1. Open the document template.
1. In the *structure tree*, navigate to *Section - Container* in the first model.
1. Insert a diagram at the container level using the context menu *Insert - Diagram.*
1. The Diagram Wizard opens.
1. Select **Cake** under *Type*and optionally assign a name for the diagram. Click Next.
1. Add data to the chart by clicking *Add.*
1. Under *Data Series - Name*, enter a name of your choice.
1. Under *X-axis - Data*, enter **$Invoice.contract.contract.type**. You can also use the input help with &lt;Ctrl&gt; + &lt;Space&gt;.
1. Under *Y-axis - data*, enter **$Invoice.contract.contract.gross**. You can also use the input help with &lt;Ctrl&gt; + &lt;Space&gt;.
1. Click Finish. The chart is inserted.
1. Change the height and width of the chart under *Properties - Advanced* so that the chart is easily visible. For example, give it a height of 12 cm and a width of 21 cm.
1. You can customize the appearance of the diagram. To do this, select the diagram.
1. In the right panel, switch to *Properties - Advanced.*
1. Select *Defined Styles* at the bottom.
1. Under *ChartStyle* you can add different styles for the chart.

    Select Default font size and assign the value 11 for a font size of 11pt.
1. The chart is now ready to be created and customized.

**Good to know...**

|   |
| --- |
| - The **type of** the diagram can be changed afterwards. Focus on the chart and change the *Chart* Type entry under *Properties - Advanced*.<br>- Under *Properties - Advanced*you can also change the **data model nodes of** the chart. To do this, select *Data* and click ...<br>&nbsp;&nbsp;&nbsp;&nbsp;A chart can have several entries under Data Series and thus represent several data records in one chart.<br>&nbsp;&nbsp;&nbsp;&nbsp;To do this, select *Add* in the chart data dialog.<br>- The available **chart types** are: XY, Areas, Pie, Ring and Bar.<br>- In a pie or ring chart, the **data model node of**the X-axis determines the labels of the circle segments.<br>- The markings of values in XY and area charts can be changed or removed completely if there are too many markings.<br>&nbsp;&nbsp;&nbsp;&nbsp;To do this, add the *ChartStyle* *Diagram, Markers*. Via \[...\] a dialog opens in which you can insert a new marker style and then change it as desired. |

<a id="section_bkp_2fw_n4b"></a>

## Insert Inline Graphics

An inline graphic is a graphic file that is surrounded by text. The following example shows how to include it in the text.

<a id="section_pqp_2fw_n4b"></a>

### The requirements

- A graphic is to be inserted directly into a text.

<a id="section_fwp_2fw_n4b"></a>

### The implementation

**Prerequisite.**

The following elements must be prepared:

- document template
- a graphic in a parent, general folder

1. Open the document template.
1. In a paragraph, enter the text **Simply communicate digitally**.
1. At the end of the text, open the context menu and choose *Insert - Inline Graphic*.
1. In the dialog, select the graphic from your workspace that you want to insert.
1. Continue writing: **with kwsoft.**
1. The graphic is now fitted into the text and the text flows around it.

**Good to know...**

|   |
| --- |
| Depending on the size attributes, inline graphics are treated differently by the formatter:<br>When formatting an inline image, the formatter actually calculates the size of two objects, the rectangle in which the image is placed and the size and position of the image within that rectangle.<br>First, the size of the outer rectangle is determined based on the following criteria:<br>1. If an absolute graphic width or height is specified, the rectangle will have that size. Example:<br>&nbsp;&nbsp;&nbsp;&nbsp;```xml<br>&nbsp;&nbsp;&nbsp;&nbsp;<Width>1.0cm</Width><br>&nbsp;&nbsp;&nbsp;&nbsp;<Height>1.0cm</Height><br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>1. The properties *FillContainerHeight* as well as *FillContainerWidth* have priority next. The formatter uses *FillContainerHeight=true* and/or *FillContainerWidth=true* to calculate the graphic box so that it completely fills the available space. In the case of an inline image, *FillContainerHeight* means the height of the current span (i.e. the configured font size) and *FillContainerWidth* means the width still available in the current line.<br>&nbsp;&nbsp;&nbsp;&nbsp;```xml<br>&nbsp;&nbsp;&nbsp;&nbsp;<FillContainerHeight>true</FillContainerHeight><br>&nbsp;&nbsp;&nbsp;&nbsp;<FillContainerWidth>true</FillContainerWidth><br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>1. If no explicit size is specified and the *FillContainerWidth* and/or *FillContainerHeight* property has the value *false*, the formatter uses the original size of the graphic. However, to avoid the graphic not fitting into the available space, the size is reduced if it is too large. For inline graphics, the maximum width is the full width of the current line and the maximum height is the height of the current region. The *stretch*property is also taken into account. If the value is *scale_to_fill*, the rectangle is left as it is. If the value is *original_size* or *keep_aspect_ratio*, the width or height of the rectangle is reduced so that the width to height ratio matches the width to height ratio of the image.<br>&nbsp;&nbsp;&nbsp;&nbsp;```xml<br>&nbsp;&nbsp;&nbsp;&nbsp;<Stretch>keep_aspect_ratio</Stretch><br>&nbsp;&nbsp;&nbsp;&nbsp;<FillContainerHeight>false</FillContainerHeight><br>&nbsp;&nbsp;&nbsp;&nbsp;<FillContainerWidth>false</FillContainerWidth><br>&nbsp;&nbsp;&nbsp;&nbsp;```<br>Now that there is a target rectangle, the other graphics properties come into play to determine the actual graphics size and position within that rectangle.<br>1. The *Stretch* property is now taken into account. With *Stretch=scale_to_fill*, the graphic completely fills the rectangle calculated above. With *Stretch=keep_aspect_ratio* the graphic fills the width or height of the rectangle completely, but the other dimension is calculated so that the aspect ratio remains unchanged. *Stretch=original_size* takes the original image size. If it is larger than the target rectangle, it is shrunk to fit the rectangle (works the same as *stretch=keep_aspect_ratio* in this case *)*.<br>1. Now that the rectangle and image sizes are calculated, the graphic is placed inside the rectangle according to the *HorizontalAlignment* and *VerticalAlignment* properties. If the graphic is smaller than the rectangle in one of the dimensions, it will be placed horizontally left/center/right or vertically top/center/bottom depending on the alignment value. |

<a id="section_fxb_rqz_c5b"></a>

## Let text flow around graphic

Graphics can interrupt the text, be wrapped by it or be positioned in the background. This example shows an implementation.

<a id="section_hjc_rqz_c5b"></a>

### The requirements

- A graphic is to be surrounded by text.

<a id="section_ijc_rqz_c5b"></a>

### The implementation

**Prerequisite.**

The following elements must be prepared:

- document template
- a graphic in a parent, general folder

1. Open the document template.
1. Enter text.
1. In the text at the end of a paragraph, open the context menu and choose *Insert - Graphic*.
1. In the dialog, select the graphic from your workspace that you want to insert.
1. Focus on the graphic and open the Properties view.
1. In the *Graphic* tab, under *Text flow*, select the *Left around* graphic value.
1. The text that follows the graphic in the template is now output to the left side of the graphic.
1. Increase the *Position - Horizontal* value to move the graphic away from the right edge of the page.
1. Use the *Inside Distance - Left* value to increase the distance between the text and the graphic.
1. The graphic is now fitted into the text and the text flows around it.

<a id="section_kgk_w31_b5b"></a>

## Automatically trim content if necessary

When working with dynamic templates and custom data, it can happen that a text does not completely fit into the container provided for it. The following example shows how you can automatically truncate lines when necessary.

<a id="section_irk_w31_b5b"></a>

### The requirements

- In an address field, less important lines (in the example, the city district, among others) are to be shortened automatically if there is not enough space.

<a id="section_jrk_w31_b5b"></a>

### The implementation

**Prerequisite.**

The following elements must be prepared:

- Address model (see [Insert address data into a letter](22-embedding-data.md#section_zk3_mvw_jhb))

1. Open a document template with the address model.
1. Click on the city district in the address in the content window and focus on the corresponding paragraph in the structure tree.
1. Open the *Properties* view. In the tab *Advanced* add at the bottom via the symbol  icon at the bottom to add the style property *Truncation allowed (minimum output lines)*.
1. In the example, the data for the postal code and city are in the same paragraph as the city district. The city district is to be truncated if necessary. Therefore, the value **1** is specified as the minimum output lines, so that the ZIP code and city are output.
1. In the example, the address addition is to be deleted completely if necessary. To do this, focus on the corresponding paragraph in the structure tree and again add the style property *Truncation allowed (minimum output lines)*. Assign the value **0**.
1. If the address model is now referenced in a template with a smaller address field or if some paragraphs take up additional lines, the number of lines is automatically reduced at the specified points.

<a id="title_t4q_yw5_gpb"></a>

[Text Administration chapter index](README.md)
