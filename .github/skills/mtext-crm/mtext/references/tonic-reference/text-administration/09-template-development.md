<a id="chapter_urq_y2m_zcb"></a>

# Template development

During template definition, the contents of a document are defined and assigned to layout regions. Contents are texts, graphics, tables, form fields and variable data (data model nodes). Content production can be conditional*(visible if,* **visibleIf**, *Switch*, **switch/case**) or multiple*(for each*, **forEach**). Reusable content can be swapped out to models and referenced from the template.

A template or physical document in M/TEXT TONIC contains one or more logical documents (e.g. cover letter, policy, broker info). Logical documents are represented by sections. If necessary, several consecutive sections can be combined into one logical document. Layouts are assigned at the section level**.** Thus, several different layouts can be used in a template consisting of several sections. Page layouts and Responsive layouts can be combined at the section. The behavior described above regarding the first and last document page applies to the pages of the section or logical document.

Content is assigned to a layout region by encapsulating it in a container and assigning the container to the region. When creating page-based output formats using page layouts, the output of the container content starts on the page where the assigned region first appears. If the container content does not fit completely in the region, a page break is triggered and output of the container in the corresponding region continues on the following page.

Content can be encapsulated in static containers for repeated production on multiple document pages (e.g. company logo, board bar, header/footer, ...). Static containers are produced again on each page that contains the assigned region.

A template can work with multiple layouts, which can be switched dynamically. Container contents are only indirectly linked to the layout via the region name. If an assigned region does not exist in the layout used, the corresponding container content is not produced.

<a id="section_m5q_y2m_zcb"></a>

## Document model

Document templates and the models they contain consist of elements that describe the content, dynamic modification rules and data situation of the document. The elements are arranged hierarchically and are subject to clearly defined rules for nesting. At the outermost level is the document, which contains one or more sections. Within it are one or more containers containing tables, paragraphs, graphics, and so on. Document instances also contain the document data in the form of data models. The totality of these elements is the document model (DOM = Document Object Model), which is a fundamental concept of the system.

The most important elements of the document model are shown in the following figure.

The red elements represent the actual content elements of the document. The blue elements are blocks (parts) that serve to dynamize the document. They encapsulate content elements to assign them visibility and repetitive production rules, set editing permissions and user interactivity for them, or provide them with an area for local data.

<a id="section_qvq_y2m_zcb"></a>

### Document

Document represents a physical document. It contains one or more Section elements.

<a id="section_rvq_y2m_zcb"></a>

### Section

The section represents a section of a document. It defines the layout (regions, page format, headers and footers, ...) in which the content is presented. In the production of page-based output formats, a Section always starts a new page and produces one or more pages. The Section is the element to which the M/OMS output targets are assigned.

By default, a section also represents a logical document within the physical document. Multiple consecutive sections can be bundled into a logical document by embedding them in a DocumentPart with the *logicalDocument="true"* attribute. Physical and logical documents form a scope for page numbering and markers.

The section contains one or more containers, StaticContainer or OptionalContainer.

<a id="section_svq_y2m_zcb"></a>

### Container, StaticContainer, OptionalContainer

Containers are used to group document contents. They can be nested together with other content in a parent container. Top-level containers are assigned to layout regions.

When producing page-bound output formats, the output of the container content starts on the page where the assigned region first appears. If the container content does not fit completely into the region, a page break is triggered and the output of the container in the corresponding region continues on the following page. If a container has been completely produced into its assigned region (on one or more pages), it will not be produced again on further pages, even if the assigned region is contained there.

In contrast, static containers (StaticContainers) are produced again on each page that contains the associated region. They are typically used to output repetitive content such as company logo, board bar, headers and footers, or watermarks. Static containers never trigger a page break. If the container content does not fit completely into the assigned region, processing is aborted with an error.

Optional containers (OptionalContainer) are used to produce content only if space is available for it in the assigned region. One use case for optional containers is whitespace management for placing marketing information on unused areas of a page. Optional containers are produced only once (not repeatedly like static containers) and do not trigger a page break. Optional containers can only be defined at the section level and each must be assigned to its own region. The contents of optional containers are only produced if they do not collide with the contents of other containers from overlapping regions. Optional containers can be grouped together using a group ID (groupId). As soon as one container of a group could be produced, the others are deactivated. If there are several optional containers with the same group ID on a page, processing is done in the order of occurrence of the containers in the document.

A container can hold container elements, par elements, image elements, table elements, note elements and numbering elements in any combination and quantity.

<a id="section_tvq_y2m_zcb"></a>

### Par

The Par element represents a paragraph.

A paragraph contains one or more Span elements and a NumberingRef element if it is a paragraph with numbering. Paragraphs can also contain translation elements and selections.

<a id="section_uvq_y2m_zcb"></a>

### Span

A span represents a part of a paragraph and is the smallest unit in the document model that can be styled using style properties and embedded in parts for dynamization. A paragraph consists of at least one span element. It consists of several span elements if contained texts are designed differently (e.g. bold print) or should only be visible under certain conditions.

The elements contained in a span include the actual contents that are output in a paragraph: constant texts (Text), variable data from data model nodes (Data), inline graphics (InlineImage), page number or page count (PageNumber or PageCount), footnote reference (NoteRef), markers and marker references (Marker, MarkerRef, MarkerPageRef, MarkerNumberingRef), form fields (InlineField, InlinePushButton, InlineRadioButton, InlineSignature) and hyperlinks (Hyperlink).

Within the text element, the following characters are interpreted as control characters:

| Character | XML notation | Description |
| --- | --- | --- |
| Tab | &#x09; | Move to next tab position. |
| Protected space | &#xa0; | Prevents automatic line break at the position of the space character. |
| Soft line break | &#x0a; | Force line break within a paragraph. |
| Conditional hyphen | &#xad; | Specify a separator point within a word at which a line break is to be made (predetermined breaking point). |
| Word connector | &#x2060; | Character of length zero, which prevents a line break up to a following (normal) space character |

<a id="section_vvq_y2m_zcb"></a>

### Image

The Image element represents a bitmap or vector graphic.

Graphics resources can be referenced via a URI or the graphics data can be embedded in the Image element as a Base64-encoded string via a data URI (data:..).

Graphics can be embedded statically or dynamically. Static embedding is done by defining the name of the graphic resource or the graphic data (data-URI) as a constant in the **uri** attribute of the image element. Dynamically, they are done by specifying a JavaScript expression in the **DataUri** child element of the image element. The JavaScript expression returns a string with the determined name of the graphic resource or the determined graphic data (Data-URI).

The data of M/TEXT TONIC vector graphics (barcodes, charts) are defined or embedded in the Image element via the child elements **InlineImageData** and **InlineImageParams**.

<a id="section_wvq_y2m_zcb"></a>

### Table

The Table element represents the outer container of a table.

It contains an optional definition of table headers, any number of table rows and an optional definition of table footers.

<a id="section_xvq_y2m_zcb"></a>

### Headers, Header, Footers, Footer

A table can have several different table headers or table footers that are valid for different pages of the table.

**Example:.**

- a table header that is output at the beginning of the table and on every page of the table and contains the column headers,
- another table header that is printed on all pages of the table except the first one and contains the carry,
- a table footer, which is output at the end of the table and contains the total,
- another table footer that is output on all pages of the table - except the last one - and contains the subtotal.

