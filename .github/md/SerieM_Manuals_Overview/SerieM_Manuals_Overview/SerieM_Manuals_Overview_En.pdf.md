Serie M/ 6.26

Overview

Serie M/ Manuals

This manual was released at 01.04.2026

Tip: Take a look at the PDF file "Serie M/ Glossary" to find out more about terms used in the
Serie M/.

Feedback: This manual has been investigated and assembled with the utmost care. If, however,
you should come across any errors, unaccouracies or incompletenesses, we would like you to
inform us (<documentation@kwsoft.de>).

Note: The underlying databases for Serie M/ products should only be changed using official
Serie M/ products. By altering these directly we cannot guarantee that Serie M/ products will
continue to operate correctly. We reserve the right to change the database structure at any time
and without prior notice.

Example

Please note

Background

Note

Data privacy

The symbols used in the manual:

System dependent

Prerequisite

Warning

Cross reference

Example video

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1. List of Serie M/ Guides .......................................................................................................... 1
1.1.  COMMON ................................................................................................................... 1
1.1.1. Serie M/ Glossary ............................................................................................. 1
1.1.2. Serie M/ Installation On-Premise ...................................................................... 1
1.1.3. Serie M/ under Quarkus ................................................................................... 1
1.1.4. Serie M/ Installation in AWS ............................................................................. 1
1.1.5. Serie M/ - Supported Platforms and Versions ................................................... 2
1.1.6. M/USER ADS/LDAP Synchronization ................................................................. 2
1.1.7. Serie M/ Configuration Files ............................................................................. 2
1.1.8. Serie M/ - Tools ................................................................................................ 2
1.1.9. Serie M/ Logging .............................................................................................. 2
1.2.  Concepts ..................................................................................................................... 2
1.2.1. Serie M/ Overview ............................................................................................ 2
1.2.2. Ressource management in Serie M/ ................................................................. 3
1.2.3. Starterframework ............................................................................................. 3
1.2.4.  Single  Sign  On .................................................................................................. 3
1.2.5.  AFP  Viewer ....................................................................................................... 3
1.2.6. Data integration, data enrichment, data manipulation ..................................... 3
1.2.7. Interactive document creation ......................................................................... 3
1.2.8. Release management ....................................................................................... 4
1.2.9. Roles and authorizations .................................................................................. 4
1.2.10. Staging and deployment ................................................................................ 4
1.2.11. Supplement management .............................................................................. 4
1.2.12.  Versioning ...................................................................................................... 4
1.2.13. Exemplary implementation of a workflow with Redmine ................................ 4
1.3.  M/OMS ........................................................................................................................ 5
1.3.1. M/OMS Configuration and Administration of Output Applications .................... 5
1.3.2. M/OMS Java API Programming Guide ............................................................... 5
1.3.3. M/OMS Input X Program Description ............................................................... 5
1.4.  M/OMS  DO .................................................................................................................. 5
1.4.1. M/OMS DO Administration Guide ..................................................................... 5
1.5.  M/TEXT ....................................................................................................................... 5
1.5.1. M/TEXT Compare Server .................................................................................. 6
1.5.2. M/TEXT Classic User Interface .......................................................................... 6
1.5.3. M/TEXT TONIC User Editor ............................................................................... 6
1.5.4. M/TEXT Command Reference ........................................................................... 6
1.5.5. M/TEXT TONIC Text-Administration .................................................................. 6
1.5.6. M/TEXT Classic Text-Administration .................................................................. 6
1.5.7. M/TEXT Interfaces ............................................................................................ 7
1.5.8. M/TEXT Batch Adapter - Technical Documentation ........................................... 7
1.5.9. form.io User Guide .......................................................................................... 7
1.5.10. Content Hub Text editing ............................................................................... 7
1.5.11. Content Hub Installation and Configuration ................................................... 7
1.6.  M/Workbench ............................................................................................................. 7
2. Which manuals are aimed at whom? ..................................................................................... 8
2.1.  Decision  Makers ......................................................................................................... 8
2.2. System Administrators ................................................................................................ 8
2.3. Application Developers ............................................................................................... 8
2.4.  Clerks .......................................................................................................................... 9

