Serie M/ 6.26

Concept documentation

Versioning

This manual was released at 01.04.2026

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1.  Introduction ........................................................................................................................... 1
2. Versioning for administrators and letter managers ................................................................ 2
2.1. The resource development process ............................................................................ 2
2.2. Version control in M/Workbench ................................................................................. 2
2.2.1. Version comparison for text models and templates ......................................... 4
2.2.2. Version overview and history ........................................................................... 5
2.3. Version control in technical editing ............................................................................. 6
3.  Conclusion ............................................................................................................................. 7

Versioning 6.26

iii

1. Introduction

In Serie M/, all resources (templates, models, enclosures, graphics, fonts, etc.) are stored in
a version control system (VCS) at the time of resource creation and resource maintenance
(development process). Serie M/ is connected to the VCS via standard connectors and is
therefore completely independent of the specific VCS. The version control functionality (creating
a new version, version history and version comparison, comments, etc.) is integrated into
M/Workbench by using the Eclipse connectors and plugins. The versioning of resources is
achieved via the VCS and its standard functions. In the runtime system (integration, test, pre-
production, production environment), the resources are versioned in the underlying database.

A distinction must be made between the versioning of templates in template development and
the versioning of document instances in the runtime environment. This Concept Paper deals with
the versioning of templates in template development.

Versioning 6.26

1

2. Versioning for administrators and
letter managers

2.1 The resource development process

The development of document resources is similar in process to the development of program
source code. There are one or more text administrators who work on the resources, test them
and then commit them to a consistent state. The deployment procedure for such processes is
also roughly the same as for program source code.

In addition, text administrators edit and test a certain related set of resources in their local
workspace (organizationally delimited if necessary). Several independent changes can be made
at the same time. When the work is completed, the changes to the resources are transferred
(checked in) to a version control system (VCS) such as Git or SVN.

In this way, there is always a consistent state of all resources in the VCS, as the collaboration of
different developers is synchronized via the VCS.

When using a VCS, the usual tools and working methods used in development can be applied,
including the merging of resources, but especially the use of branches - both for the overlapping
development of different features and for mapping independent development strands (e.g.
development, testing, production).

2.2 Version control in M/Workbench

All resources (system configurations, templates, models, graphics, etc.) are accessed via the
M/Workbench administration and configuration environment implemented in Eclipse. The
versioning of these resources is based on a version management system (usually already in
use at the customer). Version management systems (e.g. Subversion, GIT, Dimensions) can be
integrated into this environment via corresponding Eclipse plug-ins. This means that all the
functions of the version management system are available, be it the change history, comparing
different versions, undoing changes, etc.

The functionality is seamlessly integrated into the M/Workbench design and configuration
environment via the version management system's Eclipse plug-in.

Versioning 6.26

2

Versioning for administrators and letter managers

Figure 2.1. Integration of version control into the M/Workbench design and configuration environment
(here using the example of the Subversion version control system)

Versioning 6.26

3

Versioning for administrators and letter managers

Figure 2.2. Context menu range of functions in the M/Workbench (using the example of Subversion
version control)

2.2.1 Version comparison for text models and
templates

The resources managed with M/Workbench are mostly text and XML files and can therefore be
compared with each other via the version comparison of the version management system used.
This means that text models, logic modules, templates, enclosures, forms, etc. can be easily
displayed using the version management system's difference display.

Versioning 6.26

4

Versioning for administrators and letter managers

Figure 2.3. M/Workbench with version overview and history (right) and the option to compare versions
(here using the Subversion version control system as an example)

2.2.2 Version overview and history

As a rule, the functional scope of version management systems includes a version overview or
version history. This allows each version to be called up and displayed individually.

Figure 2.4. M/Workbench with version overview / version history (right) and other functions (here using
the example of Subversion version control)

Versioning 6.26

5

Versioning for administrators and letter managers

2.3 Version control in technical editing

Resources that are edited in the technical editing process with M/TEXT TONIC Content Hub are
subject to the same deployment processes and versioning as those of the technical editing
process in M/Workbench. To ensure that the resources changed in the technical editing process
can be edited using the existing processes and procedures, resource maintenance in the editing
system M/TEXT TONICContent Hub is also based on the version management system on which
M/Workbench is also based.

To access the Serie M/ project structure and the resources it contains, users of M/TEXT TONIC
Content Hub select a branch in a Git repository. This repository must be made available
via a Git hosting solution. When changes are published, Content Hub writes the changed
resources directly back to the Git branch from which they were read. From there, the changed
resources are transferred to the resource store of the Serie M/ database via the regular resource
deployment processes (repository synchronization) and create a new version of the original
resource.

Commits from the Content Hub are merged and managed in M/Workbench by the technical
editorial team.

Versioning 6.26

6

3. Conclusion

In Serie M/, your chosen version control system (VCS) is connected to the M/Workbench design
and configuration environment via standard Eclipse connectors and plug-ins. This means that
its range of functions is adopted. The M/Workbench remains completely independent of the
specific VCS. The exact procedure for using the individual functions is therefore determined by
the version management system used.

Staging and deployment are also mapped via the functionality in the VCS.

You can find more information on this in the "Staging and deployment" manual.

Versioning 6.26

7