The headers element represents the container for the different table headers. It contains one or more header elements. The header element represents a table header and contains one or more row elements that contain the table rows of the table header. The position attribute of the header element can be used to control where the respective table header is output: only on the first table page (first), on all table pages (all), or on all but the first table page (all_but_first).

The Footers element represents the container for the different table footers. It contains one or more footer elements. The Footer element represents a table footer and contains one or more Row elements representing the table rows of the table footer. The position attribute of the footer element can be used to control where the respective table footer is output: only on the last table page (last), on all table pages (all) or on all but the last table page (all_but_last).

<a id="section_yvq_y2m_zcb"></a>

### Columns, Column

The Columns element and the Column elements contained in it do not contain any content in the actual sense. They are used to assign column styles to the columns of a table.

<a id="section_zvq_y2m_zcb"></a>

### Row

The Row element represents a table row.

It contains one or more table cell elements (Cell).

<a id="section_awq_y2m_zcb"></a>

### Cell

The Cell element represents a table cell.

It contains one or more container elements (Container) that hold the contents of the table cell.

Each cell can be explicitly assigned to a column. This is relevant for irregular tables with cells that span several columns if they are to be output in accessible formats.

<a id="section_adj_wsq_gwb"></a>

### Form fields

Form fields are elements used in an interactive output format (PDF, HTML) to store entered data. They create interactive elements in the output format and are used especially in forms. PDF and HTML specific field events can be specified on the fields. Form fields can hold the label of a field in the *field* label child element.

There are the following types of form fields:

- Input fields (InlineField) can be linked to a data model node. In this way, a preassignment can take place in the form and the value entered can be saved. The validation and format rules defined at the data model node can be checked in the PDF form directly during input. The appearance of input fields differs depending on the value of the *Dialogue field* in the *Validation* area, whereby the possible values here depend on the type of data model node: Text field (*Input field* dialogue box), drop-down list/combination field (*Combination field* dialogue box), checkbox (*Boolean* type, *Checkbox* dialogue box), date field or time field (*Date and time* type).
- Comb fields are input fields where there is a separation between the characters to be entered. The comb field properties are assigned to an input field via styles. The field identifier of a comb field automatically includes tabs where the zone positions begin. For example, a comb field for entering a date can be easily labeled with separate zones for day, month, and year.
- Radio buttons (InlineRadioButton) are used to select an option. Each radio button in the form can be in either the *selected* or *unselected* state. If there are multiple possible values for a data model node, this can be mapped using multiple radio buttons. Each radio button is assigned a value from the value list.

    The properties of a group of radio buttons are configured in the PDF radio button group (PDFRadioGroup) DOM element. This is a child element of a section. It has no graphical representation in the document.
- Buttons (InlinePushButton) create a button in the interactive form which triggers an action when clicked. Actions are assigned using field event styles.
- Signature fields (InlineSignature) create a signature field in the interactive form that can be digitally signed.

<a id="section_bwq_y2m_zcb"></a>

### Parts

Parts are used to dynamize documents. They encapsulate one or more elements of the document model in order to

- provide them with a **visibility condition (VisibleIf)**,
- produce them repeatedly in a **loop (ForEach)**,
- provide them with a **switch**,
- assign them **editing permissions (ModificationRights)**.

Parts also offer the possibility for

- Introduction of an isolated data area to **define local data** valid only within the part (DataDefinition),
- Definition of **validation rules** to ensure that the document data meets the requirements of the Part-specific processing of the data (Validation),
- Extension of definitions related to the **control of interactive document processing** by adding processing steps to the Guide and data fields to the data entry area (UIContribution),
- Bundling of several sections into one logical document and thus limiting the scope for page numbering and markers.

The term **Part** expresses that it is a part of a parent element. There are different types of Parts. The part type defines what kind of part element it is. For example, a **DocumentPart** is part of a Document. All part types have the same properties and behavior, but contain different elements corresponding to their type. For example, a ParPart contains only elements that can be contained in a paragraph (Span elements). Additionally, all part types can contain parts of their own type.

**Part types**

| Part type | Parent element (or is part of) |
| --- | --- |
| DocumentPart | Document, DocumentPart |
| SectionPart | section, SectionPart |
| ContainerPart | ContainerPart, ContainerPart |
| TablePart | Table, TablePart |
| RowPart | Row (table row), RowPart |
| ParPart | Par (paragraph), ParPart |

Parts are inserted as needed at arbitrary positions in the document model and in arbitrary nesting (taking into account the typing or nesting rules described above). If, for example, a group of consecutive paragraphs is to be produced repeatedly in a loop, a part of it is to be provided with a visibility condition and the processing authorization is to be changed for one of them, three nested ContainerParts are used for this purpose.

In the structure tree of the TONIC template designer, Parts are displayed according to their function: As Part, IF, ELSE, FOR EACH, Logical Document, FOR EACH IN MARKER, IF MARKER, CASE, SWITCH.

<a id="section_cwq_y2m_zcb"></a>

### Models

The description of a document or template by the elements of the document model results in a hierarchical element tree. A model is a section of this tree that is stored as an independent resource for reuse in different templates.

Elements must always be contained completely in models. If, for example, the beginning of a table is contained in a model, the end of the table must also be included. Models can be nested and it is possible that elements are composed of models, e.g. a model that contains a table definition with header and footer rows and calls a sub-model (in a loop) for the table rows.

The elements contained in a model are always enclosed in a part (DocumentPart, SectionPart, ContainerPart, TablePart, RowPart, ParPart), which represents the root element of the model. A model is called by a model call element (DocumentPartRef, SectionPartRef, ContainerPartRef, TablePartRef, RowPartRef, ParPartRef) that matches the part type. Model calls can be static or dynamic:

