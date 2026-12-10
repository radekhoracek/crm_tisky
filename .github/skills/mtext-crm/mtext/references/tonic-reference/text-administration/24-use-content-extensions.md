<a id="section_grw_cmw_nvb"></a>

# Use content extensions

<a id="section_lmx_cmw_nvb"></a>

## The requirements

A model should contain the framework for a cover letter so that it can be referenced from different templates. However, the textual content of the cover letter is to be defined at each template.

<a id="section_mmx_cmw_nvb"></a>

## The implementation

**The following elements must be prepared:.**

- Template for a cover letter

1. Open the template for a cover letter.
1. Extract a model that contains the output settings, the model for the letterhead, salutation and Greeting model.
1. Name the new model **CoverLetter** and save it in a library project.
1. If you have locked the models in the structure tree (), you will no longer see the contents of the model. To change the model, open it in the content window or unlock models from library projects in the structure tree ().
1. Insert a content extension into the container in the model after the salutation.
1. Open the Properties view on the content extension and assign the *ID*CoverLetterContent.
1. Lock the model again via the symbol .
1. To insert content into the content extension, open the context menu in the structure tree and select *Insert - Container*. Paste your content into the container.
1. You can now save the template as a copy template or insert the **CoverLetter** model into any template. The content that is inserted into the content extension is then saved at the corresponding template. The model itself remains unchanged.

[Text Administration chapter index](README.md)
