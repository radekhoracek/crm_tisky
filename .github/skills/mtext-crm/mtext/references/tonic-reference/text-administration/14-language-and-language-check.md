<a id="chapter_xhr_db3_dvb"></a>

# Language and language check

<a id="section_nt2_jv3_w1c"></a>

## Multilingualism

In M/TEXT, both the **document content** and the **user interface** and **user guidance in** the M/TEXT TONIC user editor can be adapted to the language of the user or to the language of the recipient of a document.

The different localizable areas in the M/TEXT TONIC User Editor

**Cross reference.**

You can also customize the language of the M/Workbench interface. For more information, please refer to the manual 'MWorkbench'.

<a id="section_l3r_db3_dvb"></a>

### User interface

Menus, the toolbar and the Properties area in the M/TEXT TONIC User Editor are displayed in the language defined for the user in M/USER.

Setting the user language in M/USER

**Note.**

To also have the display of available paragraph styles and paragraph sub-styles in the user editor available in the user interface language, give the styles a localizable *title* as shown in the following figure.

Defining translations of a paragraph style into different languages

<a id="section_m3r_db3_dvb"></a>

### Document language

Multilingual **document content** is defined at the paragraph level. In this case, the paragraph content is defined multiple times within the paragraph element**(Par**), separated by language. The paragraph element contains a child element for the translation list**(Translations**).

**Example.**

Excerpt from the structure tree of a template with translation elements at the paragraphs

The control of the concrete **document language** at runtime is done by the  **metadata $Metadata.DocumentLanguage**. Typically, this metadata is a computed node in which the language is determined via a JavaScript expression from the passed subject application data (e.g., recipient language). The language is specified via the 3-character language abbreviation, which is also used in M/USER for the user language (GER, ENG, ITA, ...) or via a Java locale code consisting of language, country and variant (de_DE, en_EN, ...). Paragraphs and dialog elements of the document are output in the language set via this metadata. The hyphenation and spell check language is automatically set to this language for the translated paragraph contents.

If the **$Metadata.DocumentLanguage** metadatum is empty, the default language defined in the *Global* section of the M/TEXT configuration file *mtext.conf.xml* is used.

By defining an explicit **element**language, it is possible to switch to a language different from the document language within a document. The element language is set through the **Language** child element by a JavaScript expression and inherits to all child elements of the element. Element-specific language switching affects only the paragraph language. The language of dialog elements defined in the element is not switched.

If no language is set for a document or its elements, or if there is no translation for the set language, the **default language of** the element is used. For paragraphs, the content defined directly in the paragraph (without embedding in a translation element) is the default language content. For UI elements, the value of the attribute that does not have a language-specific suffix (for example, title) is the default language value.

**Example.**

The following example shows an excerpt from a multilingual template. It contains translations for English and Italian, German is the default language. The multilingual values are the title and description of the template, the title and description of the guide entry, the title of the input field in the data input area, and the paragraph text.

```xml
<RootPart xmlns="urn:kwsoft:mtext:tonic:dom"
  title="Beispiel" title-en_GB="Example" title-it_IT="Esempio"
   description="Beispielvorlage"
   description-en_GB="Sample template"
   description-it_IT="Esempio template">
 <UIContribution>
  <GuideArea>
   <ContentLink dataNode="$Metadata.Domain"
    title="Kundennr." title-en_GB="Customer no." title-it_IT="Cliente no."
    hint="Bitte Kundennummer eingeben"
    hint-en_GB="Please enter customer number"
    hint-it_IT="Si prega di inserire il numero cliente">
   </ContentLink>
  </GuideArea>
  <InputArea>
   <Field dataNode="$Metadata.Domain"
    title="Kundennr." title-en_GB="Customer no." title-it_IT="Cliente no.">
   </Field>
  </InputArea>
 </UIContribution>
 <Document>
  <Section>
   <Container>
    <Par>
     <Span>
      <Text>Das ist der Absatztext in Deutsch. Er ist direkt im </Text>
      <Text>Absatz definiert und ist der Inhalt der Standardsprache.</Text>
     </Span>
     <Translations>
      <Translation>
       <Language language="en" country="GB"></Language>
       <Span>
        <Text>This is the paragraph text in English.</Text>
       </Span>
      </Translation>
      <Translation>
       <Language language="it" country="IT"></Language>
       <Span>
        <Text>Questo è il testo del paragrafo in italiano.</Text>
       </Span>
      </Translation>
     </Translations>
    </Par>
   </Container>
  </Section>
 </Document>
</RootPart>
```

<a id="section_n3r_db3_dvb"></a>

### User guidance

The language of the user guidance controls the language of the fields in the guide, in the data input area and in form.io dialogs as well as the language of the displayed error messages.

