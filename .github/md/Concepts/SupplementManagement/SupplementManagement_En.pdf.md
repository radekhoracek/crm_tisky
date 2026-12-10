Serie M/ 6.26

Concept documentation

Supplement management

This manual was released at 01.04.2026

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1.  Introduction ........................................................................................................................... 1
2. Control of supplements ......................................................................................................... 2
2.1. As part of the document creation process .................................................................. 2
2.2. As part of output management .................................................................................. 2
2.2.1. Postage-dependent control of optional and mandatory supplements ............... 3
2.2.2. Feeding supplements into different output channels ....................................... 3
2.2.3. Supplements stored in the system ................................................................... 3
2.2.4. Externally stored supplements ......................................................................... 3
3. Rule definition for supplements ............................................................................................ 4
3.1. Validity periods for supplements ................................................................................ 4
4. Management of supplements ................................................................................................ 5
5.  Conclusion ............................................................................................................................. 7

Supplement management 6.26

iii

1. Introduction

Supplements can be managed in the M/Workbench design and configuration environment and
attached to documents in both electronic and physical form.

A distinction is made between:

• Management and selection of supplements as part of document creation in M/TEXT

• Management and control of supplements in the postage and consignment optimization of

M/OMS / M/OMS DO

The electronically attached supplements are rendered with the document in the required output
format, e.g. to be printed or sent digitally. Depending on the output format, output channel and
your existing infrastructure, the electronic supplements are embedded in the original format or
vectorized and inserted into the output format.

For example, newer versions of the AFP output format support the native embedding of PDF
documents in the AFP data stream. Our renderers support this feature, which should only be
used if the AFP infrastructure you are using also supports this feature. Other output formats may
not support such functions.

Supplement management 6.26

1

2. Control of supplements

2.1 As part of the document creation
process

Supplements can be assigned manually or rule-based during document creation in M/TEXT,
depending on the communication channels used. The distinction between physical (offset)
supplements and electronic (PrintOnDemand) supplements comes into play if the supplement is
assigned to a communication channel (e-mail, print, etc.) and is to be output in a specific queue
(a specific M/OMS stack) or routed to it.

Figure 2.1. End user editor

The screenshot shows the manual selection of supplements as part of document creation with
WYSIWYG preview of the overall document

2.2 As part of output management

The feeding of physical supplements via corresponding markings (barcode, OMR, data matrix) is
usually carried out in the document-processing M/OMS stacks. The inserts are fed through the

Supplement management 6.26

2

Control of supplements

inserting line. The inserting line control (OMR marking, barcode, data matrix) is used to specify
whether an supplement for the document in question is to be fed from an supplement tray.

Electronic supplements can also be added to the final document in M/OMS, in which case the
supplement in the M/OMS stack is imported into the original document.

2.2.1 Postage-dependent control of optional and
mandatory supplements

For postage-dependent optional (physical and electronic) supplements, delivery via M/OMS is
mandatory, as it is only during rule-based queue/stack processing that it can be determined
whether individual documents from different specialist processes are intended for one recipient
and should therefore be bundled. Accordingly, the postage can only be calculated at this point
and an optional supplement can be added depending on the postage.

Mandatory supplements can be included in the document during document creation or as part
of output control with M/OMS and processed by M/OMS without any further processing steps.

2.2.2 Feeding supplements into different output
channels

The simultaneous processing of documents on different output channels requires differentiated
handling of supplements, as supplements are not available or should not be used in the same
way on all channels. For example, a physical supplement (e.g. a standard form to be filled out by
the customer) can be added to a document to be printed, the e-mail dispatch should take place
with the digital supplement, but no supplement should be assigned to the archive copy, only a
note that the standard supplement has been sent.

2.2.3 Supplements stored in the system

The system can treat supplements as its own resources (document templates, models) and save
and manage them in the workspace and synchronize them on the Serie M/ server.

2.2.4 Externally stored supplements

The system can access supplements that are stored externally, e.g. in a central file system. The
files (such as PDF files) are added to the document as part of the document creation process with
M/TEXT and/or when controlling the output channels with M/OMS.

Supplement management 6.26

3

3. Rule definition for supplements

Models that control supplements can contain rule definitions (e.g. in the form of metadata). All
data available in the document (metadata, transferred data from the business application, etc.)
can be included in the rule interpretation so that supplements are inserted depending on the
(meta) data available in the document.

The checking logic can be defined in central models for all document templates or individually
for individual document templates. It can also be combined with the checking of promotion-
related supplements so that, for example, different (profile-related) supplements are supported
within a promotion period.

3.1 Validity periods for supplements

Supplements can be assigned a validity period via metadata. Depending on this period, the
supplements are then pulled by the system or not.

The user can prevent supplements with a validity period from being added - provided this is
intended and the user has the appropriate permission.

Supplement management 6.26

4

4. Management of supplements

The supplement administrator (e.g. located in IT or in the specialist department) designs,
imports, manages and changes the supplements in the areas of the M/Workbench design and
administration environment that have been released for him or her.

Import functions are available for existing supplements (e.g. general terms and conditions as
PDF) and new supplements can be created and edited in a WYSIWYG view.

Figure 4.1. Creating a new supplement "Family insurance"

Figure 4.2. Creating a new supplement (fillable form) "Application for household help"

Supplements can be assigned to document templates using metadata. These are administered
on the document templates by assigning the selectable supplements to the document template:

Supplement management 6.26

5

Management of supplements

Figure 4.3. Metadata view of a document template - Assignment of selectable supplements

Supplement management 6.26

6

5. Conclusion

The management and control of your supplements can be fully taken over in M/Workbench. A
distinction is made here as to whether the control is carried out in document creation in M/TEXT
or in output management in M/OMS.

Various development and design tools are available for the creation and management of
supplements, which the supplement administrator can either import or develop, design and
add metadata to. The digital and/or physical supplements are then controlled either document-
dependently or via the stack definition for output management.

Defined check logic can be used to control when an supplement should be attached to a
document and in which output target it should be included, depending on postage optimization,
output channel, whether it is a physically deposited or externally added supplement.

Supplement management 6.26

7