Serie M/ Manuals 6.26

iii

1. List of Serie M/ Guides

What manual do I consult in order to create a template? Which reference provides a list of all
available parameters? Where do I find instructions for configuring the server connection?

The following list is designed to help you with answers to these questions and more, by pointing
you towards the manual that contains the information you need.

The contents of each available manual are summarized here.

1.1 COMMON

In this directory you will find overall manuals for the entire Serie M/, i.e. they apply to all Serie M/
products.

1.1.1 Serie M/ Glossary

You can find a list of Serie M/ terms, including definitions, in the glossary. Here you will
find explanations of the technical terms used for each range of products. (Serie M/ Glossary
SerieM_Glossary_En.pdf)

1.1.2 Serie M/ Installation On-Premise

The installation instructions explain assembly and installation of Serie M/ components and
modules, based on the relevant application server and/or databases. This guide contains
FAQs and other useful sections, such as the option of logging certain, user-interactive events.
(Installation Guide SerieM_Installation_En.pdf)

1.1.3 Serie M/ under Quarkus

The Serie M/ can be operated as a Quarkus application. This version is optimized for operation in
containerized environments.

This manual explains the installation and configuration. It is currently still in the final creation
phase.

1.1.4 Serie M/ Installation in AWS

This guide describes how to install the Serie M/ in the cloud using Amazon Web Services (AWS). It
looks in detail at the prerequisites for installation in the cloud and takes a look at the takes a look
at the architecture and functionality, among other things. (Serie M/ in Amazon Web Services (AWS)
MCloud_AWS_En.pdf)

Serie M/ Manuals 6.26

1

List of Serie M/ Guides

1.1.5 Serie M/ - Supported Platforms and Versions

There are a series of system requirements that must be fulfilled in order to run Serie M/
products. This reference book provides a concrete list of the operating systems, application
servers, and databases supported by the Serie M/ Server and Clients. (Supported Platforms and
Versions SerieM_SupportedPlatformsVersions_En.pdf)

1.1.6 M/USER ADS/LDAP Synchronization

This guide describes the M/USER ADS/LDAP synchronization. This synchronization is used to
read user and role information from the Microsoft Active Directory Server (ADS) or from the
Lightweight Directory Access Protocol (LDAP) and then use it to create or update user and role
assignations in M/USER. (M/User ADS/LDAP Synchronisation MUserADSLDAP_En.pdf)

1.1.7 Serie M/ Configuration Files

This reference explains the Serie M/ configuration in the form of ini entries for each individual
product. In addition, it provides a detailed explanation on the Serie M/ logging configuration.
(Serie M/ Configuration Files SerieM_Ini_En.pdf)

1.1.8 Serie M/ - Tools

This guide describes the following tools: Batch Processor, Batch Adapter, Document Unlock and
Delete Tools, Regressions Test Tool, PWCRYPT, Repository Synchronization Tool, and AFP Tool.
(Serie M/ Tools SerieM_Tools_En.pdf)

1.1.9 Serie M/ Logging

This manual describes how to configure and use kwsoft-logging, which is based on Apache
log4j2. (Serie M/ Logging SerieM_Logging_En.pdf)

1.2 Concepts

This directory contains manuals with conceptual information on individual aspects of output
management or the Serie M/. They are also called concept papers.

1.2.1 Serie M/ Overview

This manual offers a summary of the Serie M/ and its components. It explains the structure
and central concepts of the Series, as well describing the technical implementation.
(SerieM_Overview_En.pdf)

Serie M/ Manuals 6.26

2

List of Serie M/ Guides

1.2.2 Ressource management in Serie M/