- Statically, they are made by defining the name of the part to be called as a constant in the **uri** attribute of the model call element.
- Dynamically, they are done by specifying a JavaScript expression in the **DataUri** child element of the model call element. The JavaScript expression determines the name of the model to be called and returns it as a string.
- In the **DataContent** child element, a data model node can be specified via which formatted text from a pre-system is transferred to the template (see [Passing formatted texts](10-integrate-data.md#section_k31_r51_psb)).

**Please note.**

By defining a visibility condition (VisibleIf) in the model call element, model calls can be made depending on the data situation. It should be noted that models are loaded even if their call is suppressed by the visibility condition. If the loading of a dynamically called model is to be prevented (e.g. because the dynamically determined model name can be empty), the DataUri element must also be embedded in a part:

```xml
<ContainerPartRef>
  <VisibleIf><![CDATA[$Brief.AnlageURI.valueOf() != ""]]></VisibleIf>
  <ContainerPart>
    <DataUri><![CDATA[$Brief.AnlageURI.valueOf()]]></DataUri>
    <ContainerPart>
</ContainerPartRef>
```

To make models reusable in different templates with different document data models, they can be parameterized. Parameters are declared in the outer part of the model (ParamDef elements in DataDefinition block) and are either of elementary data type (Text, Numeric, Date, Boolean) or of data model type (e.g. a parameter **Address of** type *Address.datamodel*). When the model is called, the parameters are assigned corresponding values or a concrete data model instance.

<a id="rrb_r4h_gvb"></a>

### Styles

The elements of the document model get their properties (e.g. fonts, spacing and indents, borders, page layouts for sections, etc.) exclusively from assigned element styles. A **style** is an independent element of the document model and represents a collection of properties.

**Cross reference.**

For detailed information about properties and styles, see [Properties and styles](08-properties-and-styles.md#section_dwq_y2m_zcb).

<a id="section_kdt_jkp_fdb"></a>

### Marker

Markers are used to hold document content so that it, or the page number on which it is output, can be processed or referenced elsewhere in the document. They are similar to variables that are updated as the document content is built. Examples of use are cross references, tables of contents or the output of table subtotals.

Setting a marker is done by embedding the desired content in a marker element **(marker**). A marker can hold elements contained in paragraph parts*(Span*): constant texts*(Text*), variable data from data model nodes (Data), etc. Markers have a freely assignable, unique name. Each marker can hold one or more similar contents, e.g. the amounts of invoice items output in a loop as a table, or chapter headings. Elsewhere in the document, the values of the marker can then be combined using a so-called marker reference (an aggregate operation) and the result produced in the document. For example, the aggregate operation **Sum** calculates the sum of all numbers stored in the marker. The **Concatenate** operation puts the individual remembered text fragments together one after the other. You can also define a script for calculating the output value.

As an alternative to embedding content directly in a *marker element*, content inclusion in a marker can also be done indirectly via a style assignment. Paragraph part styles **(SpanStyle**) can be assigned a marker **(MarkerName**) in the style definition for this purpose. All paragraph parts that have been assigned such a style are then automatically included in the linked marker without having to explicitly embed them in a marker element. Especially in the context of creating tables of contents, this variant represents a simplification by assigning corresponding markers to the heading styles of the different heading levels. Thus, the headings are included in marker variables and the table of contents is then generated using the marker contents.

**Example.**

The following example shows an excerpt from a table in which all shares of a securities account are output with name and value in a loop. All share values are noted in a marker with the name **share values**. The remembered values are to be used in the footer lines of the table to output a subtotal.

```xml
<Table>
  ...
  <TablePart>
    <ForEach><![CDATA[$Depot.Aktie]]></ForEach>
    <Row>
      <Cell>
        <Container>
          <Par>
            <Span><Data>$Aktie.Name</Data></Span>
          </Par>
        </Container>
      </Cell>
      <Cell>
        <Container>
          <Par>
            <Span>
              <Marker name="Aktienwerte">
                <Data>$Aktie.Wert</Data>
              </Marker>
            </Span>
          </Par>
        </Container>
      </Cell>
    </Row>
  </TablePart>
  ...
</Table>
```

The processing of the held contents elsewhere in the document is done by a reference to a marker **(MarkerRef**). It references the desired marker by its name **(name**) and specifies which aggregate operation **(operation**) is to be used to process the held values. Possible operations are summation and concatenation of the held values. Customer-specific processing of the held values (e.g. customer-specific summation) is possible by defining a **script**. By defining a **scope**, you can limit the set of held values to be processed at the specific location:

- all values that have been remembered on the current page,
- all values that have been remembered in the current table,
- all values, which were noted in the current section,
- all values that were noted in the current logical document,
- all values that were noted in the current physical document.

By defining a position it is possible to further restrict which of the held values in the defined scope are to be taken into account during processing:

- all held values in the scope,
- the first held value in the scope,
- the last held value in the scope,
- the value in the scope that was marked in the document after the current marker reference was output,
- the value in the scope that was marked in the document before the current marker reference was output,
- all values in the scope that were noted in the document before the current marker reference was output.

M/TEXT TONIC is optimized to perform the formatting of a document very performantly. For this reason, the formatting process is designed as a "one pass" process, i.e. the interpretation of the document content and the calculation of line and page breaks is done in only one formatting pass, which processes the document from top to bottom. Because of this way of working, when a marker reference is processed, the formatter may not yet know its remembered value (because, for example, a marker reference appears in the document whose marker does not receive its values until later in the document, example: Table of Contents). In order for the formatter to be able to calculate the line break correctly in such cases, it is necessary to know the expected length of the output value. This is done by defining a placeholder in the **Placeholder** child element of the marker reference. The placeholder is an arbitrary string that should be approximately the length of the remembered value. The formatter uses this placeholder when calculating line and page breaks instead of the actual remembered value. After the document has been completely processed and the formatter knows the actual marker values, the placeholders are replaced with them. No reformatting of the document is done, i.e. the placeholder and the calculated marker output must be "similar" in size. If the concretely remembered (and thus output) value is shorter than the placeholder, the following line content moves to the left accordingly. If the remembered value is longer than the placeholder, the following line content is moved to the right accordingly. If the line boundary defined by the paragraph is exceeded, the document will not be reformatted, but a formatting error will be triggered.

**Example.**

In the following example, the values noted in the **Stock values** marker are used to output them in the footer lines of the table as subtotals or grand totals. Two footer lines are defined for this purpose: One to output the subtotal, which is output on all but the last table page (all_but_last). Another one for the output of the grand total, which is only output on the last table page (last). In both footers, the marker is accessed with a reference. All values are taken into account which were marked in the current table (scope="table"). All values are processed that were noted before the current marker reference was output (position="all_before"). The values are summed up with the system-internal sum function (operation="sum").

```xml
<Table>
  <Footers>
    <Footer position="all_but_last">
      <Row>
        <Cell colSpan="3">
          <Container>
            <Par>
              <Span><Text>Zwischensumme</Text></Span>
            </Par>
          </Container>
        </Cell>
        <Cell>
          <Container>
            <Par>
              <Span>
                <MarkerRef name="Aktienwerte" scope="table"
                  position="all_before" operation="sum">
                  <Placeholder>99999,99</Placeholder>
                </MarkerRef>
              </Span>
            </Par>
          </Container>
        </Cell>
      </Row>
    </Footer>
    <Footer position="last">
      <Row>
        <Cell colSpan="3">
          <Container>
            <Par>
              <Span><Text>Gesamtsumme</Text></Span>
            </Par>
          </Container>
        </Cell>
        <Cell colSpan="3">
          <Container>
            <Par>
              <Span>
                <MarkerRef name="Aktienwerte" scope="table"
                  position="all_before" operation="sum">
                  <Placeholder>99999,99</Placeholder>
                </MarkerRef>
              </Span>
            </Par>
          </Container>
        </Cell>
      </Row>
    </Footer>
  </Footers>
  <TablePart>
    <ForEach><![CDATA[$Depot.Aktie]]></ForEach>
    ...
  </TablePart>
</Table>
```

**Note.**

Be careful not to "abuse" markers for specialized calculations. Markers are usually used for subtotals, for example. A final result with business relevant content (e.g. a payment amount) should always be provided by the business application and not calculated by the text application.

For each marker, in addition to its value, the page number of the page on which the value was noted is also stored. This page number is accessed via a page number reference to a marker**(MarkerPageRef**). The page number reference has the same properties (see above) as a marker reference, but returns the associated page number instead of the remembered value.

**Example.**

The following example outputs text in the document that is referenced in a cross reference elsewhere in the document.

```xml
<Container>
  ...
  <Par>
    <Span>
      <Marker name="CrossReference1"
        <Text>This text is somewhere in the document. It is
            referred to in a cross-reference.</Text>
      </Marker>
    </Span>
  </Par>
  ...
  <Par>
    <Span>
      <Text>Please also read the text on page </Text>
      <MarkerPageRef name="CrossReference1" position="first"
        scope="document"/>
      <Text> of this document.</Text>
    </Span>
  </Par>
</Container>
```

Similar to how **MarkerPageRef** refers to page numbers, the numbering of remembered elements can also be referred to. **MarkerNumberingRef** outputs the numbering of the surrounding element of the referenced marker. A numbering is given to an element via **NumberingRef**. For more information, see [Numbering](#section_d2p_4cn_z2b).

**Example.**

The following example outputs the numbering of a chapter.

```xml
<Par>
  <NumberingRef numberingId="outline" level="1"></NumberingRef>
  <Span>
    <Marker name="Querverweis">
      <Text>Kapitelüberschrift</Text>
    </Marker>
  </Span>
</Par>
...
<Par>
  <Span>
    <Text>Siehe Kapitel </Text>
    <MarkerNumberingRef name="Querverweis"></MarkerNumberingRef>
    <Text> auf Seite Nr. </Text>
    <MarkerPageRef name="Querverweis"></MarkerPageRef>
    <Text> für weitere Informationen.</Text>
  </Span>
</Par>
```

To output all values that have been noted in a marker, a marker loop**(ForEachMarker**) can be used to iterate over a marker. An example of use is the creation of a table of contents. The marker to be processed is referenced by its name when the loop is formed. The**scope** specifies the area in which the markers are to be processed. The current loop element is accessed within the marker loop by a marker reference to the marker being iterated over.

**Example.**

In the following example, chapter headings occurring in the document are stored in the marker **Chapter**. At the beginning of the document, a marker loop over this marker creates a table of contents with all chapter headings and the associated page numbers.

```
...
<Container>
  <Par>
    <Span>
      <Text>Inhaltsverzeichnis</Text>
    </Span>
  </Par>
  <ContainerPart>
    <ForEachMarker scope="document">Kapitel</ForEachMarker>
    <Par>
      <Style>
        <Tabs>
          <Tab position="9.0cm" tabType="right" underlineStyle="dots"/>
        </Tabs>
      </Style>
      <Span>
        <MarkerRef occurrence="first" scope="loop" name="Kapitel"/>
        <Text> </Text>
        <MarkerPageRef occurrence="first" scope="loop" name="Kapitel"/>
      </Span>
    </Par>
  </ContainerPart>
</Container>
<Container>
  <Par>
    <Span>
      <Marker name="Kapitel">
        <Text>Erstes Kapitel</Text>
      </Marker>
    </Span>
  </Par>
  ...
  <Par>
    <Span>
      <Marker name="Kapitel">
        <Text>Zweites Kapitel</Text>
      </Marker>
    </Span>
  </Par>
  ...
</Container>
...
```

Document contents can be output by using a marker condition**(VisibleIfMarker**) depending on marker contents. The marker to be checked is referenced in the marker condition by its**name**. By defining a**scope**, the set of marked values can be restricted. In the JavaScript expression of the marker condition, the **count** property can be used to access the number of remembered values, and **values\[&lt;index&gt;\]** can be used to access the values themselves.

**Example.**

In the following example, it is assumed that there is a marker **Attachments**, in which the attached attachments are noted across the document. At the end of the letter, the attachment list is to be output. Depending on the number of attachments, the heading "Attachment" (one attachment) or "Attachments" (multiple attachments) is to be produced.

```
...
<Container>
  <ContainerPart>
    <VisibleIfMarker name="Anlagen" occurrence="all" scope="document">
      <![CDATA[count==1]]>
    </VisibleIfMarker>
    <Par>
      <Span>
        <Text>Anlage:</Text>
      </Span>
    </Par>
  </ContainerPart>
  <ContainerPart>
    <VisibleIfMarker name="Anlagen" occurrence="all" scope="document">
      <![CDATA[count>1]]>
    </VisibleIfMarker>
    <Par>
      <Span>
        <Text>Anlagen:</Text>
      </Span>
    </Par>
  </ContainerPart>
  <ContainerPart>
    <ForEachMarker scope="document">Anlagen</ForEachMarker>
    <Par>
      <Span>
        <MarkerRef occurrence="first" scope="loop" name="Anlagen"/>
      </Span>
    </Par>
  </ContainerPart>
</Container>
...
```

<a id="section_d2p_4cn_z2b"></a>

### Numbering

Numbering is used to provide paragraphs with numbering or bullets. A numbering consists of a numbering definition in a container and numbering references in the paragraphs of the container that are to use the defined numbering.

The numbering definition (**numbering**) takes place at the container level. It contains a unique numbering identifier**(id**) and specifications for the design of the required numbering levels via numbering styles**(NumberingStyle**). A container can contain several numbering definitions for different, separately counting numberings.

Paragraphs that are to be numbered or bulleted use a numbering reference**(NumberingRef**) to reference a numbering definition. The referencing is done by specifying the numbering identifier**(id**) and selecting the desired numbering level**(level**).

The numbering definition manages the "counters" of the different numbering levels. The counter of a level is incremented whenever the numbering definition and the level are referenced by a paragraph. If the counter of a higher level is incremented, the counters of all lower levels are reset.

To increase usability for users, a paragraph can be linked directly to a numbering style using the paragraph style property *DefaultNumberingStyleName*. Numbering with this numbering style is always applied to the paragraph when the paragraph style is selected in the user editor or in the template designer in the *Text* tab.

**Example.**

The following example shows an excerpt from a container containing two numbering definitions with the identifiers **roman** and **outline**.

- roman has one level numbered with Roman numerals followed by a parenthesis (format="roman_numerals" pattern="%1)").
- outline has two levels. The first one is numbered with uppercase letters without following characters (format="latin_alphabet_upper" pattern="%1"). The numbering of the second level is numeric and is composed of the value of the first level, followed by a period, and the value of the second level (format="arabic_numerals" pattern="%1.%2").

The example produces the following output:

```xml
<Container>
  <Numbering id="roman">
    <Style>
      <Levels>
        <Level number="1" indent="1.0cm">
          <Text format="roman_numerals" pattern="%1)"/>
          <Tab position="1.0cm" tabType="left" underlineStyle="default"/>
        </Level>
      </Levels>
    </Style>
  </Numbering>
  <Numbering id="outline">
    <Style>
      <Levels>
        <Level number="1" indent="1.0cm">
          <Text format="latin_alphabet_upper" pattern="%1"/>
          <Tab position="1.0cm" tabType="left" underlineStyle="default"/>
        </Level>
        <Level number="2" firstLineIndent="1.0cm" indent="2.0cm">
          <Text format="arabic_numerals" pattern="%1.%2"/>
          <Tab position="2.0cm" tabType="left" underlineStyle="default"/>
        </Level>
      </Levels>
    </Style>
  </Numbering>
  <Par>
    <NumberingRef numberingId="roman" level="1"/>
    <Span>
      <Text>Nummerierung „roman“, Ebene 1, Absatz 1</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="outline" level="1"/>
    <Span>
      <Text>Nummerierung „outline“, Ebene 1, Absatz 1</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="outline" level="2"/>
    <Span>
      <Text>Nummerierung „outline“, Ebene 2, Absatz 1</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="outline" level="2"/>
    <Span>
      <Text>Nummerierung „outline“, Ebene 2, Absatz 2</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="roman" level="1"/>
    <Span>
      <Text>Nummerierung „roman“, Ebene 1, Absatz 2</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="outline" level="1"/>
    <Span>
      <Text>Nummerierung „outline“, Ebene 1, Absatz 2</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="outline" level="2"/>
    <Span>
      <Text>Nummerierung „outline“, Ebene 2, Absatz 1</Text>
    </Span>
  </Par>
  <Par>
    <NumberingRef numberingId="outline" level="2"/>
    <Span>
      <Text>Nummerierung „outline“, Ebene 2, Absatz 2</Text>
    </Span>
  </Par>
</Container>   
```

<a id="section_mmf_fpj_kgb"></a>

### Annotations as footnotes and endnotes

M/TEXT TONIC supports the creation of annotations as footnotes and endnotes. An annotation consists of an annotation definition**(Note**) in a container and annotation references**(NoteRef**) in paragraphs. In the note definition, the **type** property specifies whether the note should be treated as a**footnote** or an**endnote**. Footnotes are printed at the end of the page on which they are referenced. Endnotes are output at the end of the section in which they are referenced. An annotation is referenced by the identifier**(id**) assigned to it when it was defined.

An annotation definition can contain all elements that a container can contain (container, par, table, ...). An annotation must be defined before it can be referenced. The scope of annotations is the section, i.e. annotation definition and annotation reference must be done in the same section.

The design of the annotation output is done by annotation styles**(NoteStyle**). In addition to properties such as font, font size, indents, and spacing, it also specifies the numbering style**(NumberingFormat**) and numbering pattern**(NumberingPattern**) to be used. The following numbering styles are supported.

- **arabic_numerals**: Arabic numbers (1, 2, 3, ...)
- **roman_numerals**: Roman numerals (I, II, III, ...)
- **roman_numerals_lower**: Small Roman numerals (i, ii, iii, ...)
- **latin_alphabet_lower**: Latin alphabet, lower case letters (a, b, c, ...)
- **latin_alphabet_upper**: Latin alphabet, upper case letters (A, B, C, ...)
- **asterisks**: asterisks (\*, \*\*, \*\*\*)

The numbering pattern defines how the numbering will be arranged in the output. The setting made applies to the output of the number in the reference and in the output of the content. This is a string in which the string **%1** represents the number according to the defined numbering pattern. For example, specifying "%1)" defines that the number should be output with a closing parenthesis.

Two separate numbering counters are managed for the footnotes and endnotes of a section. If a footnote or endnote is referenced, the corresponding counter is incremented by one. The numbering is consecutive within the section. For the numbering type **asterisks**it is reset at the end of the page.

The annotation content is output in implicit containers at the end of the page (footnotes) or section (endnotes). If you want to influence the design of these containers (background color, borders, spacing, etc.), you can define explicit containers for footnotes (**FootNoteContainer**) or endnotes**(EndNoteContainer**) in the section, which are designed using container style properties. The output of these containers is always in the region where the note was referenced. The explicit assignment of these containers to other regions is ignored.

**Example.**

The following example shows an excerpt from a template in which an annotation **Footnote1** of type Footnote is defined, which is later referenced in a paragraph of the document. The output of the footnote is done in an explicitly defined footnote container. Inside spacing and background color are set for this container. By defining an annotation style in the footnote container, it is specified that the annotations are to be output with an 8 point font size and numbered using Arabic numerals with appended closing parentheses.

The example generates the following output:

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom" title="Beispielvorlage">
 ...
 <Document>
  <Section>
   <FootnoteContainer>
    <Style>
     <Padding top="0.5cm" bottom="0.5cm"/>
     <BackgroundColor>rgb(222,222,222)</BackgroundColor>
     <NoteStyle>
      <ParStyle>
       <SpanStyle>
        <FontSize>8.0pt</FontSize>
       </SpanStyle>
      </ParStyle>
      <NumberingFormat>arabic_numerals</NumberingFormat>
      <NumberingPattern>%1)</NumberingPattern>
     </NoteStyle>
    </Style>
   </FootnoteContainer>
   <Container>
    ...
    <Note id="Footnote1" type="footnote">
     <Par>
      <Span>
       <Text>This is the note that is displayed as a footnote.</Text>
      </Span>
     </Par>
    </Note>
    ...
    <Par>
     <Span>
      <Text>Here the footnote</Text>
     </Span>
     <Span>
      <Style>
       <FontStyle>superscript</FontStyle>
      </Style>
      <NoteRef id="Footnote1"/>
     </Span>
     <Span>
      <Text> is referenced.</Text>
     </Span>
    </Par>
   </Container>
  </Section>
 </Document>
</RootPart>
```

<a id="section_k33_kwp_jgb"></a>

### Content Extensions

When creating a model framework, one of the goals is to provide models that template editors can use as templates for creating new elements. Typically, such models only prepare the corresponding elements, but do not assign any concrete content to them. The content is assigned when the model is used by the template editor. An example would be a model that introduces a particular section, performing the required M/OMS parameterization and layout configuration. The actual content of the section is contributed by the template editor when the model is used in a concrete template.

Content extensions**(ExtensionDef**) can be used to define sections in models that act as content placeholders. The concrete contents are passed to the model during the call in the sense of parameters (extensions).

A model can contain several content extensions. Each content extension has an identifier that is used to assign content during the model call. Content extensions are typed (SectionExtensionDef, ContainerExtensionDef, ...). The type corresponds to the level in the document model where the content extension is located.

Unlike model parameters**(ParamDef**) that take data model nodes, content extension parameters take content. Contents are elements of the document model (section, container, par, span, data, etc.) that are passed to the model with their associated child elements as a section of the element tree.

**Example.**

The following example shows a model that defines a section. The section contains a fixed container that is always to be output and a content extension **Extension1**, in whose place dynamically passed content is to be output. When the model is called, the template assigns a container to the content extension (with a contained paragraph), which is defined in the template and then output in the model as a second container instead of the content extension.

**Module.model**

```xml
<DocumentPart xmlns="urn:kwsoft:mtext:tonic:dom">
  <Section>
    <Container>
      <Par>
        <Span>
          <Text>Dieser Container ist fix in dem Baustein enthalten.</Text>
        </Span>
      </Par>
    </Container>
    <SectionExtensionDef id="Extension1"></SectionExtensionDef>
  </Section>
</DocumentPart>                   
```

**template.template**

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
  ...
  <Document>
    ...
    <DocumentPartRef uri="\\tonicTest\Baustein.model">
      <Extensions>
        <SectionExtension id="Extension1">
          <Container>
            <Par>
              <Span>
                <Text>Dieser Container wird als Inhaltserweiterung 
                  übergeben.</Text>
                <Text>Darin können auch Daten enthalten sein: </Text>
                <Data>$Vertrag.Kunde.Name</Data>
              </Span>
            </Par>
          </Container>
        </SectionExtension>
      </Extensions>
    </DocumentPartRef>
    ...
  </Document>
</RootPart>
```

<a id="section_kwd_n4y_pgb"></a>

### Multilingualism in documents

M/TEXT TONIC supports multilingual documents. Multilingualism includes textual document contents and document-specific user guidance (guide, data input area, error messages, ...).

In document templates, texts in different languages are stored in *translation elements*. The document then displays the text in the document language at runtime. For more information on defining multilingualism in documents and in the user editor, see [Multilingualism](14-language-and-language-check.md#section_nt2_jv3_w1c).

<a id="section_gcy_ypg_dpb"></a>

### Attachments

M/TEXT TONIC documents can contain multi-page documents in PDF and TIFF formats as attachments. The attachment data can either be referenced via a URL or embedded as a data block in the document as a data stream. The output of the attachment is done via attachment sections. It is possible to control which attachment pages are to be output and whether the page format should be retained. AcroForm form fields contained in PDF documents can be assigned values from data models. By adding an attachment element without referenced URL in the document, you can control where attachments are inserted that the user selects in the editor. This way, the format and style properties of the attachment can also be predefined.

**Example.**

The following example shows a section of a model in which a PDF document **Questionnaire.pdf** is output as an attachment via an**AttachmentSection**. The *attachment* is located in an M/TEXT project in the subfolder Attachments. Pages 1-3 and 7 are output, the format of the attachment pages is kept. The AcroForm form fields *Firstname* and *Lastname* are filled with values from the contract data model.

```xml
<DocumentPart xmlns="urn:kwsoft:mtext:tonic:dom" id="Anlagen">
  <DataDefinition>
    <ParamDef name="Vertrag" ref="\\tonic\Vertrag.datamodel" />
  </DataDefinition>
  <AttachmentSection url="Anlagen\Fragebogen.pdf" pageRange="1-3,7">
    <Style>
      <OriginalPageSizes>true</OriginalPageSizes>
    </Style>
    <PDFFormFieldMapping>
      <PDFFormField name="Firstname">
        <![CDATA[$Vertrag.Adresse.Vorname]]>
      </PDFFormField>
      <PDFFormField name="Lastname">
        <![CDATA[$Vertrag.Adresse.Nachname]]>
      </PDFFormField>
    </PDFFormFieldMapping>
  </AttachmentSection>
</DocumentPart>
```

By default, the M/TEXT TONIC User Editor supports insertion of attachments from the resource store in the M/TEXT database or the local file system. The user can insert attachments if appropriate editing rights (EDIT) are set on a DocumentPart.

For inserting attachments from other attachment sources (e.g. a company archive), M/TEXT TONIC provides an **Attachment Provisioning Service**. Attachment **provisioning** can be integrated into templates or models by including appropriate action links in the guide (e.g. *Insert attachment from archive*). For further information, please refer to [Attachment Provisioning](10-integrate-data.md#section_cvx_psg_dpb).

<a id="section_fw5_2fp_3wb"></a>

### Comments

M/TEXT TONIC supports todo and fixme markers in M/Workbench and in the M/TEXT TONIC Content Hub. The markers make it easier to work on templates and models by marking places where there is still something to change. They are searchable in the structure tree of the template designer and can be managed via the view *Tasks*. They do not generate any visual output in the document.

Todo and Fixme markers are implemented as comments with a corresponding type. Comments are stored in a *Comments element* that can hold any number of comments. Comments contain a type*(todo*, *fixme*, *comment*), a comment text as well as a prioritization. They can be inserted to content elements (document, section, container, paragraph, ...) and parts.

**Note.**

Comments are not to be confused with document that users can leave in a document in the M/TEXT TONIC user editor.

<a id="section_ewq_y2m_zcb"></a>

## Example template

M/TEXT TONIC resources are stored as files in XML format with the name extensions . **pageLayouts (page** layout), **.template (template** ), **.model** (model) and **.styleCollection** (style collection).

The following sample template represents a document with a section, a Letterhead model, an Address model, paragraphs with and without visibility condition, and a Greeting model.

<a id="section_mxq_y2m_zcb"></a>

### Sample Template.template

<a id="co_Beginn"></a>
<a id="co_DataDef"></a>
<a id="co_DokumentAnfang"></a>
<a id="co_AbschnittAnfang"></a>
<a id="co_StyleBrief"></a>
<a id="co_ModelBriefpapier"></a>
<a id="co_StaticContainerAnfang"></a>
<a id="co_StyleAddress"></a>
<a id="co_ModelAdresse"></a>
<a id="co_StaticContainerEnde"></a>
<a id="co_ContainerAnfang"></a>
<a id="co_AbsatzAnfang"></a>
<a id="co_SpanAnfang"></a>
<a id="co_DataBriefanrede"></a>
<a id="co_AbsatzHalloAnfang"></a>
<a id="co_StyleTextAbstandVor"></a>
<a id="co_AbsatzteilHallo"></a>
<a id="co_SpanTONIC"></a>
<a id="co_SpanDesigner"></a>
<a id="co_ContainerPartVisibleIf"></a>
<a id="co_visibleIf"></a>
<a id="co_Absatz_visibleIf"></a>
<a id="co_ContainerEnde"></a>
<a id="co_BausteinGrussformel"></a>

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom" title="Beispiel"
    previewImageUri="preview.png">  [Callout cl_Beginn] 
  <DataDefinition>  [Callout cl_DataDef] 
    <ParamDef name="Letter" ref="\\tonic\Letter.datamodel"
        dataSourceName="Data" dataMappingRef="\\tonic\Letter.mapping"/>
  </DataDefinition>
  <Document>  [Callout cl_DokumentAnfang] 
    <Section>  [Callout cl_AbschnittAnfang] 
      <Style parentName="Letter"/>  [Callout cl_StyleBrief] 
      <SectionPartRef uri="\\tonic\LetterPaper.model"/>  [Callout cl_ModelBriefpapier] 
      <StaticContainer>  [Callout cl_StaticContainerAnfang] 
        <Style>  [Callout cl_StyleAddress] 
          <RegionRef>Address</RegionRef>
        </Style>
        <ContainerPartRef uri="\\tonic\Address.model">  [Callout cl_ModelAdresse] 
          <Param name="Address">$Letter.Address</Param>
        </ContainerPartRef>
      </StaticContainer>  [Callout cl_StaticContainerAnfang] 
      <Container>  [Callout cl_ContainerAnfang] 
        <Par>  [Callout cl_AbsatzAnfang] 
          <Span>  [Callout cl_SpanAnfang] 
            <Data>$Letter.Address.Salutation</Data>  [Callout cl_DataBriefanrede] 
          </Span>
        </Par>
        <Par>  [Callout cl_AbsatzHalloAnfang] 
          <Style parentName="TextSpaceBefore"/>  [Callout cl_StyleTextAbstandVor] 
          <Span>  [Callout cl_AbsatzteilHallo] 
            <Text>hello and welcome to the </Text>
          </Span>
          <Span>  [Callout cl_SpanTONIC] 
            <Style>
              <FontStyle>bold</FontStyle>
            </Style>
            <Text>TONIC</Text>
          </Span>
          <Span>  [Callout cl_SpanDesigner] 
            <Text> Designer.</Text>
          </Span>
        </Par>
        <ContainerPart>  [Callout cl_ContainerPartVisibleIf] 
          <VisibleIf>  [Callout cl_visibleIf] 
            <![CDATA[$Letter.Address.isVIP]]>
          </VisibleIf>
          <Par> [Callout cl_Absatz_visibleIf] 
            <Style parentName="TextSpaceBefore"/>
            <Span>
              <Text>This paragraph should only be visible under a condition.</Text>
            </Span>
          </Par>
        </ContainerPart>
      </Container>  [Callout cl_ContainerAnfang] 
      <SectionPartRef uri="\\tonic\GreetingFormula.model">  [Callout cl_BausteinGrussformel] 
        <Param name="SB">$Letter.Clerk</Param>
      </SectionPartRef>
    </Section>
  </Document>
</RootPart>
```

**Explanation:**

- **Callout cl_Beginn.** <a id="cl_Beginn"></a>

    Start of the outer template element.
- **Callout cl_DataDef.** <a id="cl_DataDef"></a>

    Start of the definition of the template parameter **Letter of** type *Letter.datamodel*. When using the template, an instance of the Brief data model is created from the passed data source **Data** via the mapping Brief **.** Mapping and passed as a call parameter.
- **Callout cl_DokumentAnfang.** <a id="cl_DokumentAnfang"></a>

    Start of the physical document.
- **Callout cl_AbschnittAnfang.** <a id="cl_AbschnittAnfang"></a>

    Beginning and end of the section.
- **Callout cl_StyleBrief.** <a id="cl_StyleBrief"></a>

    Referencing the section style **Letter**. In this style, the **PageLayouts** property is used to assign the page layout package for the section.
- **Callout cl_ModelBriefpapier.** <a id="cl_ModelBriefpapier"></a>

    Calling the **Letter.model** model, which contributes the content for the logo region (company logo), the org block region (opening hours), and the board bar region (board members) of the underlying page layout.
- **Callout cl_StaticContainerAnfang, cl_StaticContainerAnfang.** <a id="cl_StaticContainerAnfang"></a>

    Start and end of a static container to hold the address.
- **Callout cl_StyleAddress.** <a id="cl_StyleAddress"></a>

    The static container is assigned to the **Address** region of the underlying page layout via an embedded style.
- **Callout cl_ModelAdresse.** <a id="cl_ModelAdresse"></a>

    Call the **Address.model** module (see [Example model Address.model](#section_yxq_y2m_zcb)), whose **Address** parameter (of type Address data model) is assigned an instance of the Address data model**($Letter.Address**). The address model is of type ContainerPart. That is, the content items it produces are inserted into the current container.
- **Callout cl_ContainerAnfang, cl_ContainerAnfang.** <a id="cl_ContainerAnfang"></a>

    Start and end of a container to hold the continuous document content. Since the container is not explicitly assigned to a region, it is automatically assigned to the **Body**region of the underlying page layout.
- **Callout cl_AbsatzAnfang.** <a id="cl_AbsatzAnfang"></a>

    Start of a paragraph.
- **Callout cl_SpanAnfang.** <a id="cl_SpanAnfang"></a>

    Beginning of a paragraph section.
- **Callout cl_DataBriefanrede.** <a id="cl_DataBriefanrede"></a>

    Output of the letter salutation**($Letter.Address.Salutation**).
- **Callout cl_AbsatzHalloAnfang.** <a id="cl_AbsatzHalloAnfang"></a>

    Start of a paragraph.
- **Callout cl_StyleTextAbstandVor.** <a id="cl_StyleTextAbstandVor"></a>

    Assignment of the paragraph style **TextSpaceBefore**.
- **Callout cl_AbsatzteilHallo.** <a id="cl_AbsatzteilHallo"></a>

    Paragraph part to output the text "Hello and welcome to the" in normal font.
- **Callout cl_SpanTONIC.** <a id="cl_SpanTONIC"></a>

    Paragraph part for outputting the word "TONIC" in bold font.
- **Callout cl_SpanDesigner.** <a id="cl_SpanDesigner"></a>

    Paragraph part to output the text " Designer." in normal font.
- **Callout cl_ContainerPartVisibleIf.** <a id="cl_ContainerPartVisibleIf"></a>

    Part whose content should be visible only under a certain condition.
- **Callout cl_visibleIf.** <a id="cl_visibleIf"></a>

    Visibility condition**(VisibleIf**) of the part. The content of the part should be visible only if it is a VIP address**($Letter.Address.isVIP**).
- **Callout cl_Absatz_visibleIf.** <a id="cl_Absatz_visibleIf"></a>

    Paragraph embedded in the part.
- **Callout cl_BausteinGrussformel.** <a id="cl_BausteinGrussformel"></a>

    Calling the **GreetingFormula.model** model (see [Example model GreetingFormula.model](#section_fyq_y2m_zcb)), whose **SB** parameter (of the Clerk data model type) is assigned an instance of the Clerk data model**($Letter.Clerk**).

<a id="section_yxq_y2m_zcb"></a>

### Example model Address.model

<a id="co_BeginnModel"></a>
<a id="co_ParDefModel"></a>
<a id="co_Par1Model"></a>
<a id="co_BeginnAbsatzModel"></a>
<a id="co_PartVisileIfModel"></a>
<a id="co_Span1Model"></a>
<a id="co_Span2Model"></a>
<a id="co_EndeAbsatzMOdel"></a>
<a id="co_WeitereParModel1"></a>
<a id="co_WeitereParModel2"></a>

```xml
<ContainerPart xmlns="urn:kwsoft:mtext:tonic:dom">  [Callout cl_BeginnModel] 
  <DataDefinition>  [Callout cl_ParDefModel] 
    <ParamDef name="Address" ref="\\tonic\Address.datamodel">
    </ParamDef>
  </DataDefinition>
  <Par>  [Callout cl_Par1Model] 
    <Span>
      <Data>$Address.Salutation</Data>
      <Text> </Text>
      <Data>$Address.Title</Data>
    </Span>
  </Par>
  <Par>  [Callout cl_BeginnAbsatzModel] 
    <ParPart>  [Callout cl_PartVisileIfModel] 
      <VisibleIf><![CDATA[$Address.FirstName != '']]></VisibleIf>
      <Span>  [Callout cl_Span1Model] 
        <Data>$Address.FirstName</Data>
        <Text> </Text>
      </Span>
    </ParPart>
    <Span>  [Callout cl_Span2Model] 
      <Data>$Address.LastName</Data>
    </Span>
  </Par>  [Callout cl_BeginnAbsatzModel] 
  <Par>  [Callout cl_WeitereParModel1] 
    <Span>
      <Data>$Address.Street</Data>
    </Span>
  </Par>
  <Par>  [Callout cl_WeitereParModel1] 
    <Span>
      <Data>$Address.ZipCode</Data>
      <Data>$Address.Town</Data>
    </Span>
  </Par>
</ContainerPart>
```

**Explanation:**

- **Callout cl_BeginnModel.** <a id="cl_BeginnModel"></a>

    Outer part representing the root element of each model. The *ContainerPart* part type specifies that this model can be inserted into container elements. The content elements that the model creates are attached to the existing content of the parent container.
- **Callout cl_ParDefModel.** <a id="cl_ParDefModel"></a>

    Definition of the model parameters. The model has one parameter, which is addressed within the model under the name **Address** and is of the type of an address data model.
- **Callout cl_Par1Model.** <a id="cl_Par1Model"></a>

    Paragraph to output the salutation**($Address.Salutation**), a space and the title**($Address.**Title).
- **Callout cl_BeginnAbsatzModel, cl_BeginnAbsatzModel.** <a id="cl_BeginnAbsatzModel"></a>

    Beginning and end of a paragraph.
- **Callout cl_PartVisileIfModel.** <a id="cl_PartVisileIfModel"></a>

    Part whose content (first name) should be visible**(VisibleIf**) only if the first name is not empty**($Address.FirstName != ''**).
- **Callout cl_Span1Model.** <a id="cl_Span1Model"></a>

    Paragraph part, to output the (non-empty) first name, followed by a space.
- **Callout cl_Span2Model.** <a id="cl_Span2Model"></a>

    Paragraph part to output the last name.
- **Callout cl_WeitereParModel1, cl_WeitereParModel1.** <a id="cl_WeitereParModel1"></a>

    Further paragraphs to output the rest of the address data.

<a id="section_fyq_y2m_zcb"></a>

### Example model GreetingFormula.model

<a id="co_SectionPartGruss"></a>
<a id="co_ParamDefGruss"></a>
<a id="co_Container1Gruss"></a>
<a id="co_ContainerStyleGruss"></a>
<a id="co_Par1Gruss"></a>
<a id="co_GrafikBeginnGruss"></a>
<a id="co_DataUriGruss"></a>
<a id="co_ImageStyleGruss"></a>
<a id="co_GrafikEndeGruss"></a>
<a id="co_WeitererAbsatzGruss"></a>

```xml
<SectionPart xmlns="urn:kwsoft:mtext:tonic:dom">  [Callout ] 
  <DataDefinition>  [Callout cl_ParamDefGruss] 
    <ParamDef name="SB" ref="\\tonic\Clerk.datamodel">
    </ParamDef>
  </DataDefinition>
  <Container id="GreetingFormula">  [Callout cl_Container1Gruss] 
    <Style>  [Callout cl_ContainerStyleGruss] 
      <RegionRef>Body</RegionRef>
    </Style>
    <Par>  [Callout cl_Par1Gruss] 
      <Style>
        <SpaceBefore>0.3cm</SpaceBefore>
        <PrevWidows>4</PrevWidows>
        <KeepWithPrevious>true</KeepWithPrevious>
       </Style>
       <Span>
         <Text>Yours sincerely</Text>
       </Span>
    </Par>
    <Image>  [Callout cl_GrafikBeginnGruss] 
      <DataUri>$SB.SignatureGraphic</DataUri>  [Callout cl_DataUriGruss] 
      <Style>  [Callout cl_ImageStyleGruss] 
        <Stretch>keep_aspect_ratio</Stretch>
        <KeepWithPrevious>true</KeepWithPrevious>
        <Height>2.0cm</Height>
      </Style>
    </Image>  [Callout cl_GrafikBeginnGruss] 
    <Par>  [Callout cl_WeitererAbsatzGruss] 
      <Style>
        <KeepWithPrevious>true</KeepWithPrevious>
      </Style>
      <Span>
        <Data>$SB.Name</Data>
      </Span>
    </Par>
  </Container>
</SectionPart>
```

**Explanation:**

- <a id="cl_SectionPartGruss"></a>

    Outer part representing the root element of each model. The part type *SectionPart* specifies that this model can be inserted into container elements.
- **Callout cl_ParamDefGruss.** <a id="cl_ParamDefGruss"></a>

    Definition of model parameters. The model has a parameter that is addressed within the model under the name **SB** and is of the type of a clerk data model.
- **Callout cl_Container1Gruss.** <a id="cl_Container1Gruss"></a>

    Beginning of a container. The container has the ID **GreetingFormula**. This ID can be used, for example, to access the container from a guide entry (see [Guide](13-interactivity.md#section_zdt_jkp_fdb)).
- **Callout cl_ContainerStyleGruss.** <a id="cl_ContainerStyleGruss"></a>

    The container is explicitly assigned to the **Body** region of the underlying page layout via an embedded style.
- **Callout cl_Par1Gruss.** <a id="cl_Par1Gruss"></a>

    Paragraph to output the text "Sincerely yours". An embedded style sets the paragraph properties for spacing and text flow.
- **Callout cl_GrafikBeginnGruss, cl_GrafikBeginnGruss.** <a id="cl_GrafikBeginnGruss"></a>

    Beginning and end of a graphic.
- **Callout cl_DataUriGruss.** <a id="cl_DataUriGruss"></a>

    The URI of the signature graphic is assigned dynamically via the **SignatureGraphic** node of the clerk data model. The node returns a resource name that includes the clerk name (e.g. mtx:\\\\tonic\\Graphics\\MaxMustermann.png).
- **Callout cl_ImageStyleGruss.** <a id="cl_ImageStyleGruss"></a>

    Style embedded in graphic to set graphic properties for size and text flow.
- **Callout cl_WeitererAbsatzGruss.** <a id="cl_WeitererAbsatzGruss"></a>

    Additional paragraph to output the clerk name.

<a id="section_jgp_4cn_z2b"></a>

## Template designer

The M/TEXT TONIC template designer enables the graphical creation and maintenance of templates and models. It displays the interpreted document model in WYSIWYG mode in the right window. The left window displays the structure tree with the hierarchical elements of the document model. Both windows are connected with each other: if an element is clicked in one window, it will be focused in the other window. The **Code** tab can be used to switch to the Code view. Here the XML code (see e.g. [Example template](#section_ewq_y2m_zcb)) of the resource is displayed. Changes can be made in all three areas.

**Note.**

To switch between the different tabs, use the shortcuts *Ctrl + Alt + Numeric Keypad 1*( *Design* tab) to *Ctrl + Alt + Numeric Keypad 4* ( *Metadata* tab).

All available shortcuts can be found in the preferences (*Window - Preferences - General - Keys*). There you can also filter (e.g. by TONIC) and specify your own shortcuts.

<a id="section_edj_wsq_gwb"></a>

## Types of dynamic modification of documents

In common text applications, documents are structured in such a way that both their visual appearance and their behavior depend on the data context or authorization situation. There are different degrees of variability in documents:

- Text passages contain variable values (e.g. name in salutation): This is mapped by *variables in the document*.

    Here the variability is controlled by the data situation.
- Contents are optional or alternatives are to be displayed depending on the data situation (e.g. different text if a family member is already a customer): This is mapped by *control structures* in the document*(VisibleIf*, *ForEach*,*Switch*/*Case*).

    Here the variability is controlled by the data situation.
- Styles are variably adjusted based on the data situation (e.g. red font for a negative balance, black font for a positive balance): This is mapped by *dynamic styles* in the document*(DynamicStyles*).

    Here the variability is controlled by the data situation.
- Content should only be added if certain other content (*parts*, *models*) is present in the document (e.g. an attachment is only output if a certain model has been inserted): This is mapped via *Pubilized Data Model Nodes*.

    Here the variability is controlled by the contents of the document.
- Different users should have different possibilities to make changes to the document in the user editor: This is mapped by editing permissions*(ModificationRights*).

    Here, the variability is controlled by the user.
- A document should be displayed in different languages, depending on who it is addressed to (e.g. a Spanish customer should receive a document in Spanish: This is mapped in the template by *translation elements*.

    Here the variability is controlled by the data situation.
- Different resources are to be used depending on the document context (e.g. a template that is basically the same in terms of layout and/or document structure incorporates logo and models using relative resource paths, whereby in the M/TEXT projects of the departments the resources are covered by resources with the same name).

    Here, variability is controlled by the workspace project in which the template resides.
- Different resources should be used depending on the data situation (e.g. a text in the same document should be output in a different language depending on the recipient): This is mapped via *fragment projects*.

    Here the variability is controlled by the data situation as well as by the location of the template.

[Text Administration chapter index](README.md)
