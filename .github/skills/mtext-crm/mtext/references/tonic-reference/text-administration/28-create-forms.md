<a id="section_aml_mtr_rhb"></a>

# Create forms

The creation of form templates in M/TEXT TONIC does not differ from the creation of other templates. There is no form designer in M/TEXT TONIC as there is in M/TEXT Classic.

Forms are composed of texts, graphics, rectangular blocks with different borders and fillings as well as interactive form fields (input field, checkbox, ...). To create forms, M/TEXT TONIC uses the corresponding elements of the document model: Texts*(Par*, *Span*), Graphics*(Image*, *InlineImage*), Tables*(Table*) and form fields*(InlineField*, *InlinePushButton*, *InlineRadioButton*, *InlineSignature*) with field labels*(Label*).

In addition to layout regions, tables*(Table*) are an important element for designing forms. The underlying box model with the options for defining outer and inner spacing, borders and fill colors, as well as the options for table nesting and merging rows and columns, allow for precise arrangement, positioning and alignment of content. Tables for which table headers and table footers have not been defined are treated by the system as **layout tables**. This means that when the document structure is mapped (e.g. to assistive technologies such as screen readers), they are not displayed as tabular elements with a recurring row and column structure.

The creation of vector graphics (consisting of rectangles, ellipses, polygons, etc.) is not supported in M/TEXT TONIC. There are numerous tools on the market - some of them free of charge - for creating vector graphics. SVG (Scalable Vector Graphics) graphic files created with these tools can be imported as a resource into M/TEXT TONIC projects and incorporated into templates.

Forms are designed using tables.

<a id="section_nfg_bd3_f2c"></a>

## Simple Forms

For **simple** forms that should only be printed and not pre-populated with data or fillable, input fields and lines can be displayed over the border of cells.

Define a table with enough columns for the fields to be displayed. Use the *Merge cells* function in the context menu to enlarge individual areas. Use tables within tables to create additional fields. Increase the outer spacing of the rows to create spaces and highlight the fields using a background color for the cell, if necessary.

<a id="section_ofg_bd3_f2c"></a>

## Fillable Forms

In **fillable** forms, the input fields are based on data model nodes.

To define such a form, data must be defined in the document or data must be available in the model.

Use the context menu *Insert - Input Field* to select the desired data model node for the input fields in the respective cells. The display of the input field depends on the definition of the data model node, in which a dialogue field is already specified.

You can create a control field for selecting exactly one option (here, one-time/recurring payment) by inserting an *option field* with the same data model node several times and assigning a group ID with the same name for these option fields. The value index (0, 1, ...) is used to determine which of the values specified at the data model node in the value list (here one-time/recurring) is stored for the respective selection.

If the form is to be electronically signed, insert a *signature* field for the signature instead of a normal input field via the context menu.

Again, develop your form using a table as described above. Set the desired spacing between the texts using the paragraph formatting *Spacing Before* or *Spacing After*. The cross strokes between the blocks are defined via a corresponding border at the cells, the distance of these strokes to the text is defined via an increase of the inner distance of the surrounding containers.

**Good to know...**

|   |
| --- |
| - In the interactive form, the form fields are not jumped to in the order of their appearance in the document. The jump order is first based on the order of the regions, then on the order of the fields within the regions. The order of the regions is already determined during layout design (see [Define layouts](20-define-layouts.md#section_wx1_cv4_jhb)).<br>- Input fields can be defined as mandatory fields via the style *Mandatory field*.<br>- Styles or style properties can be used to define events for both the section (PDFFormEventsStyle) and the individual input fields for which JavaScript is used to check the input, for example.<br>- The value of a PDF event property can take two forms:<br>&nbsp;&nbsp;&nbsp;&nbsp;- A JavaScript to be used directly<br>&nbsp;&nbsp;&nbsp;&nbsp;- A reference to a JavaScript resource, optionally with the name of a function defined in the JavaScript:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;mtx:<resource reference.js>{#<function name>]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;```<br>&nbsp;&nbsp;&nbsp;&nbsp;In the case of a simple JavaScript resource reference, the contents of the resource are used "as is" and copied to the event handler in the PDF. In the case of a JavaScript function reference, the function definition is found in the resource and its body is copied into the event handler.<br>&nbsp;&nbsp;&nbsp;&nbsp;Z. E.g. **mtx:onclick** **.**js to take the content of the **onclick.**js resource or **mtx:pdfevents.js#onclick** to look for the definition of the **onclick()** function in the resource and use the body of that function. |

<a id="section_nvg_l2d_f2c"></a>

### Comb fields

To display a **comb field** (here for the German IBAN), create a comb field via the context menu *Insert - Comb Field* and define the following properties for the field:

Use the *Zone Positions* property to define the zone sections within the comb field. Here, the first zone ends with position 4, therefore contains the fields 1-4, the second zone ends with position 8, therefore contains the fields 5-8 and so on. With a zone line height different from the drawing line height, the zones are visually separated from each other.

Open the *Properties* view and further specify the field. The following table shows some comb fields and the associated properties:

| Comb field | Comb field style properties in the<br>Properties<br>Advanced |
| --- | --- |
| Standard - All lines the same |  |
| Closed fields |  |
| Transparent lines |  |
| Zone lines only |  |
| Highlighted zone lines |  |
| Underlined input field without comb field lines |  |

<a id="section_qfg_bd3_f2c"></a>

## HTML forms

A fillable form can also be integrated into an **HTML page**and adapted to a form-processing backend.

Anträge auf Wohnungsbauprämie

In this case, the HTML output generated by M/TEXT is embedded in a web application in which there are corresponding HTML forms (&lt;form&gt; elements) to which the input fields are assigned via the form ID (form attribute) defined in the properties window.

An input field is identified via the field ID, which is also defined in the form, when the form is submitted. That is, the input field is given this name in the HTML and when the form is submitted, the field value is encoded with this name in the URL.

The integration into a web application can be simulated exemplarily by injecting the expected HTML form via the M/TEXT TONIC HTML Renderer. To do this, a script element is generated in the HTML header that dynamically creates the required HTML form via JavaScript.

```
var form = document.createElement("form");
form.setAttribute("method", "post");
form.setAttribute("name", "sepa");
form.setAttribute("id", "sepa");
document.getElementsByTagName("head")[0].appendChild(form);
```

Assign a name to each of the input fields in the *Field ID* property and define a *form ID* with the same name for all fields (here **sepa**).

At a button added to the form via the context menu, define an *onClick* event that displays the entered values in a dialog as an example:

```
var message = 'Sie haben folgende Daten eingegeben:';
var formData = new FormData(document.querySelector('form'));
for(var p of formData) message = message + '\n' + p[0] + '=' + p[1];
alert(message);
```

Create an HTML using the destination described above, populate the input fields, and click the button.

**Good to know...**

|   |
| --- |
| - You can also embed the renderer result into a FreeMarker\*) template by defining it at the renderer.<br>&nbsp;&nbsp;&nbsp;&nbsp;\*) FreeMarker is a very powerful template engine for the Java platform that replaces placeholders in text files with dynamic content. The most common application is generating/customizing HTML in web applications.<br>&nbsp;&nbsp;&nbsp;&nbsp;More info can be found in the manual 'MWorkbench', chapter 'TONIC HTML renderer'.<br>- The HTML events are not predefined in the style properties to be able to react flexibly to further developments in the browsers. Any number of events can be defined in the styles. The name defined here becomes an attribute name in the HTML, and the value becomes the value of that attribute. |

[Text Administration chapter index](README.md)
