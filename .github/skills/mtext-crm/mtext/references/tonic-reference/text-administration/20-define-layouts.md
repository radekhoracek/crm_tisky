<a id="section_wx1_cv4_jhb"></a>

# Define layouts

Layouts are the basis of a document template in M/TEXT TONIC. A layout resource contains predefined regions into which content is inserted in the document template.

In the following, the creation of a layout is described in theory. Concrete instructions based on examples follow in the next sections.

The procedure for creating a layout starts with creating a layout package, e.g. in a **Layouts** folder, using the context menu *New - TONIC Layout Package*. The layout package will be opened in the M/TEXT TONIC layout designer. Using the context menu *New Region* you can add regions here, to which you assign a *name* and *size* in the *Properties* view.

**Example.**

Make sure that the regions are the right size when you define the layout. If the content in the document template does not fit into a region, this leads to an error message. The **Body** region contains the continuous text and is the only region whose content continues on the next page if the size of this region is exceeded. Therefore, it is spread over several pages.

By using guidelines, you can place the region in the right place. Guidelines can be created and precisely positioned by double-clicking the ruler on the page margin. You can easily move regions with the mouse and pin them to guidelines. Other procedures, such as stretching and moving regions by eye, can also be implemented in the WYSIWYG editor.

**Warning.**

When resizing a region in the *Properties* view, keep in mind that regions can extend no further than the edge of the page. Wide regions or those that are far to the right may need to be moved before you can resize them.

Layout design determines the order in which regions are stacked on the page. A region that is overlapped by another cannot be focused directly in the Layout Designer as well as the Template Designer. The stacking order of the regions can be seen in the *Regions list*on the left side of the Layout Designer. The regions listed at the very beginning of the structure are at the lowest level in the document. Using the arrow keys  and  you can move regions to lower or higher levels.

The list of regions can be displayed or hidden using the context menu in the Designer.

**Good to know...**

|   |
| --- |
| - The *name of* a region is used to address the region later in the template to assign content.<br>- If a layout or layout package contains many regions, it can result in a cluttered image due to many guidelines. Guidelines can be deleted by clicking the guideline stop on the ruler and pressing the &lt;Del&gt; key. Alternatively, regions can be detached from guidelines using the context menu, which can then be moved to the left or upper edge. If all regions are marked first with the shortcut &lt;Ctrl&gt;+&lt;A&gt;, all guidelines can be detached at once via the context menu.<br>- For printed documents, the first page of each layout package is printed on a new front page by default.<br>- If texts or form fields are to be displayed rotated in a document template, this can already be specified during the layout definition. A region can be configured accordingly in the *Properties* view under *Content rotation*.<br>&nbsp;&nbsp;&nbsp;&nbsp;**Example.**<br>- As a design aid, a background image can be specified in the *Properties*view.<br>- To check a finished layout, a template with regions and guidelines can be exported from M/Workbench to an output format. To do this, use the button  and export the template. |

<a id="section_ey1_cv4_jhb"></a>

## Creating a layout for a letter

This example shows how to create the layout for a letter. You can reference the layout later in a document template. This way, the contents of the letter will always be output in the right places.

<a id="section_hy1_cv4_jhb"></a>

### The requirements

- A template layout is to be created for a letter to be printed on one side.
- On the first page, the address, the return address, the contact data of the clerk, the board bar and the company logo are to be printed. This part of the layout should be reusable in other correspondence.
- A reference line is to be output before the actual letter content.
- On subsequent pages, the logo and the name of the addressee should be printed with the addition **PageNumber to Write To**.
- For letters with more than one page, a reference to the next page should be printed in the footer (**.../PageNumberFollowingPage**).

<a id="section_ky1_cv4_jhb"></a>

### The implementation