This manual describes how to handle the entirety of all resources or Workspace in the Serie M/.
It highlights the administration in M/Workbench, the transfer of resources to a version
management system, the repository synchronization, the management of resources in the
Serie M/ resource store as well as the distribution of resources to the clients. It also gives a
brief overview of best practices in building a workspace. (Ressource management in Serie M/
ResourceManagement_En.pdf)

1.2.3 Starterframework

The kwsoft® Starterframework bundles the experience and best practices that our consulting
team has gained in framework development for our customers. It serves as a basis for the
creation of new Serie M/ workspaces. This document explains the central concepts and resources
of the starter framework. (Starterframework_En.pdf)

1.2.4 Single Sign On

This manual describes the Single Sign On authentication method in the context of Serie M/. It is
currently being revised. The manual will be published as soon as it has been updated. (Single Sign
On with Serie M/ SingleSignOn_En.pdf)

1.2.5 AFP Viewer

AFP documents and their resources can be displayed and edited with help from the kwsoft®
AFP Viewer. This Guide describes the use of the AFP Viewer as a standalone application or while
integrated into M/Workbench. (M/View for AFP AFPViewer_En.pdf)

1.2.6 Data integration, data enrichment, data
manipulation

This concept paper describes how the Serie M/ can be integrated into your system
architecture and how data is exchanged between the Serie M/ and other systems.
(Data_Integration_Enrichment_Manipulation_En.pdf)

1.2.7 Interactive document creation

This concept paper describes how to work with the M/TEXT TONIC user editor.
(Interactive_document_creation_En.pdf)

Serie M/ Manuals 6.26

3

List of Serie M/ Guides

1.2.8 Release management

This concept paper describes the release management of the Serie M/ and covers topics such as
the structure of the release number, release times and compatibility as well as error correction
management. (ReleaseManagement_En.pdf)

1.2.9 Roles and authorizations

The user administration with the principle of roles and authorizations enables the central,
database-based administration of user accounts for all product groups in the Serie M/.
This manual describes user administration and authorization control in M/Workbench and
outlines the possibilities with regard to single sign-on and connection to a directory service.
(RolesAuthorisation_En.pdf)

1.2.10 Staging and deployment

This concept paper explains the management of resources and resource deployment in the
context of the Serie M/. (Staging_Enployment_En.pdf)

1.2.11 Supplement management

Supplements can be managed in the M/Workbench design and configuration environment and
attached to documents in both electronic and physical form. This concept paper explains the
basics. (SupplementManagement_En.pdf)

1.2.12 Versioning

In the Serie M/, all resources are stored in a version management system at the time of resource
creation and resource maintenance. This concept paper shows versioning for administrators and
letter managers. (Versioning_En.pdf)

1.2.13 Exemplary implementation of a workflow
with Redmine

The Serie M/ often uses software already in use at the customer to map workflows
in the document creation design process. This manual uses Redmine as an example.
(Workflows_En.pdf)

Serie M/ Manuals 6.26

4

List of Serie M/ Guides

1.3 M/OMS

This directory contains all guides pertaining to the product M/OMS.

1.3.1 M/OMS Configuration and Administration of
Output Applications

This guide describes the M/OMS output application. It covers the following topics: configuration,
splitter and stack extensions, printing. In addition, it deals with confidential documents, user
information and process management, the Cockpit administration console, the command line
tool momscmd, and integration in closed-loop scenarios. (Configuring and Administrating of M/
OMS MOMS_Administration_En.pdf)

1.3.2 M/OMS Java API Programming Guide

The M/OMS API can be addressed from internal Java programs. The Programming Guide explains
the API from an application perspective. (M/OMS Java API MOMS_Java_API_En.pdf)

1.3.3 M/OMS Input X Program Description

Input X is an M/OMS component that allows a variety of print formats to be processed
with M/OMS. This guide describes how to configure and use the program. (M/OMS Input X
MOMS_Input_X_En.pdf)

1.4 M/OMS DO

This directory contains all manuals pertaining to the product M/OMS DO.

