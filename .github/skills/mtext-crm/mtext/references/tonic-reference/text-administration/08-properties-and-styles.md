<a id="section_dwq_y2m_zcb"></a>

# Properties and styles

Document templates and the models they contain consist of elements that describe the contents of the document. The elements are arranged hierarchically and are subject to well-defined nesting rules. At the outermost level is the document containing one or more sections. Within it are other elements such as tables or text. The totality of these elements is the document model (DOM = Document Object Model).

The elements of the document model get their properties (e.g. fonts, spacing and indents, borders, page layouts for sections, etc.) exclusively from assigned element styles. A**style** is an independent element of the document model and represents a collection of properties.

Some elements of the document model with their style definitions are shown in the following figure.

Styles have a type (SectionStyle, ContainerStyle, ParStyle, etc.) that determines which elements they are valid for. Styles can reference a parent style of the same type to inherit its properties.

Basically, there are two types of styles:

- **Generic styles**: styles that have not been assigned a name are generic styles. The properties defined in them automatically apply to all elements of the corresponding type (e.g. ParStyle for all Par elements) and they are the basis for further style definitions of this type.
- **Named styles**: styles that have been assigned a name. They apply only if they are explicitly assigned to an element via a style reference.

The location where a style is defined determines its scope:

- Styles defined in a standalone project resource named **Default.styleCollection** are valid in all templates or modules of the project and in projects inheriting from it. If multiple Default.styleCollection resources exist in a project inheritance chain, the different styles defined in them are combined. When a style is defined repeatedly (for example, a style with a specific name), the style properties are not combined. In this case, only the style definition closest to the template project in the project inheritance chain applies.
- Styles defined in a particular element are valid only within that element (and its child elements). This can be used, for example, to define styles that are valid only within a template (definition in *RootPart*), in models (definition in *DocumentPart*, *SectionPart*, ...) or in parts of them (e.g. in a table).

In addition to its own element properties, a style can also define the properties of contained child elements. For example, in addition to table properties (border, spacing, etc.), a table style can also define the properties of paragraphs contained in the table.

Styles take inheritance into account. Properties of inherited styles are inherited if these properties are not defined in the inheriting style. If properties are defined in both the inheriting and inherited styles, the following order applies:

1. Properties from the style definition embedded in the element.
1. Properties from styles referenced as parent style.
1. Properties from child element styles of the appropriate type defined in one of the parent styles (e.g. a paragraph style from a table style that also defines the style of contained paragraphs).
1. Properties from a generic style definition of the matching type (e.g. a default paragraph style that applies to all paragraphs). The following rule applies: The first style found is applied. This is true even if there is a generic style that more specifically reflects the nesting of the element in question. For example, a style is considered "found first" if it is defined earlier in the style collection.

Assigning a style reference can be done statically or dynamically:

- Statically, it is done by defining the name of the referenced style as a constant in the **parentName** attribute of the **style element**.
- Dynamically it is done by using the **DynamicStyleRef element**. Here, the style referenced by the **Name** element attribute is used only if the **condition**defined in the element is true. An element can contain multiple DynamicStyleRef elements. If multiple conditions apply, the referenced styles are combined.

    Properties of dynamic styles are applied only to the referencing element and not inherited to child elements.

**Example.**

The following example shows a snippet from a template where the following style definitions are made:

- A generic paragraph sub-style (SpanStyle) that defines the font family (FontFamily) "SERIF" and the font size (FontSize) 12 point. The properties defined here automatically apply to all paragraph parts (Span) of the document and are the basis for further paragraph part style definitions.
- A named paragraph part style "Highlight". This style inherits all the properties of the generic paragraph style and adds the bold font style.
- Two named paragraph sub-styles "BalanceNegative" and "BalancePositive". These styles reference the "Highlight" style as the parent style (parentName="Highlight"). They inherit its properties and extend them with the text color (TextColor) Red and Green respectively.

