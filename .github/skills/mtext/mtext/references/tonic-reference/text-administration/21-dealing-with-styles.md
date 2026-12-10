<a id="section_bmc_kvk_kkb"></a>

# Dealing with styles

Styles play a major role in the design of document content with M/TEXT TONIC. Examples of style properties include font size and font type, as well as the vertical spacing in front of an element or its indentation. Layouts are also incorporated into a document template by assigning styles.

The *Default.styleCollection* manages all globally valid styles. There are named styles that can be assigned to an element in the document template. If unnamed styles are stored in the style collection, they are assigned as generic styles to all corresponding elements in referencing document templates as default values.

To create a style collection, focus the target project in the Project Explorer and select *New - Other - M/TEXT TONIC - TONIC Style Collection* in the context menu. If you set the *Include default styles in TONIC style* collection option, the new style collection will already contain some predefined styles.

Constants that can be used in the styles are maintained in the *Constants* section of the *Default.styleCollection*. To specify a constant instead of a direct value, switch the input via the context menu:

**Cross reference.**

For more information, see [Properties and styles](08-properties-and-styles.md#section_dwq_y2m_zcb).

<a id="section_nn3_nz3_j4b"></a>

## Define new styles

<a id="title_rss_15h_l4b"></a>

This example shows how to create new styles in the *Default.styleCollection*editor.

<a id="section_b5x_1hj_j4b"></a>

### The requirements

- A new paragraph style is to be created and applied in a document template.

<a id="section_rrj_bhj_j4b"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter (see [Creating a layout for a letter](20-define-layouts.md#section_ey1_cv4_jhb) and [Including layouts in the document template](20-define-layouts.md#section_rft_jsx_43b))
- a style collection *Default.styleCollection*

1. Open *Default.styleCollection* in the project explorer under *General*. The editor window opens.
1. Select *Add Style* in the upper right corner.
1. Select *ParStyle*.
1. In the editor window, focus on the new *ParStyle*.
1. Above  add the *Name* property to the *ParStyle* and assign the value **nine**.
1. To have the name of the style displayed in the user or document language in the user editor, add the Title element above the ParStyle and assign the value nine.  element and assign the value **nine**.
1. Then click on the three dots at the right edge of the field. In the dialog that opens, you can specify translations in all project languages.
1. Add a *SpanStyle* to the *ParStyle* via  to add a *SpanStyle*.
1. Add the property *FontSize* to the *SpanStyle* and assign the value 9.
1. The new paragraph style is now created. Save the *Default.styleCollection.*
1. Open the document template.
1. Focus the static container **Sender line** in the content window by clicking on it and enter the following text: **Company Unlimited - Linnéstr. 1 - 3 - 79110 Freiburg,** Germany
1. Select the text in the content window. In the *Properties* view in the *Text* tab, you can now select paragraph style **nine** for the text.

**Good to know...**

|   |
| --- |
| - Styles can also be defined for any other element of the document model in the **Default.styleCollection**- e.g. for tables, sections, annotations etc. If you want to apply a style to a corresponding element in the template, add the *Basic style* property in the *Advanced* tab of the *Properties* view and select the name of the style.<br>- To expand or collapse all styles in the style collection, use the keyboard shortcuts *CTRL + Numpad "+"* or *CTRL + Numpad "-"*. |

<a id="section_azw_n43_f3b"></a>

## Modifying styles defined in the Style Collection in the Template Designer

This example shows how to modify styles already defined within a template.

<a id="section_cdx_n43_f3b"></a>

### Requirements

- A paragraph in the static container **Contact of** a letter is to be styled with the paragraph style **nine** and additionally printed in bold.
- The bold print should apply globally to all paragraphs with paragraph style **nine**.

**Warning.**

Before a style is changed globally, it should be checked in which places it is still used. All paragraphs referencing the style will adopt the changes.

<a id="section_wgx_n43_f3b"></a>

### The implementation

**The following elements must be prepared:.**

- document template of a letter
- a style collection *Default.styleCollection* with the paragraph style*(ParStyle*) **nine** defined in it, which sets the font size to 9pt (see [Define new styles](#section_nn3_nz3_j4b))

1. Enter the text **It takes care of** you into the static container **Contact** of the document template of a letter.
1. Open the *Properties* view and the Text tab. At the very top, select **nine** as the *paragraph style*.
1. The paragraph now references the style and is displayed in font size 9pt. To give the paragraph style the additional property of being bold, in the structure tree, focus on the paragraph part contained in the paragraph (Span) **It takes care of** you, since the font style is a property of the paragraph part.
1. To change the properties of the style, focus on the paragraph part in the structure tree and open the *Advanced* tab in the *Properties* view. In the lower area you will find the tab *Styles applied*.

    Here all styles applied to the paragraph part are displayed hierarchically and can be changed.

    For each applied style, the type of style and the parent style as well as a possibly existing name are indicated in the upper left corner. In this case, for example, the paragraph part style*(SpanStyle*) listed second is a child style of the paragraph style*(ParStyle*) **nine**.

    To the right of the button  button*(Add style property*) it is indicated where the style is defined (in the template or in a style collection). If you hover the mouse cursor over the *Default.styleCollection* specification, it also indicates where the style collection is stored. By clicking on the specification, the style collection can be opened.

    The order of styles in the applied styles corresponds to the inheritance hierarchy. The list starts with the style that is "closest" to the element. It is the embedded element style that is present in each element. This is followed by the styles that the element has inherited. If there are conflicting entries, the style properties higher up will override the style properties lower down.

    To add a new style property to a style, the button *(Add style* property) button is used. In this case the style property can be added either to the paragraph part itself, to the named style **nine** or to the generic style of *Default.styleCollection.*
1. To assign the additional style property *Bold Print* to paragraph style **nine**, press the button *(Add style property*) button of the style, in this case the middle one. Select the *Font style* element from the drop-down menu by double-clicking it.
1. The *Font style* element has been displayed as another style property. Use the drop-down menu to select the *Bold* property.

    The paragraph style has now been changed in the Style Collection and all paragraphs that reference it will inherit the new style property. So this change may affect other document templates under certain circumstances. If the bold print is only to be applied locally, this can easily be done via the *Properties* view and the Text tab. This will cause the style property to be assigned to the embedded element style and thus only affect the element.

**Good to know...**

|   |
| --- |
| - Style properties that have been overridden by other style properties are shown crossed out in the *Applied Styles*tab.<br>- For more information on inheriting style properties, see [Properties and styles](08-properties-and-styles.md#section_dwq_y2m_zcb). |

<a id="section_axs_pp3_ksb"></a>

## Creating Responsive Styles for HTML

To support responsive design of documents, variants can be assigned to a style, which only have an effect if the current screen width matches the specifications of the style variant. This example shows a use case for this.

<a id="section_yp5_pp3_ksb"></a>

### The requirements

- A paragraph part in the text is to be displayed in bold in responsive formats depending on the media width.
- The font size should vary depending on the media width. On a desktop PC, the font is to be output larger than on a smartphone.

<a id="section_zrv_pp3_ksb"></a>

### The implementation

**The following elements must be prepared:.**

- Document template of a letter with a *Responsive Layout* (see [Create a Responsive Layout for a Letter](20-define-layouts.md#section_gb3_sbn_3pb) and [Including Responsive Layouts in the Template](20-define-layouts.md#section_uzc_wbn_3pb))
- a style collection *Default.styleCollection*, in which the color constant *CDmajor* is predefined with your company color in the *Constants* section.

1. In the project explorer, open the *Default.styleCollection of* the project.
1. Open the style with which the default text is provided ( **Default** in the example). This style should assign different font sizes to the text depending on the media width.
1. At the *SpanStyle*, create a new style variant *SpanStyleVariant*.
1. Assign the *minimum media width* **Mobile, Landscape**, and the *font size* **80%** to the style variant. Note that instead of Mobile, **Landscape**, the defined pixel value is displayed.
1. Create more style variants for the other media widths and adjust the font size accordingly. Note that the Minimum Media Width value is displayed blank when you select **Mobile, Portrait**.
1. By default, the relative font size value refers to the base font size of 12.0pt. Add the Base Font *Size* style property to the *SpanStyle*. If required, you can now change the base font *size*. The change then affects the font sizes at all media widths.

    You have configured the font size of the **Standard** style to depend on the media width.
1. The paragraph part in the text that contains the name of your company (in the example **Company Unlimited**) should normally be displayed in red font. For media widths greater than 1200px (desktop), the font should also be printed in bold. Create the new *SpanStyle* **CompanyInText** in the *Default.StyleCollection* file and give the style the predefined font color **CDmajor**. This is defined in the *Constants* section of the style collection. You can activate the input of constants via the context menu.
1. Then create a *SpanStyleVariant* and select the *minimum media width* *Desktop*.
1. Assign the *Font Style* style property and select the *Bold* value.
1. You can check the appearance of the styles in M/Workbench. Open the template that references the **Standard** and **CompanyInText** styles and switch to Responsive mode.

**Good to know...**

|   |
| --- |
| - If multiple style variants are specified, the scope of each variant is limited in terms of media width. The variant takes effect from the value specified for *Minimum media width*. A maximum media width is not defined, but the validity of the style variant ends as soon as the screen is so large that a style variant takes effect whose minimum media width is greater.<br>- The style variants are used if the output was created via the TONIC HTML Renderer and within the Responsive mode of the TONIC User Editor and M/Workbench. In formats that are not responsive, the style variants are ignored.<br>- Each type of style can contain style variants (e.g. a table style can contain *TableStyleVariants* ). |

<a id="section_ttx_b3g_kyb"></a>

## Highlight text parts of a letter

There are many ways to present elements in a letter in a visually prominent way. Below are some examples that can be realized with the help of style properties.

You can apply the style properties in two ways:

- In the Properties view of the *Text* tab, you can select predefined paragraph, span, table and numbering styles. You can also make a number of style settings that are saved directly to the selected element.
- Some style properties can only be applied via the *Advanced* tab in the Properties view. Here you also have an overview of all used and defined styles and can make all style assignments that are available to you in the Text tab.

    **Note.**

    If you want to apply a style property to a paragraph part/span via the *Advanced* tab, note that you must first separate the paragraph part in the paragraph, e.g. via the context menu function *Constitute Span*.

| Highlighting | Example | Implementation |
| --- | --- | --- |
| Underlining, bold, italic text |  | Style property<br>Font style |
| Change font color |  | Style property<br>Text color |
| Change font size |  | Style property<br>Font size |
| Set frame |  | Style property [Border](36-reference.md#Stil_Umrandung)<br>**Note.**<br>Use the *Padding* style property on the same element to get a space between the frame and the content. |
| Use background color |  | Style property<br>Background color |
| Position elements centrally in the available space - vertically |  | Style property<br>Vertical Position in parent element |
| Position elements centrally in the available space - horizontally |  | Style property [Horizontal position in parent element](36-reference.md#Stil_HorizontalePositionElternelement) of containers, tables and images with fixed width.<br>Limiting the content horizontally is achieved by nesting the content in a container or table. Set the *Columns Definition* style property on the container, which contains a column with a defined width. If you have nested the content in a table, give the column a defined width. To do this, "grab" the edges of the table and move them. |

[Text Administration chapter index](README.md)