1.4.1 M/OMS DO Administration Guide

M/OMS Dispatch Optimizer is an supplementary M/OMS feature. M/OMS DO serves to optimize
shipping and postage costs; it also carries out IT franking. The Administration Guide explains
how to use it in conjunction with M/OMS. (MOMS_DO Administration_De.pdf, only available in
german)

1.5 M/TEXT

This directory contains all manuals pertaining to the products M/TEXT Classic and M/TEXT TONIC.

Serie M/ Manuals 6.26

5

List of Serie M/ Guides

1.5.1 M/TEXT Compare Server

This guide describes how to compare documents with previously selected reference documents.
This can help, for example, to ensure that the appearance of the document produced by a text
application has not changed due to additional developments or updates to the product. (M/TEXT
Compare Server MTextCompareServer_En.pdf)

1.5.2 M/TEXT Classic User Interface

This guide describes the Editor used by end users. It covers editing and formatting text in the
Editor, as well as working with models and favorites. (M/TEXT User Interface MTextEditor_En.pdf)

1.5.3 M/TEXT TONIC User Editor

This manual describes the TONIC editor for end users. Topics are editing and formatting
text in the editor, as well as working with models and favorites. (M/TEXT TONIC User Editor
MTextTonicEditor_En.pdf)

1.5.4 M/TEXT Command Reference

The command reference explains the commands available to M/TEXT users, as well as how
to use them to work with M/OMS. It describes, in particular, the commands .GRF for forms
and .IMG for model dialogs. The reference also deals with commands for creating barcodes,
M/TEXT Classic procedure commands, and M/TEXT Classic variables. (M/TEXT Classic Commands
MTextCommands_En.pdf)

1.5.5 M/TEXT TONIC Text-Administration

The content of this user manual provides an overview of the concept as well as the mode
of operation of M/TEXT TONIC. Furthermore, practical examples can be used to get to know
the product in more detail. Furthermore, the chapter "Reference" gives an overview of the
properties and style properties of the TONIC DOM elements. (M/TEXT TONIC - Text administration
MTextTonicTextAdmin_En.pdf)

1.5.6 M/TEXT Classic Text-Administration

This user manual gives an overview of the concept as well as the functioning of M/TEXT Classic.
(M/TEXT Classic - Text administration MTextClassicTextAdmin_En.pdf)

Serie M/ Manuals 6.26

6

List of Serie M/ Guides

1.5.7 M/TEXT Interfaces

This guide provides explanations for the following M/TEXT interfaces and features: Java API,
JavaScript API, Editor Attachment API, M/TEXT Integration Adapter, integration in SAP, JAAS based
Single Sign-On, Daemon Client, and Offline Client. In addition, the guide describes data mapping,
printer-specific metadata, and how to call Java classes. (M/TEXT Interfaces MTextInterfaces_En.pdf)

1.5.8 M/TEXT Batch Adapter - Technical
Documentation

This document provides detailed information such as an overview of the main artifacts, the
architecture of the Batch Adapter, installation, configuration, setup under Kafka and logging.
(Technical Documentation - M/TEXT Batch Adapter BatchAdapter_TechDoc_En.pdf)

1.5.9 form.io User Guide

For the creation of complex forms form.io has been integrated into M/TEXT TONIC. This
user manual shows the most important elements and contains some examples. (form.io
Form_io_En.pdf)

1.5.10 Content Hub Text editing

This manual describes how to use the Serie M/ editing system, M/TEXT TONIC Content
Hub. Content Hub enables the creation and modification of M/TEXT TONIC templates and
modules as part of the technical editing process. ('M/TEXT TONIC Content Hub - Text editing'
MTextContentHubTextEditing_En.pdf)

1.5.11 Content Hub Installation and Configuration