The defined styles are then used in a paragraph:

- The "Highlight" style is referenced in the first paragraph part (parentName="Highlight") to output the text "Balance: " in bold.
- The styles "BalanceNegative" and "BalancePositive" are dynamically referenced in the second paragraph part (DynamicStyleRef) to output the balance in red or green depending on the value.

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom">
 <Style>
  <SpanStyle>
   <FontSize>12000.0mpt</FontSize>
   <FontFamily>SERIF</FontFamily>
  </SpanStyle>
  <SpanStyle name="Hervorhebung">
   <FontStyle>bold</FontStyle>
  </SpanStyle>
  <SpanStyle name="SaldoNegativ" parentName="Hervorhebung">
   <TextColor>rgb(255,0,0)</TextColor>
  </SpanStyle>
  <SpanStyle name="SaldoPositiv" parentName="Hervorhebung">
   <TextColor>rgb(0,255,0)</TextColor>
  </SpanStyle>
 </Style>
 ...
 <Document>
  ...
  <Par>
   <Span>
    <Style parentName="Hervorhebung"/>
    <Text>Saldo: </Text>
   </Span>
   <Span>
    <DynamicStyles>
     <DynamicStyleRef name="SaldoNegativ">
      <![CDATA[$Saldo < 0]]></DynamicStyleRef>
     <DynamicStyleRef name="SaldoPositiv">
      <![CDATA[$Saldo >= 0]]></DynamicStyleRef>
    </DynamicStyles>
    <Data>$Saldo</Data>
   </Span>
  </Par>
  ...
 </Document>
</RootPart>
```

**Note.**

For a description of all style properties, see [Description of style properties](36-reference.md#section_csw_dt5_nhb).

<a id="section_rhb_hvq_ssb"></a>

## Style variants

Style variants are used in the context of creating non-page-based output formats, such as HTML documents. They are used in conjunction with Responsive Layouts (see [Responsive layouts](07-layouts.md#section_p3l_1xm_fpb)) to adapt content design to the screen size of the end device.

Each style can contain a list of**variants** for this purpose, where each variant uses a media query**(Media**Query) to specify the screen size for which the properties defined in the variant are valid.

The screen size is specified in the media query as the minimum media width**(MinMediaWidth**). If multiple variants are defined, a maximum media width is implicitly added to each variant to avoid overlapping of the variants. For example, if there is one variant with a minimum media width of 400px and another with 900px, the properties of the first variant will be used for screen sizes from 400px to 899px and the properties of the other variant will be used for screen sizes of 900px and larger. If a style variant does not define a minimum media width rule, it applies to all screen sizes not covered by other style variants with minimum media width.

When using a Responsive layout, the style properties of a matching style variant take precedence over the same properties defined directly in the style or in another style variant. When using page layouts, style variants are ignored.

**Example.**

The following example shows a snippet from a template where the right and left inner spacing of the container is defined in a container style. For the production of page-based output formats, the spacing is set to 3.0 cm. For the production of non-page-based output formats, the spacing is adjusted using style variants. For a minimum media width of 900 pixels, 2.0 cm is agreed, for a minimum media width of 400 pixels, 1.0 cm is agreed. Via the last style variant (without rule for minimum media width), the distances are set to 0.0 cm. It applies to media with a width smaller than 400 pixels.

```xml
<Container>
 <Style>
  <Padding left="3.0cm" right="3.0cm"/>
  <Variants>
   <ContainerStyleVariant>
    <MediaQuery>
     <MinMediaWidth>900.0px</MinMediaWidth>
    </MediaQuery>
    <Padding left="2.0cm" right="2.0cm"/>
   </ContainerStyleVariant>
   <ContainerStyleVariant>
    <MediaQuery>
     <MinMediaWidth>400.0px</MinMediaWidth>
    </MediaQuery>
    <Padding left="1.0cm" right="1.0cm"/>
   </ContainerStyleVariant>
   <ContainerStyleVariant>
    <Padding left="0.0cm" right="0.0cm"/>
   </ContainerStyleVariant>
  </Variants>
 </Style>