1. For the sake of clarity, create a new resource **Cover.pageLayout** in a subfolder **Layouts** in a general project that will be referenced later by the template projects **.** To do this, open the context menu on the **Layouts** folder and select *New - TONIC Layout*. Enter Cover **Letter** as the *file name*. The layout file opens automatically.
1. Open the context menu in the M/TEXT TONIC layout designer and select *New Region*.
1. Focus on the region and enter Address as the *Name*in the *Properties* view.
1. In the *Properties* view, enter **8cm**width and 4cm height under *Size*. If you cannot change the size accordingly, the region is positioned too close to the page margin. Drag the region further to the top left of the page and try again.
1. Create a guide by double-clicking the ruler at the top of the page. In the following dialog, specify the position 2.5cm.
1. Create another guideline on the left margin with the position **3.2cm**.
1. Drag the region **address** with the mouse to the guidelines so that they turn red. Then the region is pinned to the guidelines.
1. Use the context menu of the M/TEXT TONIC Layout Designer to create the regions **Sender Bar**, **Logo** and **Contact** and position them according to DIN 5008 using the *properties*view and the guidelines.
1. You have now created a layout that can be referenced in various layout packages. If something should ever change in this part of the layout, for example the format of the logo, all you need to do is change the **Cover Letter** layout. The change is quickly applied to all referencing layout packages and document templates without much effort.
1. Then, also in the **Layouts** folder, create the Letter **.pageLayouts** layout package for the Simplex letter. This layout package will reference the **Cover** Letter layout you just created.
1. On the default page, create the new **Header**, **Footer**, and **Logo** regions and resize the **Body** region accordingly.
1. The reference to the following page in the **Footer** must not be output on the last page. To achieve this, focus the region and set the *Production on last* page property to No in the *Properties* view.
1. Now create a First Page in the layout package in the lower left corner of the Designer using the *Add.*.. button. button to create a *First Page* in the layout package.
1. In the *Properties* view, assign the *basic layout* **Cover.pageLayout** to the page **.** Then the regions defined there will be visible in the Designer.
1. Complete the page with the **Cover**, **Footer**, and **Company Bar** regions, and resize the **Body** region.
1. Your layout package for a letter is ready and can be referenced in a document template. There, content is populated into the regions of the layout package.

**Good to know...**

|   |
| --- |
| - Inherited regions are displayed softened in the designer and cannot be changed.<br>- The properties displayed in the *Properties* view always refer to the object in focus. Thus, in addition to individual regions, the page as a whole can also be focused.<br>- Regions can be copied and pasted on another page or in another layout package. |

<a id="section_oy1_cv4_jhb"></a>

## Creating a layout for a contract

This example shows how to create the layout for a contract. It can be referenced in a document template and filled with content.

<a id="section_ry1_cv4_jhb"></a>

### Requirements

- In this example, the layout for a contract is to be created.
- The document template for a contract should consist of two sections. The first section should contain the contract documents, the second section should contain the T&Cs.
- The contract should contain a specific front and back page for duplex printing.
- The contract documents shall contain a note **Please turn over** on all front pages - except the last one.
- The page number should be printed at the bottom center of the page in the contract.
- On all pages of the GTC - except the first one - the page number should be displayed at the bottom of the outer side of the page.

<a id="section_uy1_cv4_jhb"></a>

### Implementation

