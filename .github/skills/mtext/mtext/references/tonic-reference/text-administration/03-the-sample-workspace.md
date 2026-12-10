<a id="chapter_etp_4lz_1r"></a>

# The sample workspace

Our sample documents, which you can load into your workspace from the M/Workbench start screen, use the starter framework from *kwsoft*. This framework was developed by us based on our years of experience in customer projects and covers common business process requirements to simplify template development.

- Partial document types for implementation
- Output control
- Alternative recipients, representatives, authorized agents
- Copy, duplicate control (also to different recipients)
- Dark/light processing
- User interaction
- Corporate identity/corporate design, styles
- Attachments/enclosures

You can use the starter framework as a starting point for your own framework.

Once customized to your individual requirements (fonts, layout, business details, data models, etc.), these library projects can be hidden when you create new or further develop your documents and are thus protected from unwanted changes. The document designers work within a predefined framework, the logic for the document structure does not have to be rethought and redefined for each document.

Display the framework after opening our sample templates via the icon  icon in the structure tree toolbar and get a first overview of the functionalities in M/TEXT TONIC using our sample documents.

**Note.**

For more detailed information on the design, structure or customization options in the framework, please contact our consultants.

<a id="section_c5z_wbj_5wb"></a>

## Examples of template development

This chapter shows examples of the use of various functionalities in the area of template development. The technical details will be discussed in more detail in separate chapters.

You can initiate the creation of the **sample projects** on the Welcome page of M/Workbench. Via this welcome page you also import the **standard configuration** with the projects *Configuration*, *Fonts* and *Framework*. These are adapted to the sample projects.

The page is automatically displayed when M/Workbench is started for the first time and can also be called up later from the help menu at any time.

The welcome window of M/Workbench

The project names of the sample projects all have the prefix **Demo_**. In the templates you will find the common components needed to create a business letter in M/TEXT TONIC.

<a id="section_d5z_wbj_5wb"></a>

### Cover letter with attachment

In the **WelcomeLetter.** template in the **Demo_CustomerService/Templates** project, a simple business letter with attached terms and conditions is implemented.

**Note.**

Make sure that the lock  in the structure tree is closed. This locks models from the project framework. This means that they cannot be changed and only their names and *content extensions* are visible in the structure tree.

Such a business letter is composed of

- Elements that are present by default regardless of the content (e.g. logo and sender line)
- text lines that are always positioned in the same way but change in content (e.g. address, salutation, contact data)
- application-related sections (e.g. the letter text itself).

Only the actual content of the letter is stored in the template. The standard elements (logo, sender, etc.) as well as the content from the data retrieval are attracted from the framework.

<a id="section_e5z_wbj_5wb"></a>

#### WYSIWYG in the template designer

In the template designer you can see the WYSIWYG editor in the center. It shows the template as it will look later. Click once in the letter text. On the left side in the structure tree you can see the structure of the template with the focus on the current position.

Here you can see that translations in different languages are defined for the paragraphs in the letter text. Switch to the test case *Data* **03** in the views on the right side - the complete letter will then be displayed in German, because the data situation has changed and the document language is now German.

<a id="section_f5z_wbj_5wb"></a>

#### Selection

If you position your cursor in the text with the red bullet points, you will see in the structure tree that the paragraphs are in a parent element *SELECTION*. These paragraphs are made available to the user for selection in the runtime environment. You can see the definition of this selection and the associated paragraphs in the properties window on the right when you select the respective elements in the structure tree.

By activating the checkbox at the paragraphs, you can display the output of the non-preallocated paragraphs in the document and thus simulate the user selection.

<a id="section_g5z_wbj_5wb"></a>

#### Styles

On the second page of the template the General Terms and Conditions start. The GTC use a part document style as layout, which always starts on a front page and outputs the content duplex.

The formatting (column formatting, font size) is also defined here using the styles defined in the framework, which are displayed in the properties window after selecting an element in the structure tree. For the text paragraphs, you can find them at the parent element Container, which inherits the properties to the paragraphs without its own style assignment.

Click once in a heading. In the *Properties* view, you will see that the appropriate *paragraph style* has been assigned. The style not only determines the appearance of the paragraph, but also ensures that the heading appears in the T&C table of contents.

A paragraph style affects the entire paragraph. Do you want to highlight only a paragraph part? Select the text in the designer and choose the *text style* **Highlight in company color**.

<a id="section_h5z_wbj_5wb"></a>

#### Table of contents

How do the headings get into the table of contents? Via *markers*. Each heading is automatically assigned a marker via the style. The contents of these markers are output line by line in the table of contents via a *marker loop*. In each line, the numbering of the marker, its content (i.e. the heading) and the page number of its occurrence are referenced.

<a id="section_i5z_wbj_5wb"></a>

#### Numbering/enumeration

Now click in one of the enumerations contained in the T&C. To add a new bullet point, go to the end of the bullet and press Enter. A new paragraph will appear with the default bullet character.

The Framework's part document types contain a numbering object called **Default**. This numbering object determines how numbering and bullets are formatted in the part document type.

<a id="section_j5z_wbj_5wb"></a>

### The depot overview

Our second example creates a letter with a tabular overview of a depot portfolio. The corresponding template **PortfolioOverview.template** can be found in the folder **Demo_FinancialServices/Templates**.

<a id="section_l5z_wbj_5wb"></a>

#### Dynamic table

When you click into the table, you will see in the *data view* the asset types that were passed to the **PortfolioTable** module under the name **position** from the parent **PortfolioOverview** module.

The *Table* item in the structure tree shows in the *properties* view the definitions of the table, for which different table headers and table footers are defined for the first and subsequent pages.

Change the test cases in the data view! As you can see, the positions are built dynamically, the subtotal and grand total in the table footers update automatically according to the positions using the defined markers.

