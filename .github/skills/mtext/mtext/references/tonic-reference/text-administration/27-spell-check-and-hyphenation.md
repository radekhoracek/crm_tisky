<a id="section_umm_2ql_ypb"></a>

# Spell check and hyphenation

The files required for spell checking and hyphenation are supplied for Czech**(cs_CZ**), German**(de_DE)**, English (**en_GB** and **en_US)**, Italian**(it_IT**), Polish (**pl_PL**) and Slovak**(sk_SK**) in the standard configuration.

For other languages, the required files can be downloaded from the Internet or created by the user.

Spell checking and hyphenation are always based on the language defined in the current element (e.g. document, section, container, paragraph, span).

<a id="section_l1n_2ql_ypb"></a>

## The requirements

The template created in [Multilingual design of document contents without AI translation service](26-multilingualism.md#section_skv_3gk_f3b) should be spell-checked in the respective language, and hyphenation should be performed according to the country-specific rules.

<a id="section_m1n_2ql_ypb"></a>

## The implementation

**The following elements must be prepared:.**

Document template with text paragraphs prepared according to the document language.

1. Hyphenation in TONIC is based on *FOP XML Hyphenation Patterns*, which are generated from *TeX Hyphenation Pattern* files and have XML format. Copy the required XML file for Italian **it.xml** and French **fr.xml** into the M/TEXT project *\\Configuration*, *hyphenation* subdirectory.
1. Spell check dictionaries must be in a TONIC internal format for TONIC. For each language (e.g. de_DE, en_GB, ...) there is a \*.bin and a \*.json file. These dictionaries are created by a Wizard which converts M/TEXT Classic or M/SPELL dictionaries or Hunspell dictionaries (\*.dic, \*.aff) into TONIC format. The Hunspell dictionaries are available for download on the Internet. Please note the open source licenses.

    Open the wizard via *File - New - Other*... - *M/TEXT TONIC - TONIC dictionary spell checker*.
1. As *directory* enter the path to the stored dictionary and select the dictionary **dictionary_it_CH** or**dictionary_fr_CH**. As *locale* enter the value **it_CH** or **fr_CH** .

    Suggestion lists already defined in an existing **mspell.exceptions_xx_XX.xml** (includes not related to hyphenation and excludes) can be included here by activating the corresponding option. Please note that after changes in the suggested corrections, the associated dictionary must be recreated so that these changes also take effect in the M/TEXT TONIC editor.
1. Open the document template and enter **it_CH** as the document language. The texts will now be displayed, checked and separated in Italian. After changing the document language to **fr_CH**, the checking and hyphenation will be done with the French dictionaries.

    If individual words or text passages are to be checked in a language other than the one defined in the paragraph, select them and set the desired language in the properties window under *Language & Spelling*.

**Good to know...**

|   |
| --- |
| - A possible source for the FOP XML files for hyphenation is the page `http://offo.sourceforge.net/#FOP+XML+Hyphenation+Patterns`, which offers a download package (offo-hyphenation.zip) containing XML files in different languages. The files are under different open source licenses, which must be respected.<br>- The spelling of data input fields and data model nodes that can be edited in the document can also be optionally checked in the end user editor. To do this, focus on the data entry field in the *Data* section of the User Interaction Designer or the data model node in the *structure tree* and set the value of the *Spell Check* field to *true* in the *Advanced* tab of the *Properties* view. The language of the spell checker is the document language.<br>- You can specify a hyphenation location for a single word in a document template by placing the mouse pointer at the appropriate location in the word and selecting *Insert - Soft* Hyphen in the context menu. The word will then be hyphenated only at that location.<br>- A spell check can also be performed in the end user editor (see MTextTonicEditor). For this, the end user must have the permission to be able to change the text (EDIT, see [Assign permissions](30-assign-permissions.md#section_yzl_mtr_rhb)).<br>- The system supports users in M/TEXT Content Hub and M/TEXT TONIC Editor by suggesting of words that have been marked as incorrect/unknown by the spell checker for inclusion in the central spelling dictionaries. The suggested words are submitted to an administrator, who decides whether to include them in the extension list for the spell check dictionaries (*mspell.exceptions_&lt;language&gt;.xml*). The view *Dictionary Enhancement Suggestion* for this is described in the M/Workbench for M/TEXT manual. |

[Text Administration chapter index](README.md)
