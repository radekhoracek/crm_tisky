//__Script: //CRM_Tisk/modely/CRM045_96.model; @@CRM_Tisk@modely@CRM045_96.model@@form@0@ContainerPartRef0@Container@BODY@.script
$form

//__Script: //CRM_Tisk/modely/CRM045_96.model; @@CRM_Tisk@modely@CRM045_96.model@@content@1@ContainerPartRef0@Container@BODY@.script
$form.parameters.texty.BODY

//__Script: //CRM_Tisk/modely/CRM045_96.model; @@CRM_Tisk@modely@CRM045_96.model@@form@0@SectionPartRef2@Section0@DocumentPart0@.script
$form

//__Script: //CRM_Tisk/modely/CRM045Zaklad.model; modely@CRM045Zaklad.model@@Data2@Span0@Par0@StaticContainer1@SectionPart0@.script
$form.parameters.WHERE

//__Script: //CRM_Tisk/modely/CRM045Zaklad.model; modely@CRM045Zaklad.model@@Data2@Span0@Par0@StaticContainer2@SectionPart0@.script
$form.parameters.DAT_VYSTAV

//__Script: //CRM_Tisk/modely/CRM045Zaklad.model; modely@CRM045Zaklad.model@@form@0@SectionPartRef4@SectionPart0@.script
$form

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@adresa@SectionPart0@.script
$current.add($current.lines, $form.parameters.CORNAME);
$current.add($current.lines, $form.parameters.CORADDRESS1);
$current.add($current.lines, $form.parameters.CORADDRESS2);

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@ContainerPart0@StaticContainer1@SectionPart0@.visibleIf
$form.header.returned_post.valueOf()

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@ContainerPart0@StaticContainer2@SectionPart0@.visibleIf
$form.parameters.barcode.notEmpty() && $form.header.returned_post.valueOf()

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@ContainerPart0@StaticContainer3@SectionPart0@.visibleIf
false

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@Data4@Span0@Par0@ContainerPart0@StaticContainer3@SectionPart0@.script
$form.parameters.DOC_ID_BARCODE

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@ContainerPart0@StaticContainer4@SectionPart0@.forEach
$adresa.lines

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@Par0@ContainerPart0@StaticContainer4@SectionPart0@0:velky.visibleIf
$adresa.dlouha.valueOf()

//__Script: //CRM_Tisk/modely/Adresa.model; modely@Adresa.model@@Data2@Span0@Par0@ContainerPart0@StaticContainer4@SectionPart0@.script
$line

//__Script: //CRM_Tisk/modely/CRM045_96.model; @@CRM_Tisk@modely@CRM045_96.model@@form@0@SectionPartRef3@Section0@DocumentPart0@.script
$form

//__Script: //CRM_Tisk/modely/IdentifikaceFormulare_v2.model; modely@IdentifikaceFormulare_v2.model@@Data2@Span0@Par0@StaticContainer0@SectionPart0@.script
$form.parameters.OKP_MARK

//__Script: //CRM_Tisk/modely/IdentifikaceFormulare_v2.model; modely@IdentifikaceFormulare_v2.model@@Data2@Span0@Par0@StaticContainer1@SectionPart0@.script
$form.parameters.NEW_LC

//__Script: //CRM_Tisk/modely/IdentifikaceFormulare_v2.model; modely@IdentifikaceFormulare_v2.model@@Data4@Span0@Par0@StaticContainer2@SectionPart0@.script
$form.parameters.KOD_RWE

//__Script: //CRM_Tisk/modely/IdentifikaceFormulare_v2.model; modely@IdentifikaceFormulare_v2.model@@Data4@Span0@Par0@StaticContainer3@SectionPart0@.script
$form.parameters.TEMPL_CODE

//__Script: //CRM_Tisk/modely/IdentifikaceFormulare_v2.model; modely@IdentifikaceFormulare_v2.model@@Data8@Span0@Par0@StaticContainer3@SectionPart0@.script
$form.parameters.TEMPL_VER

//__Script: //CRM_Tisk/modely/IdentifikaceFormulare_v2.model; modely@IdentifikaceFormulare_v2.model@@Data10@Span0@Par0@StaticContainer3@SectionPart0@.script
$form.parameters.TEMPL_PDF