Multilingual user guidance is implemented by storing the values for labels, descriptions, and error messages of UI elements in multiple languages. In the elements for defining the user guidance, the corresponding attributes are available for this with a language-specific suffix (e.g. **title-de_DE**, **title-en_GB**, **title-it_IT**).

By default, the language for the user guidance is the document language**(DocumentLanguage**). Optionally, the user guidance can also be in the language of the logged-in user. The setting for this is made in the central configuration file for the user editor **\\\\Configuration\\ui\\default.editor.layout.xml**. Switching to the user language is done by entering the **UserLanguage** value in the **UI\\UIContributionLanguage** element.

Changing the user guidance language in the default.editor.layout.xml file

There are the following possibilities to assign different localizations to the individual elements affected by the user guide language:

- For all elements of the guide (action link, content link, guide folder) as well as for field groups in the data entry area, the localizations are specified directly on the DOM element at the *Title* or *Description* property.
- The data fields in the data input area receive the name and error message that was defined in the data model and can be localized there.
- However, the designation of data fields in the data input area can be overwritten directly at the data field in the TONIC DOM. To do this, use the *Label* property, which is also localizable.
- The markups of form.io form elements are localized in a separate **\*.formio.i18n** file. For more information, see [Creating dialogs for user input with form.io](25-designing-action-links.md#section_jbq_qpv_sjb).

<a id="section_jtj_gxd_svb"></a>

### Project languages

In templates and models, the default language (defined in the *mtext.conf.xml* file) and the languages defined on the project are always available. The project languages are defined on the project via the context menu.

The project languages defined here are available together with the default language in the current project as well as in the projects referencing this project.

<a id="section_ktj_gxd_svb"></a>

#### Template designer

The M/TEXT TONIC template designer in M/Workbench supports multilingualism, taking into account the languages entered in the project language **management of** the project.

- For titles or descriptions of user interface elements, there is a dialog in which entries are displayed for each language to be supported. This allows the titles or descriptions to be localized.
- By changing the $Metadata.DocumentLanguage metadata (by selecting an appropriate test case or by entering it manually in the data view), the document language can be switched on a test basis and the document content can be displayed and modified in that language.
- The **Insert into – Translations** function can be used to add translation elements to all paragraphs of a template and all interface elements. You also have the option of having the texts pre-translated by an external translation service.

<a id="section_p3r_db3_dvb"></a>

## Spell check and hyphenation

The language of hyphenation and spell checking depends on the paragraph language in the document. If the paragraph text comes from translation elements, hyphenation and spell checking is performed in the language of the translation.

Spell checking is performed using two files per language, which are located in the Configuration project in the *spellchecking* folder. These .bin and .json files are created using a Wizard. The source is either M/TEXT Classic or M/SPELL dictionaries or Hunspell dictionaries.

Hyphenation is done using *hyphenation pattern files*, which are stored for each language in the *\\\\Configuration\\hyphenation* directory. Here, exception rules for hyphenation are also defined in the *exceptions* element. To set specific hyphenation rules for selected words, add an *exceptions* node in the language-specific XML file (for example, en.xml) with the words separated by a minus sign. Each word must be on a separate line. The algorithm works case-insensitively.

```xml
<exceptions>
basket-ball
winter
</exceptions>
```

In this example, the word *basketball* in the document template is wrapped only at the location marked with the minus sign, and the word winter is not wrapped at all.

Basically, the hyphenation algorithm considers hyphens in words as suitable hyphenation points. If you do not want to hyphenate a word (for example, the word *To-do*), do the following: Specify a character in the hyphenation file that defines the allowed hyphenation positions in the words in the *exceptions list*.

```xml
<hyphen-char value="~" />
<exceptions>
basket~ball
winter
to-do
</exceptions>
```

In this example, the tilde has been set as the character for the allowed separator positions. As above, the words *basketball* and *winter*are wrapped only at the specified position and not at all, respectively. The word *to-do* is also not wrapped.

**Note.**

Note that the word *To-do* in the example will still wrap if it is written with, for example, the Unicode character "en dash" (U+2013) instead of a hyphen. To avoid this, you can either enter all possible spellings in the *exceptions list* or include the characters of the different hyphen variants in the *classes element*. Example excerpt from the language-specific XML file:

```xml
<classes>
-&#x2012;&#x2013;&#x2014;&#x2015;
...
</classes>
```

The Unicode characters "figure dash" (U+2012), "en dash" (U+2013), "em dash" (U+2014), and "horizontal bar" (U+2015) included here are given in their XML encoding. They can also be inserted as characters.

<a id="section_gbn_ssp_q3c"></a>

## Automatic translation

You can integrate a translation service with the Serie M/. This allows you to automatically translate document content and user interface elements for the M/TEXT TONIC user editor in M/Workbench and M/TEXT TONIC Content Hub.

<a id="section_hbn_ssp_q3c"></a>

### Prerequisite

To use automatic translation, you must have a valid license from a translation service. Supported options include DeepL or other AI systems supported by the LangChain4j library, such as OpenAI.

The translation service must be connected to the Serie M/. The settings required for the assembly can be found in the manual 'SerieM_Installation'.

<a id="section_ibn_ssp_q3c"></a>

### Additional configuration

For the translations supported by LangChain4j, there is an entry in the M/TEXT configuration file (*Translation Service – LangChain4j Configuration – Translation Prompt*). In this field, you can specify the prompt used for the translation. If you do not make any changes, the default prompt will be used. For more details, see the manual 'MWorkbench'.

<a id="section_jbn_ssp_q3c"></a>

### Usage

In the Template Designer in M/Workbench, text is translated by adding translation elements for each language (context menu: *Insert – Translations*).

Without automatic translation, these translation elements are generated along with the source text. However, the source text is prefixed with *TRANSLATE:*.

Once automatic translation is set up, text can be translated directly as it is inserted into the template. We recommend that automatically translated text be prefixed with "AUTOTRANSLATED:", as is done by default.

You can find examples of use in [Multilingual design of document contents with AI translation service](26-multilingualism.md#section_uhl_ywb_f3c) or in [Design multilingual user guidance with AI translation service](26-multilingualism.md#section_vp5_fsw_23c).

<a id="section_hzt_3s5_41c"></a>

## Semantic text analysis and grammar check

You have the option of having german texts checked grammatically and semantically from the user editor. For this purpose, there is an interface to the company semantics, which specializes in linguistic text analysis. Using this interface, texts from the TONIC user editor and the Content Hub can be sent to semantics for analysis. The results can then be displayed and processed in the user editor. Suggested corrections can be accepted with just one click.

The actual installation and configuration of the solution is not carried out by kwsoft, but is a chargeable service provided by semantics. This chapter shows how the integration of semantic text analysis and grammar checking works in the Serie M/ and what options users have.

**Note.**

The M/TEXT TONIC spell checker function as described in the [Spell check and hyphenation](#section_p3r_db3_dvb).

<a id="section_izt_3s5_41c"></a>

### Prerequisite

The prerequisite for using the semantic text analysis and grammar check tool is the purchase of a corresponding package from semantics. In addition to a basic package, there are also various extensions available that enable more extensive checks. Please contact our sales department for more information.

The language test must be linked to the Serie M/. The settings required for the assembly can be found in the manual 'SerieM_Installation'.

<a id="section_jzt_3s5_41c"></a>

### Configuration

Specify the following entries in the **default.editor.layout.xml** and **default.contenthub.layout.xml**:

Under *Settings – TextAnalysisEnabled* the availability of the text analysis is switched on.

Under *SemanticsTextAnalysis – Scores* various calculation methods (scores) can be integrated to evaluate the text. The first two scores specified here are visible at the top of the editor. All other scores can be viewed by the user by expanding them.

Various language checking engines can be activated or deactivated under *SemanticsTextAnalysis – Engines*. The three possible engines are semantics, LanguageTool and TextLab. If no entry is made, all engines configured at the company semantics are used by default.

**Example.**

<a id="section_kzt_3s5_41c"></a>

### Aspects of text quality and readability

In semantic text analysis, text quality can be mapped using scores such as "CLIX" or "Amstad".

The calculation criteria differ depending on the score used.

<a id="section_lzt_3s5_41c"></a>

### Grammar check

The grammar check is based on the criteria defined in Semantics.

The result is displayed in the TONIC user editor and in the *Language* section of the Content Hub.

A *language* entry is created for every grammatical error found, every suggestion for improvement and every comment, in which the category of the error and a detailed description are visible. The entries are divided into the following categories: Blue: grammatical errors, Orange: text comprehensibility, Red: Corporate Language violation or forbidden terms (blacklist).

In some cases, suggestions for improvement are displayed directly in the entry, which can be incorporated into the text by clicking on them. Entries can also be ignored. They will then no longer be displayed to the user in future.

If a semantics backend engine is used, an icon shows which engine reported the finding.

**Note.**

- The *Ignore entry* button in the TONIC user editor means that the entry is no longer displayed for this user only. In the central whitelist, the administrator can see which entries have been ignored by users in order to adjust the check accordingly if necessary. The whitelist is part of the configuration in semantics.

    In the Content Hub, however, an ignored entry is transferred directly to the central whitelist for all users.
- Spelling errors are corrected via M/TEXT. These are displayed in the editor in curly lines.

[Text Administration chapter index](README.md)