<a id="section_m5z_wbj_5wb"></a>

#### Interactivity

In the M/TEXT TONIC editor, the user is guided through the editing steps of the document via the **guide**. In the **PortfolioOverview.template**, open the User Interaction Designer once using the icon  icon in the toolbar. You will see the **Guide** configuration area where the action and content links are prepared for the end user. The **Data** area prepares the fields that are available to the user in the editor for data entry or control.

<a id="section_u1b_y3k_xwb"></a>

#### Alternative recipients

The framework is structured in such a way that the documents are prepared for different/additional recipients depending on the data situation when they are sent to the output system M/OMS. It is implemented in such a way that the original document is always displayed in the editor. The complete document is only generated when it is transferred to M/OMS.

Select the test case **Data 05** or **Data 06**. The test data in **Data 05** contains a proxy for the actual recipient of the letter, the test data in **Data 06** contains another recipient who should also receive the complete letter.

In M/Workbench, you can view the final print formatting with all parts of the document if you set the *OutputMode* metadata to *OMS* after selecting the appropriate test cases.

The content in the editor will change as a result. With the data from test case **Data 05**, an additional cover letter to a deputy is now generated. With test case **Data 06**, the original letter is additionally prepared with its own cover letter to an additional recipient.

The **Send** action link, which is provided via the framework for each template, performs this operation for the user in one step.

<a id="section_n5z_wbj_5wb"></a>

### Create template and outsource models

See for yourself how easy it is to create a new template based on our framework!

In the **Demo_CustomerService/Templates**project, copy the **Letter.** template and paste it into the same folder under a different name, for example **MyLetter**.

As you can see, the regions from the layout are already partially filled with content. This default content is provided by the framework.

You can directly start inserting textual content into the **Letter** Content extension. To do this, first create a new paragraph using the context menu in the structure tree and start writing.

The text automatically presents itself in the defined default style, which you can adjust at the Paragraph element in the *Properties* view.

**Note.**

The styles used so far are defined in the **Default.styleCollection** file. This can be defined either for each project individually or in a referenced project, e.g. in the project **framework**.

Do you want your new text to be used in other templates as well? Then simply extract it into a separate model using the *Extract* model function in the context menu. The template is automatically adapted and the newly created model is called directly.

Do you want to insert a prepared text? Go to the appropriate place in the Designer and select *Insert -* Model in the context menu. All defined models that match the type of insertion point will be offered for selection and can be inserted directly.

<a id="section_ttf_gjl_qwb"></a>

## Overview of concrete use cases in the example workspace

The following overview shows in which resource in the example workspace you can see the implementation of which use cases.

**Note.**

Switch on the icon  icon in the structure tree toolbar to display the framework resources as well.

| Workspace | Use case | Resource |
| --- | --- | --- |
| Formatting | Cascading style definition | Framework\\Default.styleCollection<br>Letter<br>TermsAndConditions |
|  | Numbering: formatting without spacing after, as a block | Framework\\Default.styleCollection<br>Enumeration |
|  | Numbering: different formatting | WelcomeLetter.template<br>model Lorem4 Enumeration.model |
|  | Content extensions | All templates |
|  | Layouts and Responsive Layouts | Framework\\Default.styleCollection<br>Letter |
|  | Multi-column text | WelcomeLetter.template<br>LiabilityInsuranceTerms.model |
|  | Duplex printing | WelcomeLetter.template<br>LiabilityInsuranceTerms.model |
|  | Different footers on back pages, hiding regions on back pages | WelcomeLetter.template<br>LiabilityInsuranceTerms.model |
|  | Footnotes | WelcomeLetter.<br>LiabilityInsuranceTerms.model<br>Lorem6 Notes.model |
|  | Table with totals and subtotals | PortfolioOverview.template |
|  | Table with numbering via markers | PortfolioOverview.template |
|  | Table formatting with named styles for subheadings and subfooters | PortfolioOverview.template |
|  | Barcode with clickable link (in PDF and HTML) and wrapping text | WelcomeLetter.template<br>Lorem7 QRCode.model |
| Guide, data input area | Part selectors (selection) | WelcomeLetter.template<br>WelcomeLetterContent.model |
|  | input data in the selected part of the part selector | WelcomeLetter.template<br>ChildrensAdvertising.model |
|  | Action link (guide) to print to OMS | All templates,<br>Message.model |
| Models | Non-editable models | WelcomeLetter<br>.template<br>Lorem2.model |
|  | Editable text, resolvable models | WelcomeLetter<br>.template<br>WelcomeLetterContent.model |
| form.io | open form.io dialog | PortfolioOverview.template |
|  | Use custom CSS in form.io dialog | PortfolioOverview.template |
|  | Using a custom validation function with access to the $context object | PortfolioOverview.template |
| marker | Grand total in a table | PortfolioOverview.template |
|  | Table of contents with two levels | WelcomeLetter.template<br>LiabilityInsuranceTerms.model |
|  | Marker definition from style | Heading1<br>Heading2<br>Heading3 |
| Data | Sorting | PortfolioOverview.template<br>portfolio.datamodel |
|  | Calculate sums | PortfolioOverview.template<br>portfolio.datamodel |
|  | Attachments from file system | Letter.model |
| Translations | Data model node | WelcomeLetter.template<br>Subject1<br>Subject2 |
|  | Text, content extensions | PortfolioOverview.template<br>Subject |
|  | Test cases with different languages | German: Daten_03.xml, Daten_06.xml<br>English: Data_02.xml, Data_07.json |
| Shipping | Alternative recipients | All templates, control via metadatum *OutputMode* |
|  | Copies to different recipients | All templates, control via metadatum *OutputMode* |

[Text Administration chapter index](README.md)
