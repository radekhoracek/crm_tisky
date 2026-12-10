<a id="section_yzl_mtr_rhb"></a>

# Assign permissions

In the environment of document creation and output management, it makes sense that not every user has access to the entire system or change rights to all documents. As part of the Serie M/, M/USER manages role- or person-specific permissions and settings.

**Cross reference.**

For more information, see the section on M/USER in the manual 'MWorkbench' (MWorkbench_En.pdf).

The following example shows how to handle permissions for users and M/USER roles in the M/TEXT TONIC section.

<a id="section_zbm_mtr_rhb"></a>

## The requirements

- The document template of a letter should not be changeable by the user. Only entries in input fields should be possible.
- One area of the document template should be freely editable for the employees in the processing department. Here, free text can be inserted and contents can be changed.

<a id="section_qdm_mtr_rhb"></a>

## The implementation

**The following elements must be prepared:.**

- Document template of a letter, which contains the container **body** for continuous text.
- The definition of the M/USER role **Processing**

1. In the document template **Letter**, in the *structure* tree, focus on the document.
1. In the *Properties* view in the *Advanced* tab, you will find the entries *Allowed* and *Denied* under *Change rights*. Open the dialog for the change rights in one of the two entries by clicking on the button  button to open the dialog for the change rights.
1. In the upper part of the dialog the allowed operations are defined. Check if for the role **EVER** the value *INPUT* is set to **Allowed**.

    The value *INPUT* refers to the changes of data fields in the data input area or via inplace editing. The *EDIT* value refers to the modification of content such as modifying, deleting and adding.
1. In order to declare the free text area as freely editable for the department of **processing**, focus the object which should be editable (e.g. a *container* or *paragraph*) in the structure tree. Surround the object with a part using the *Logic - Part* context menu.
1. Focus on the *part in* the *structure tree* and in the *Properties* view in the *Advanced* tab, in the *Allowed* field, select the button .
1. In the following dialog select the role **icon**and set the entries for *EDIT* and *INPUT* to **Allowed**.
1. You have modified the template in such a way that users of the user interface have editing rights in the free text area. In the rest of the document, only data fields can be edited.

**Good to know...**

|   |
| --- |
| - An insertion *point rule* file can be referenced in the Insertion point rule field. This file contains specific information about objects that may be inserted. (For detailed information on creating and maintaining insertion point rule files, see [Insertion points](12-configure-permissions-for-the-end-user.md#section_vjt_nmd_zwb).)<br>- It makes sense to point out the free text entry to the clerk by the *guide* and to direct him to the appropriate place. The implementation for this is described in [Insert content link for free text input](22-embedding-data.md#section_k4p_zg3_thb).<br>- Change rights are assigned in M/TEXT TONIC exclusively to the *document* and to *parts*.<br>- *Inplace editing of* data model nodes requires not only the INPUT permission. In addition, the data field must be defined as *editable*.<br>- User permissions can also be assigned dynamically. In the following example, editing is only allowed when the status is set to "Released". |

[Text Administration chapter index](README.md)