M/TEXT TONIC Content Hub is the editorial system of the Serie M/. It enables the creation and
modification of M/TEXT TONIC templates and modules as part of the technical editing process.
This manual describes the installation and configuration. ('M/TEXT TONIC Content Hub - Installation
and Configuration' MTextContentHubConfig_En.pdf)

1.6 M/Workbench

This manual describes the administration and configuration of the Serie M/ with M/Workbench.
Central topics are the user administration M/USER, the M/TEXT configuration file, and general
settings for operating the Serie M/. (M/Workbench for M/TEXT - Administration and Configuration
MWorkbench_En.pdf)

Serie M/ Manuals 6.26

7

2. Which manuals are aimed at
whom?

The manuals of Serie M/ are aimed at different target groups.

2.1 Decision Makers

1.

Common

• Serie M/ - Supported Platforms and Versions (SerieM_SupportedPlatformsVersions_En.pdf)

• Serie M/ - Overview  (SerieM_Overview_En.pdf)

2.2 System Administrators

1.

Common

• Serie M/ - Installation Guide On-Premises (SerieM_Installation_En.pdf)

• Serie M/ in Amazon Web Services (AWS) (MCloud_AWS_En.pdf)

• Ressource management in Serie M/ (RessourceManagement_En.pdf)

• Serie M/ - Supported Platforms and Versions (SerieM_SupportedPlatformsVersions_En.pdf)

• Serie M/ Tools (SerieM_Tools_En.pdf)

• Serie M/ - Overview  (SerieM_Overview_En.pdf)

• Single Sign On with Serie M/ (SingleSignOn_De.pdf)

• Serie M/ Logging (SerieM_Logging_En.pdf)

2. M/TEXT

• M/TEXT TONIC - Text administration (MTextTonicTextAdmin_En.pdf)

• M/TEXT Classic - Text administration (MTextClassicTextAdmin_En.pdf)

• M/TEXT Interfaces (MTextInterfaces_En.pdf)

• M/TEXT TONIC Content Hub - Installation and Configuration

(MTextContentHubConfig_En.pdf)

• Technical Documentation - M/TEXT Batch Adapter (BatchAdapter_TechDoc_En.pdf)

2.3 Application Developers

1.

Common

Serie M/ Manuals 6.26

8

Which manuals are aimed at whom?

• Serie M/ - Serie M/ Configuration Files (SerieM_Ini_En.pdf)

• Serie M/ Glossary (SerieM_Glossary_En.pdf)

• M/User ADS/LDAP Synchronisation (MUserADSLDAP_En.pdf)

• Serie M/ Tools (SerieM_Tools_En.pdf)

• Serie M/ - Overview  (SerieM_Overview_En.pdf)

2. M/TEXT

• M/TEXT TONIC - Text administration (MTextTonicTextAdmin_En.pdf)

• M/TEXT Classic - Text administration (MTextClassicTextAdmin_En.pdf)

• M/TEXT Classic Commands (MTextCommands_En.pdf)

• M/TEXT Interfaces (MTextInterfaces_En.pdf)

• form.io User Guide (Form_io_En.pdf)

• M/TEXT TONIC Content Hub - Text editing (MTextContentHubTextEditing_En.pdf)

• The Serie M/ Starterframework  (Starterframework_En.pdf)

3. M/OMS

• Configuring and Administrating of M/OMS (MOMS_Administration_En.pdf)

• M/OMS Java API (MOMS_Java_API_En.pdf)

• M/OMS Input X (MOMS_Input_X_En.pdf)

4. M/Workbench

• M/Workbench for M/TEXT - Administration and Configuration (MWorkbench_En.pdf)

5.

AFP-Viewer

• M/View for AFP (AFPViewer_En.pdf)

2.4 Clerks

1.

Common

• Serie M/ Glossary (SerieM_Glossary_En.pdf)

2. M/TEXT

• M/TEXT TONIC User Editor (MTextTonicEditor_En)

• M/TEXT User Interface (MTextEditor_En.pdf)

3. M/OMS

• Configuring and Administrating of M/OMS (MOMS_Administration_En.pdf)

Serie M/ Manuals 6.26

9