...
</Container>
```

<a id="section_myq_y2m_zcb"></a>

## Element nesting and positioning

**Box model**

The arrangement and positioning of elements of the document model in M/TEXT TONIC is based on the so-called "box model". Each output element (section, container, paragraph, table, ...) is represented by a rectangular box. Each box has a space before and after it, an outer space, a frame and an inner space. These spaces are defined by styles.

**Nesting**

In the document model, successive element boxes are stacked according to the writing direction of the Latin writing system (from left to right and from top to bottom) in the box of their parent element. The outermost box is always a container assigned to a region of a layout.

**Definition of spacings**

When the element content is output, *outer* spacing, *border* and *inner spacing* are always generated according to their definition. The generation of *spacing before* and *spacing after* is **dynamic**, .i.e. they are not taken into account during page breaks at the start of the page or at the end of the page. Appropriate combination rules can be defined to control the handling of consecutive spacing. Their effects are described in [Dealing with neighbour spaces](#section_gfq_hjz_jyb).

**Define fixed height**

The height of an element box is always composed of the content height and the heights of the inner spacing, frame and outer spacing. The *Height* property can be used to define a content height that differs from the actual content height. Either a fixed value can be defined or the content height can be extended to the (fixed) height of the parent element.

**Width and special position of the span**

The width of an element box always corresponds to the available content width of the parent element. Consecutive element boxes are thus stacked vertically in the parent element. The span element (paragraph part) has a special position. If its content is wider than the available space in the box of the parent element (paragraph), it is wrapped accordingly and divided into several element boxes. If the content is shorter, the element box is not expanded to the width of the parent element and is as wide as the content. Consecutive span elements are thus stacked first horizontally and then vertically in the parent element. Another peculiarity of the span element is the treatment of *spacing before* and *spacing after* it. They are not arranged above and below the element box, but to the left and right of it. Also with the Span element, the generation of Spacing *Before* and Spacing *After* is dynamic, i.e. they are generated only between different spans. They are not considered at the beginning or end of the line.

When defining *outer spacing*, *inner spacing* and *frame*, the spacing values or line properties can be defined separately for top, bottom, left and right sides respectively. In combination with the possibility of nesting element boxes, elements can be positioned exactly and provided with any border.

<a id="section_gfq_hjz_jyb"></a>

### Dealing with neighbour spaces

The setting in the *Neighbor Spacing* style property determines the resulting distance that occurs for two consecutive elements that have a *Space before* or *Space after* them. It does not matter which output elements are involved. The behavior for two consecutive paragraphs, for example, is the same as the behavior for a paragraph following a container.

For the style property *Neighbor Spacing* there are the options *Combine*, *Overwrite*, *Use smaller*, *Use bigger*.

The resulting total distance between two elements is obtained from the combinations of the style properties *Neighbor Spacing*. The rules for this are listed in the following table.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
|  |  | Space 1 |  |  |  |
|  | Style property<br>Neighbor Spacing | Combine | Overwrite | Use bigger | Use smaller |
| Space 2 | Combine | Space 1 + Space 2 | Space 1 | max( Space 1, Space 2) | min( Space 1, Space 2) |
|  | Overwrite | Space 2 | Space 1 | Space | Space 2 |
|  | Use bigger | max( Space 1, Space 2) | Space 1 | max( Space 1, Space 2) | max( Space 1, Space 2) |
|  | Use smaller | min( Space 1, Space 2) | Space 1 | max( Space 1, Space 2) | min( Space 1, Space 2) |

The specification *max( space 1, space 2)* in the table means that the total space is equal to the larger of the two individual spaces. The specification *min( space 1, space 2)* in the table means that the total space is equal to the smaller of the two individual spaces.

[Text Administration chapter index](README.md)
