<a id="chapter_ycp_53c_gvb"></a>

# Layouts

In a document template, content can be placed only in designated areas called regions. Regions are rectangular areas intended to hold specific content, for example, a region for the recipient's address, a region for the board bar, and a region for the letter content. Content output is always possible only within regions. No content can be output outside the defined regions. The following graphic shows the document template of a cover letter as it appears in the TONIC Template Designer. The contents are placed in designated regions. The regions can be recognized by the gray border.

During the layout definition the regions of the document are defined and positioned in separate layout files.

<a id="section_iwk_gwm_fpb"></a>

## Page layouts

Page layouts are defined in a separate project resource (.pageLayouts) as a reusable layout package. A layout package contains the layouts for the different page types**(First Page**, **Front Pages**, **Back** Pages, **Standard**) of a document. Layouts for all page types do not necessarily have to be included. At least the definition of a standard layout is included. When a page change occurs, the system determines the page type of the following page and checks whether the assigned layout package contains a layout definition for this page type. If it is included, the layout is used for the next page. The following ranking is taken into account during the check:

- **First page**: used if it is the first document page.
- **Front pages**: Used if it is a front page.
- **Back pages**: Used if it is a back page.
- **Default**: Used if no other applicable layout was found in the layout definition for the page type.

To avoid having to define regions that are present in multiple layouts (e.g. the region for the board bar or the company logo) repeatedly, they can be swapped out to stand-alone individual layouts (.pageLayout) and referenced as base layouts in the layout packages.

Regions are only printed in the specified size on the page type on which they are defined. If a region is defined with the same name on several page types, it is printed with the same content on all these page types. However, if the content on the different page types is to differ (e.g. different headers for duplex printing), regions with different names must be created for the individual page types, which can then be filled separately with content in the template. The only exception is the **Body** region, which may be continued on subsequent pages depending on the content. It should be defined accordingly on all page types.

In various application situations, the handling of regions on the last document page has a special position. For example, a footer region for outputting notes on subsequent pages should not be produced on the last document page, while a region for outputting a final board bar should only be produced on the last document page. The dynamization of the region production depending on the last document page is done by a corresponding region property.

<a id="section_p3l_1xm_fpb"></a>

## Responsive layouts

Responsive layouts are defined in a standalone, reusable project resource (.responsiveLayout).

Responsive layouts are used in the context of creating non-page-based output formats, such as HTML documents. The special feature of such output formats is that the final formatting or layout of the document is not determined during document creation in Serie M/, but only when the document is displayed on the recipient's device. The display program (the browser) takes into account the current screen size, window width, orientation (landscape/ portrait) and other properties of the end device. In fact, the page used to display an HTML document in the browser is a single page that is infinitely long (vertical scroll bars) and dynamically wide (window width).

Ideally, the layout of the document adjusts to the available width of the display area: Line wrapping is done dynamically according to the current width (no horizontal scrollbars), and for narrower widths, the number of adjacent areas is reduced by placing them one below the other. In HTML documents, this behavior is achieved by using appropriate Cascading Style Sheets (CSS), in which media queries are used to react to the conditions of the end device.

Responsive Layouts in M/TEXT TONIC are used to define the arrangement and size of the regions of the document depending on the screen size. A Responsive Layout includes layout definitions for **desktop**, **tablet**, **mobile portrait**, **mobile landscape**screen sizes as well as user-defined formats. A layout is defined in a two-dimensional grid of rows and columns in which the regions are arranged. The concept of this grid model is based on the basic concept of the grid **layout system** in CSS.

Responsive layouts are taken into account when generating HTML documents with the **M/TEXT TONIC HTML Renderer**. They form the basis for generating the required Cascading Style Sheets (CSS) with corresponding media queries. In the M/TEXT TONIC User Editor and in the M/TEXT TONIC Template Designer in M/Workbench, the display mode can be switched between Page Layout and Responsive Layout when Page Layout and Responsive Layout are used simultaneously in a template.

**Note.**

In addition to adjusting the layout, it may also be necessary to adjust certain style properties to the screen size of the end device. M/TEXT TONIC supports this by defining style variants (see [Style variants](08-properties-and-styles.md#section_rhb_hvq_ssb)).

[Text Administration chapter index](README.md)
