<a id="section_kcg_dmw_nvb"></a>

# Watermark

Watermarks are usually used to visually identify a document that is not in its final form. For this purpose, watermarks in the form of text or images (for example, the text "Draft") are printed over or behind the actual document content.

Watermarks in M/TEXT are defined at destinations in the *mtext.conf* file. SVG graphics are used as watermarks.

**Example.**

If you define a watermark with the text "TEST", insert it into the destination **Standard** and activate it on the test server, the watermark will be printed on all printouts from the test server, so that no documents are sent by mistake.

<a id="section_gwg_dmw_nvb"></a>

## The requirements

The destination *export-application/pdf* is to be used exclusively to print documents on a test basis. Therefore, all documents that are printed via this destination should have the word **PREVIEW** as a watermark in the background.

<a id="section_hwg_dmw_nvb"></a>

## The implementation

**The following elements must be prepared:.**

- An SVG graphic with the text **PREVIEW**.

1. Open the *mtext.conf* file in the *Configuration* project.
1. Open the context menu on the *Configuration - Destinations - Destination - export-application/pdf* node.
1. Select *Add wat* ermark to create a watermark group. On this watermark group select *Add* watermark in the context menu again.
1. Under *Resource*, select the prepared SVG graphic.

    **Cross Reference.**

    For information on further setting options, see the manual 'MWorkbench'.
1. All documents that are output via the destination *export-application/pdf* receive a watermark.

[Text Administration chapter index](README.md)