1. For the sake of clarity, create two layout packages, **Contract.pageLayouts** and **GTC.pageLayouts**, in a subfolder **Layouts** in a general project that will be referenced later by the template projects.
1. In the Designer of the **Contract.pageLayouts** layout package, add a front page and a back page to the layout package by clicking the *Add*... button in the lower left *corner of* the Contract.pageLayouts layout package.
1. On the front, add a region **footer** and name it as described in [Define layouts](#section_wx1_cv4_jhb). Place the footer in the bottom right corner of the page. This region will contain the **Please Turn** note in the document template.
1. Focus the region and in the *Properties* view, set *Production on Last Page to* **No** so that the **Please** Turn Note is not printed on the last page of the section.
1. Create and name a Front and Back **Page Number** region and place it centered at the bottom of the page.
1. Shrink the **Body** region on the front and back so that it does not overlap with the other regions.
1. The **Contract** layout package is complete. Another layout package is created below for the T&C.
1. Open the AGB **.pageLayouts** layout package. Use the button *Add*... button in the TONIC Layout Designer to add a *front* page, a *back* page and a *first page*.
1. Add a **Header** region to the front as well as the back side, which should contain a reference in the document template.
1. For the front page, create a region **Footer_frontpage** at the bottom right of the page. For the back page, create a region **Footer_backpage** at the bottom left of the page. You need two different regions if their content (e.g. only the style assignment) is to differ on the front and back.
1. Shrink the **Body** region so that it does not overlap with the **Header**.
1. Your layout packages for a contract and T&C are ready. They can be referenced in a document template to populate the regions with content.

**Good to know...**

|   |
| --- |
| - Regions can be copied using the shortcut &lt;Ctrl&gt; + &lt;C&gt; and pasted back into other layouts, layout packages or other pages using &lt;Ctrl&gt; + &lt;V&gt;.<br>- The *Production on last page* property decides whether a region is output on the last page. The *Scope Last Page*  property determines what kind of last page this refers to. In the example, if you set the *Scope*  Last Page property of the **Footer** region to *Last Document Page (Physical)*, the region will not be output only if it is the last page of the entire document. It will be printed on the last page of the section if it is a back page. |

<a id="section_xy1_cv4_jhb"></a>

## Create layout for a return form

This example shows how to create the layout for a return form. It can be used as a basis in document templates and filled with content.

<a id="section_az1_cv4_jhb"></a>

### The requirements

- A standard layout is to be created for return forms, in which the return address is positioned so that it appears in the window of a standard window envelope.

<a id="section_dz1_cv4_jhb"></a>

### Implementation

1. In a general project that will later be referenced by the template projects, create a new resource **Return form.pageLayouts**in a subfolder **Layouts** for clarity **.**The layout file opens automatically.
1. In the lower left corner of the Designer, add a First Page to the layout package using the *Add.*.. button. button to add a *First Page* to the layout package.
1. Create a new **Return Address** region using the context menu and give it a width of 8.5cm and a height of 4.5cm in the Properties view.
1. Position the region at 23.7cm from the top margin and 2.0cm from the left margin.
1. Reduce the size of the **Body**region accordingly.
1. Leave the default page for any subsequent pages as suggested by the system.
1. Your layout package for a return form is ready. It can be referenced in a document template and content can be inserted into the regions.

<a id="section_gb3_sbn_3pb"></a>

## Create a Responsive Layout for a Letter

M/TEXT TONIC supports the creation of non-page output formats. The following task shows how to create a Responsive Layout for a letter to be read on smartphones.

<a id="section_ip3_sbn_3pb"></a>

### The requirements

- A template layout for a letter is to be created.
- The letter is to be designed for viewing on a smartphone.
- Layouts are to be created for both portrait and landscape formats.

<a id="section_jp3_sbn_3pb"></a>

### Implementation

1. For the sake of clarity, create a new resource Letter **.responsiveLayout** in a subfolder **Layouts** in a general project that will later be referenced by the template projects **.**

    To do this, open the context menu on the **Layouts** folder and select *New - TONIC Responsive Layout*. Enter **Brief** as the *file name*. The Responsive Layout file opens automatically.
1. You will see an arrangement of tiles.Here you can create regions by clicking on a tile or by "dragging" a field across multiple tiles.Create the **Contact** region in the top column using the left and middle tiles.
1. You can assign the name of the region directly. If you want to change the name, double-click on the name in the left bar under *Regions*.
1. Create the **Logo** region in the upper right tile.
1. Create the **Body**region across the entire middle row and the **Company Bar** region across the entire bottom row.
1. Next, you want to adjust the ratio of the rows to each other. To do this, in the left pane under *Rows*, set all entries from *fr* to *auto*.
1. The layout for smartphone display (portrait format ) is now ready. Press the *Add.*.. button at the bottom... and select the value *Mobile, Landscape* to create a layout for landscape display.
1. Create and arrange the regions as shown in the graphic below.
1. Your non-page layout for a letter is ready to be referenced in a document template. There, content is populated into the regions of the layout package. Depending on which device the document is accessed on, it will be displayed in the appropriate layout.

**Good to know...**

|   |
| --- |
| - Decisive for the layout in which a document is ultimately displayed is the minimum media width, which is specified in the bottom left of the bar. The minimum media width can be changed.<br>- The minimum media width of *Mobile, Portrait* is preset to *default*, i.e. there is no value for Width in this setting.<br>- To resize a region, select the region and drag the borders at the selection outward or inward.<br>&nbsp;&nbsp;&nbsp;&nbsp;d<br>- To change the position of a region, select the region and move it using drag and drop. |

<a id="section_rft_jsx_43b"></a>

## Including layouts in the document template

The properties of all elements of the document model are assigned via styles in M/TEXT TONIC. For example, paragraphs can be indented by assigning styles, paragraph parts can be given different font sizes or fonts. Numberings also get their numbering format by assigning a style.

Layout packages are included as section styles in a document template, and each section in a document can reference a different layout package.

To include a layout as a style, a section style is defined that references a layout package. The definition of this style as well as all other globally valid styles is done in the *Default.styleCollection* file. This central style collection contains named styles that can be specifically called from within a template, as well as generic styles that are the default for the corresponding elements of a template. The *Default.styleCollection* can be edited in M/Workbench using a graphical editor.

**Cross reference.**

For detailed information on styles, see [Properties and styles](08-properties-and-styles.md#section_dwq_y2m_zcb).

<a id="section_hvt_jsx_43b"></a>

### The requirements

- A prepared layout for a letter is to be included in a document template.

<a id="section_ej5_jsx_43b"></a>

### The implementation

**The following elements must be prepared:.**

- A layout package for a letter (see [Creating a layout for a letter](#section_ey1_cv4_jhb)).

1. To define a section style **letter**, first create a style collection *Default.styleCollection.* To do this, in the root folder of a general project that will later be referenced by the template projects, select *New - Other*... from the context menu. - *TONIC Style Collection*.
1. There are some already predefined default styles. These can be included directly when creating the style collection. To do so, check the option *Include default styles* in the *TONIC style collection* in the further dialog.
1. The style collection will be opened in a graphical editor. Here you can see all predefined styles with their properties and child elements. For named styles that can be specifically referenced in a document template, the name is given in parentheses after the type of style (e.g. TableStyle). The right side of the editor shows a preview of the styles. To preview a specific style, click the gray area to the right of a parent style.
1. Layouts enter the document template at the section level. Therefore, add a section style using the  icon at the top right of the editor to add a section style*.*
1. Click the  icon behind the created section style.
1. In the following selection, select the *Name* element by double-clicking on it and enter the value **Letter.**
1. Click again on the  button behind the section style and select the *Page layouts* element by double-clicking it.
1. Click in the empty box next to Basic Layout and then click the three dots to the right of the box. Here you can select your layout package in the **Layouts** folder.
1. The section style is ready. Save the style collection.
1. Create a new document template via the context menu *New - Other... - TONIC Document Template*, for the sake of clarity in the **Templates** folder. The template designer opens automatically.
1. In the document template, focus on the *section* in the *structure tree* on the left.
1. In the *Properties* view in the *Advanced* tab at the bottom, select the basic style **Letter.** All layouts created as section styles in the *Default.styleCollection* are offered here.
1. As soon as you have confirmed the selection, the regions of the corresponding layout are shown dashed in the content window of the template designer and can be filled with content.
1. Give the section a *name* in the *Properties* view (in the **Cover Letter** example). This name will be displayed in the *Navigator in* the User Editor.

**Good to know...**

|   |
| --- |
| - The structure tree can be shown/hidden in the toolbar via the icon *(Show/hide* structure tree) icon in the toolbar.<br>- For the integration of an additional layout package, a new section is required that references the corresponding style. For example, terms and conditions or forms can be output as additional sections after a cover letter. For printed documents, each section starts on a new front page. To create a new section in a document template, focus on the *document* in the *structure tree* and select *Insert -* Section in the context menu. |

<a id="section_uzc_wbn_3pb"></a>

## Including Responsive Layouts in the Template

Responsive layouts are also included as section-level styles in a document template.

<a id="section_bmd_wbn_3pb"></a>

### Requirements

- A prepared Responsive Layout for a letter is to be included in a document template.

<a id="section_cmd_wbn_3pb"></a>

### The implementation

**The following elements must be prepared:.**

- A Responsive Layout for a letter (see. [Create a Responsive Layout for a Letter](#section_gb3_sbn_3pb)
- A style collection *Default.styleCollection* with a section style **Letter** (see [Including layouts in the document template](#section_rft_jsx_43b)).

1. Open the *Default.styleCollection* style collection of a general project that will be referenced later by the template projects.
1. In the *Filter* line, type the word **Letter to** find the section style **Letter**.
1. Add the Responsive Layout style property to the **Letter**section style using the  icon to add the *Responsive Layout* style property.
1. Select Letter *.responsiveLayout* as the value and save the style collection.
1. Open a document template and focus on the *section* in the *structure tree* on the left.
1. In the *Properties* view, on the *Advanced* tab at the bottom, select the basic **Letter** style.
1. The letter is now displayed in the page-based output format. To view the document in the Responsive layout, click on the icon in the toolbar *(Switch Responsive Mode*) icon in the toolbar. The document will now be displayed in the layout that fits the width of the content window. Resize the content window to display different formats.
1. To specifically switch between the different defined output formats, select them in the top right corner of the content window.
1. You have created a template that variably adapts to the output format.

**Good to know...**

|   |
| --- |
| In order for the Responsive Layout to be available in the final document, the entry<br>Page Binding of Content |

[Text Administration chapter index](README.md)
