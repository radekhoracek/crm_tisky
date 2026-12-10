Serie M/ 6.26
Concept documentation
Resource Management in the
Serie M/
This manual was released at 10.04.2026

Tip: Take a look at the PDF file "Serie M/ Glossary" to find out more about terms used in the
Serie M/.
Feedback: This manual has been investigated and assembled with the utmost care. If, however,
you should come across any errors, unaccouracies or incompletenesses, we would like you to
inform us (<documentation@kwsoft.de>).
Note: The underlying databases for Serie M/ products should only be changed using official
Serie M/ products. By altering these directly we cannot guarantee that Serie M/ products will
continue to operate correctly. We reserve the right to change the database structure at any time
and without prior notice.
The symbols used in the manual:
Example System dependent
Please note Prerequisite
Background Warning
Note Cross reference
Data privacy Example video
Copyright © 2026 kühn & weyh Software GmbH
Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents
1. The workspace in its various representations ........................................................................ 1
1.1. The workspace in M/Workbench ................................................................................. 1
1.1.1. The .metadata directory ................................................................................... 2
1.2. Connection to a version control system ...................................................................... 2
1.3. Repository synchronization ......................................................................................... 4
1.3.1. Triggering repository synchronization via M/Workbench .................................. 5
1.3.2. The repository synchronization script............................................................... 7
1.3.3. The Server Info view ...................................................................................... 10
1.3.4. Excluding Resources from Synchronization (Ignore Patterns) .......................... 10
1.4. Resource management in the M/TEXT resource store ............................................... 13
1.4.1. Resource versions and resource activation ..................................................... 14
1.4.2. The folder view for folders, projects and favorites .......................................... 15
1.4.3. Manage favorites ........................................................................................... 16
1.4.4. List of documents in M/TEXT Editor ............................................................... 18
1.4.5. List of resources in the selected project folder ............................................... 21
1.4.6. Permissions for M/TEXT Editor folders ........................................................... 21
1.5. Resources for the client ............................................................................................ 22
1.6. Updating the M/TEXT Server in-memory resource cache ........................................... 23
2. Projects and resource references ......................................................................................... 24
2.1. M/TEXT projects ........................................................................................................ 24
2.1.1. Configuration project ..................................................................................... 24
2.1.2. Application and library project ....................................................................... 25
2.1.3. Project components ....................................................................................... 25
2.2. Referencing, inheritance of resources and search order ............................................ 27
2.2.1. Inheritance of resources, project references ................................................... 27
2.2.2. Addressing variants, resource paths ............................................................... 27
2.2.3. Resolving resource references and search order ............................................ 28
2.2.4. Fragment projects .......................................................................................... 31
3. Conception of a workspace................................................................................................. 35
3.1. Planning the text application .................................................................................... 35
3.2. Planning and structure of the projects ...................................................................... 36
3.2.1. The Configuration project ............................................................................... 36
3.2.2. Projects of the text application ....................................................................... 37
3.3. Recommendations on Organization and Staging ....................................................... 38
Resource Management in the Serie M/ 6.26 iii

1. The workspace in its various
representations
The workspace encompasses the totality of all resources edited by the text administrator/editor
for a specific state. It is important to consider the resource state as a whole, since the individual
resources/files build on each other and changes therefore often have an effect in different
resources, such as changing a name in a data model node that is referenced from different
templates.
The workspace represents the resource state on the computer of a text administrator/editor.
1
The workspace is imported into a VCS and synchronized into the Serie M/ resource store. The
resource store in the Serie M/ server then in turn serves as the basis for document creation at
runtime in the clients, interactively or programmatically.
Although, depending on the context, the term workspace often also means the specific place (i.e.,
directory) where the resources are located, in the Serie M/ context it refers to the entirety of the
directory contents, i.e., the self-consistent state of all resources.
1.1 The workspace in M/Workbench
All resources (files) necessary for document creation in the runtime environment (production)
are processed and managed in M/Workbench. Resources are e.g. templates, layouts, models,
data models, graphics, fonts, documents, forms, configuration files, etc. The resources are
organized in a structure that is built as a file system. The top level of this file system is called
Workspace.
Not included in the workspace are runtime artifacts and configurations such as the
EAR file deployed in the Serie M/ application server and the Serie M/ ini files that reside
directly in the file system on the server and client computers.
Located directly in the workspace directory are the projects. These form the toplevel containers/
folders in which the resources are located, usually grouped again in further directories. Typical
projects are e.g. the Configuration project, which contains all global configurations of the Serie M/
system, various Common projects with overlapping resources of the text application as well as
projects, which contain the more specialized resources. The term project was borrowed from the
Eclipse framework on which M/Workbench is based.
Project folders have a special position compared to the subordinate containers. They are
administrative unit in Serie M/ Server (keyword activation packages) and in M/Workbench and
carry additional administrative properties. For structuring and redundancy avoidance project
dependencies are defined between projects.
1version control system
Resource Management in the Serie M/ 6.26 1

The workspace in its various representations
Below projects arbitrarily nested folder substructures can be formed.
Normally the workspace is versioned by a version control system (VCS).
The term workspace is also used in other areas, such as VCS, to refer to the directory
in which work is performed. Strictly speaking, one would have to distinguish between
the Serie M/ Workspace (the working directory of M/Workbench) and the Workspace
of the VCS. However, since the Serie M/ Workspace is usually checked into the VCS
more or less unchanged, the two workspaces are congruent, so we usually do not
make this distinction. However, there are also cases where the part checked in to the
VCS deliberately differs from the later Serie M/ Workspace: In large organizations, for
example, the Serie M/ Workspace is sometimes composed of different fragments that
are located in different places in the VCS. This can be useful to map special access
permissions to individual projects.
In the typical use case, the terms workspace and workspace are used synonymously in
the M/workbench context.
Several workspaces can exist in parallel, whereby exactly one workspace is always loaded per
M/Workbench instance. The workspace is selected when M/Workbench is started and it is
necessary to explicitly switch between workspaces if required.
1.1.1 The .metadata directory
Usually there is a .metadata directory in the workspace directory on the text administrator's
computer. This directory is automatically created and managed by M/Workbench (or by the
underlying Eclipse framework) and contains settings from M/Workbench itself. This directory is
not checked into the VCS but is maintained separately for each new workspace directory on the
local machine.
The following information is stored in the .metadata directory of the workspace:
• Configuration of the Eclipse platform as well as installed plugins.
• Imported/mounted development projects
• Server configurations
• Opened files
• Run Assistant settings
1.2 Connection to a version control system
Usually, a version control system(VCS) is connected during the development and maintenance of
text applications. The Serie M/ can be operated with any VCS, usually git is used. There is also the
possibility to work without VCS; in this case the repository synchronization (see below) can be set
up directly on the local workspace of M/Workbench.
For version control, M/Workbench uses the built-in team providers known from the Eclipse
system, which are offered for various version control systems (VCS). Depending on the VCS used,
different version control commands are available, which are subordinated in the Team submenu
in the context menu.
Resource Management in the Serie M/ 6.26 2

The workspace in its various representations
External tools such as TortoiseGit or Git Extensions can also be used. When doing so,
make sure that you set M/Workbench to automatically reload external changes in the
editors(Window/User Preferences – General/Workspace/Automatically Refresh).
Resource editing with M/Workbench follows the usual software editing workflow with the Eclipse
IDE. Resources are created, edited, tested, and checked into the VCS in M/Workbench. This is
done until a resource state is reached that is consistent across all resources in the workspace.
Once a consistent resource state exists in the VCS, it can be synchronized with the Serie M/
server.
The VCS supports resource development itself, but is also involved in the staging process to
transport resource states between stages.
Typically, when changes are made, resources go through several stages such as
development, test systems, quality assurance, and production. We refer to these as
stages. A stage is an overall system consisting of the business system into which the
Serie M/ is integrated, its hardware, clients, its connected edge systems and software
states. A production stage is the production system that ultimately generates and
manages the documents.
Depending upon enterprise 1-n Stages for testing are switched upstream, which serve
for the integration of different parallel developments as well as for the final acceptance
by the specialized department. These upstream stages simulate the production system.
Simple resource development process with three stages
Usually, there is at least one branch per stage in the VCS, which represents the respective
resource state of the stage.
The development workspace is synchronized with the development branch in the VCS via VCS
commands(commit, push, ...). The transport of the resource states in the VCS between the stages
is regulated organizationally in the company.
Resource Management in the Serie M/ 6.26 3

The workspace in its various representations
1.3 Repository synchronization
Repository synchronization is a process performed by the Serie M/ server to load a new resource
state (workspace) into the Serie M/ resource store. Here, we use the term "repository" to refer
to the source from which the workspace originates - this can be a branch in the version control
system (in the production system), for example, or a local workspace directly from M/Workbench
(on a development computer, for example). The process is script-driven so that it can be adapted
to the circumstances in the company.
The repository synchronization is technically divided into three steps:
1. Triggering via M/Workbench, synchronization tool or M/TEXT Activation Java API on a client.
The Activation Java API can also be called via a REST API.
2. Updating the synchronization workspace directory with the current resources (e.g. checkout
from a VCS) on the server
3. Matching the Serie M/ resource store with the files in the synchronization workspace
directory.
The term activation refers to the internal procedure used by the Serie M/ server
to update its resource store with new data. Normally, the user no longer (or only
rarely) comes into direct contact with the term, as it is usually referred to as repository
synchronization. In earlier Serie M/ versions, activation still had to be performed
®
manually, which is why it is still used intermittently in kwsoft 's linguistic usage. In
new Serie M/ installations from version 6.14 onwards, repository synchronization also
no longer generates activation packages internally by default, but performs resource
activation directly without the help of technical activation packages.
The old procedure of creating activation packages can be reactivated by setting
a flag in the database. To do this, a positive value must be set in the table
MXCSSERVERINFO, column SIUSEACTIVATIONPACKAGES.
Resource Management in the Serie M/ 6.26 4

The workspace in its various representations
Repository synchronization is possible in two variants:
1. synchronous: Here, the system waits until the synchronization process is complete. You
receive the result of the synchronization after the process has been completed. An example
of synchronous activation is M/Workbench.
2. Asynchronous: In this case, the response is immediate. The actual synchronization takes
place in the background on the server - decoupled from the actual call. Asynchronous
repository synchronization can be implemented using the M/TEXT API. (Further information
can be found in the assembled API documentation or on kwconnect).
The triggering of the actual VCS update is part of the overall process and is controlled by a
server-side ANT script that can be adapted to the circumstances in the company. This ANT script
is created via a template when the Serie M/ system is installed and, if necessary, customized to
perform environment-dependent actions to prepare the synchronization workspace directory
for resource synchronization. It usually checks out one branch from a VCS. However, in complex
environments, it can also copy multiple workspace fragments from different branches together
or perform other actions to make the server workspace available in a directory. When the script
has run through without error, control is passed back to the Serie M/ server, which then matches
its internal resource store against the contents of that directory and automatically applies
changes.
1.3.1 Triggering repository synchronization via
M/Workbench
To trigger repository synchronization from M/Workbench, proceed as follows.
Before synchronization, make sure that the repository to be synchronized (the local
directory or the branch of the VCS to be synchronized) contains a consistent resource
state. To do this, use the validations in M/Workbench and check in any open changes to
the VCS.
1. In M/Workbench, switch to the M/TEXT Server perspective.
2. Use the context menu in the server view to connect M/Workbench to the M/TEXT server with
which the resource status is to be synchronized. A server connection must be configured
for this.
3. In the context menu of the connected server, select the Synchronize repository... option.
Resource Management in the Serie M/ 6.26 5

The workspace in its various representations
4. In the dialog that appears, enter the URL of the git or SVN repository to be synchronized
with as "Repository". This parameter will be passed through to the repository
synchronization script. In our default scripts, we use the parameter to pass it to the VCS
client on the server side, but depending on the configuration of the synchronization script,
the parameter may have a different meaning in the specific installation.
The following options are available:
Option Explanation
Display results Opens a dialog after synchronization that displays all resources
whose content has been changed since the last synchronization.
The changed resources are displayed grouped by project.
Test run only Suppresses the change of the resource memory.
This can be used to simulate synchronization. Together with
the DISPLAY RESULTS option, the changes can be determined in
advance for testing purposes.
Mirror project Deletes projects that no longer exist in the repository or source
deletions directory also in the resource store. By default, projects that no
longer exist in the repository or source directory are not deleted in
the resource store.
Deleting resource Cleaning up the database. This option deletes outdated, historized
versions with expired versions of resources from the Serie M/ resource store. Historicized
validity. versions are all those versions for which newer/more current
versions exist in the resource store.
Only resources whose validity had already expired at the specified
time are deleted. This ensures that all resource references with a
time reference back to this date can be resolved.
The deletion of the historized resource statuses cannot be
reversed.
See also Section 1.4.1, “Resource versions and resource
activation”.
Documents in a connected M/OMS can reference
historized resources.
For example, images are not embedded directly in the
MFD resource of the split document, but are drawn from
Resource Management in the Serie M/ 6.26 6

The workspace in its various representations
Option Explanation
the Serie M/ resource store, at the validity time of the
MFD formatting. Thus, if after the formatting time such
a resource is overwritten by a newer resource version in
the Serie M/ resource store, the M/OMS split document
references the older resource version active at the
formatting time.
The system does not perform an internal check to
see if resources to be deleted are still referenced by
documents in M/OMS.
When deleting, make sure to set the time span of retained
resource versions accordingly.
5. Confirm with OK
The repository synchronization in the server is performed.
Usually the process takes only a few seconds - this depends on the size of the workspace and the
changes to be synchronized.
If you selected Display results, a dialog box with changed resources will be displayed afterwards.
1.3.2 The repository synchronization script
The repository synchronization script has the task of making the workspace available to the
server in a server-side directory. The Serie M/ server starts the ANT script if the repository
synchronization was triggered via M/Workbench or via the API. After (error-free) execution, the
server expects a Serie M/ workspace in the directory passed to the script in the ${workspaceDir}
variable.
The script is used to make the deployment of the workspace as flexible as possible for the
company. In principle, there are no limits to the script. However, we recommend that you use the
supplied templates as a guide:
• The templates for Git and SVN synchronization check out the workspace from a branch in the
VCS.
• The local repository synchronization copies the workspace from a directory located on the
same machine of the Serie M/ server, this is intended for development machines with local
Serie M/ server installation.
The text entered as the repository in M/Workbench or via the API is passed to the repository
synchronization script as variable ${repositoryUrl}. The synchronization script must be adapted
to the circumstances (processes, VCS repository structure, ...) of the company and uses the
passed content of this variable e.g. to check out the branch with the same name from the VCS.
Please note that the repository synchronization script is executed on the Serie M/
server. So when the ${repositoryUrl} in the script is interpreted as a local file path, it is
done from the view of the Serie M/ server. So a "localhost" is the server machine, not
the machine running M/Workbench.
In our example Localsynchronization script, we assume that the Serie M/ server is
running on the developer machine itself for testing. So the workspace directory passed
is interpreted on the server side, but since the server is running on the development
machine, you can use it to reference the local M/Workbench workspace and thus avoid
going through the version control system for testing.
Resource Management in the Serie M/ 6.26 7

The workspace in its various representations
Instead of a branch name, the synchronization script can also be structured in such
a way that it receives the synchronization source via the name of a tag or another
logical designation. The specific procedure should be agreed upon between the user
of M/Workbench and the administrator of the synchronization process on the Serie M/
server.
Many companies divide their workspace between different VCS branches, e.g. to
separate framework and specialist projects. During repository synchronization, the
fragments are reassembled for the Serie M/ Server. This task is performed by the
synchronization script. There are two recommended alternative procedures for this:
• The synchronization script checks out the different workspace fragments
into different temporary directories and then copies them together into the
${workspaceDir}.
• Alternatively, you can specify a comma-separated list of repository URLs in the
Repositoryparameter in M/Workbench, ActivationAPI, and in the Repository
Synchronization Tool command line. The server separates the passed value at
the commas and runs the repository synchronization script with each of the URLs
separately, passing the URL as ${repositoryURL}.
1.3.2.1 Multiple parameters for the repository synchronization
script
If you want to parameterize the repository synchronization so that the user can pass more
parameters than just the repository URL, use variables prefixed with custom in the repository
synchronization script, for example, ${custom.Branch}. The Serie M/ server parses the script for
variables with this structure and presents parameters with the same name in the repository
synchronization dialog in M/Workbench or in Java API and Repository Synchronization Tool.
In the following example script, the property branch is assigned the value of the
${custom.Branch} variable.
<project
name="SerieM" default="git-update"
xmlns:artifact="antlib:org.apache.maven.artifact.ant"
xmlns:rsel=
"antlib:org.apache.tools.ant.types.resources.selectors">
<property
name="gitExecutable"
value="c:/Program Files (x86)/Git/bin/git.exe"/>
<!-- Default workdir -->
<property name="workspaceDir"
value="${basedir}/workspace"/>
<!-- Branch to be synchronized -->
<property name="branch" value="${custom.Branch}"/>
<macrodef name="git">
<attribute name="command"/>
<attribute name="dir" default="."/>
<attribute default="false" name="failonerror"/>
<element name="args" optional="true"/>
<sequential>
<echo message="git @{command}"/>
<exec executable="${gitExecutable}" dir="@{dir}">
<arg value="@{command}"/>
<args/>
</exec>
</sequential>
</macrodef>
Resource Management in the Serie M/ 6.26 8

The workspace in its various representations
<!-- Update current repository state,
prepare workspace directory -->
<target name="git-update" depends="dir.check, git-clone"
if="dir.exists">
<git command="fetch" dir="${workspaceDir}"
failonerror="true"/>
<git command="checkout" dir="${workspaceDir}"
failonerror="true">
<args>
<arg value="${branch}"/>
</args>
</git>
<git command="pull" dir="${workspaceDir}"
failonerror="true"/>
</target>
<!-- Clone git repository if it doesn't exist yet -->
<target name="git-clone" depends="dir.check"
unless="dir.exists">
<git command="clone">
<args>
<arg value="${repositoryUrl}"/>
<arg value="${workspaceDir}"/>
</args>
</git>
</target>
<!-- Test if repository exists in workdir,
set ${dir.exists} depending on state -->
<target name="dir.check">
<condition property="dir.exists">
<available file="${workspaceDir}/.git" type="dir"/>
</condition>
</target>
</project>
If you use this script as a repository synchronization script, the repository
synchronization dialog automatically displays this parameter on the interface:
Resource Management in the Serie M/ 6.26 9

The workspace in its various representations
1.3.3 The Server Info view
You can also check the progress of synchronization in the Server Info view:
1.3.4 Excluding Resources from Synchronization
(Ignore Patterns)
After the repository synchronization script has prepared the workspace for synchronization,
all (direct) child project directories are synchronized by default, that is, all directories with a
.project file. Empty directories within a project are not synchronized. Create a file named .keep to
synchronize empty directories.
Individual projects can be excluded from synchronization via the context menu, menu item Ignore
in synchronization in the project explorer:
Resource Management in the Serie M/ 6.26 10

The workspace in its various representations
By excluding from synchronization, a file named .repositorySynchronisation.ignored is created
within the workspace, in the corresponding project directories, in which the ignore patterns for
the respective project are entered line by line.
The menu item Unignore in repository synchronization can be used to include excluded projects
in the synchronization again.
Ignore patterns for the .repositorySynchronization.ignored file
Ignore pattern Description Examples
?, * Any character or characters #Model?.* ignores #Model1.mtxm,
#Model2.mtxm etc., but not
#Model10.mtxm
** The whole project
XY/*.abc All files that are directly in the subdirectory XY and Project1\XY\file.abc, but not
whose name ends on .abc Project1\XY\AB\file.abc
**/*.abc All files in the project directory and all subdirectories Project1\File.abc,
whose name ends with .abc
project1\subdirectory\file.abc
**\test\**\XYZ* All files and directories in all subdirectories with project1\abc\test\def\ghi\XYZ123
a parent directory of the name test whose file or
directory name starts with XYZ. Only the file and
directory names below the project directory are
considered.
Internally, the product uses the Java class org.apache.tools.ant.DirectoryScanner. See
the corresponding class documentation for a detailed description of the syntax for the
Ignore patterns.
Resource Management in the Serie M/ 6.26 11

The workspace in its various representations
The following files are ignored by default within project directories:
File patterns ignored by default during repository synchronization.
Ignore pattern Description
.settings/** Special project settings made in M/Workbench.
_activation/** Activation feature metadata from previous versions of Serie M/ system (these
are no longer needed in conjunction with repository synchronization).
**/*.var M/TEXT variable definitions (these are not needed by the runtime system).
**/*~ Known metadata files or directories of version control systems, editors, etc.
**/#*# This list of resources ignored by default may change.
**/.#*
**/%*%
**/._*
/CVS
**/CVS/**
**/.cvsignore
**/SCCS
**/SCCS/**
**/vssver.scc
**/.svn
/.svn/**
**/.git
**/.git/**
**/.gitattributes
**/.gitignore
**/.gitmodules
**/.hg
**/.hg/**
**/.hgignore
**/.hgsub
**/.hgsubstate
**/.hgtags
**/.bzr
**/.bzr/**
**/.bzrignore
**/.DS_Store
Resource Management in the Serie M/ 6.26 12

The workspace in its various representations
1.4 Resource management in the M/TEXT
resource store
The Serie M/ Server maintains its own resource store for production use, which is completely
independent of the development tools and the VCS. The resource store is located in the database
of the Serie M/ Server. The resource store serves as a source for document creation and editing
in production mode.
The resource store holds an image of each project in the workspace. The individual resources
of the resource store are internally versioned, since the Serie M/ must maintain a consistent
resource state for all potentially long-running processes (M/TEXT client, batch processing,
M/OMS) in production operation. This internal versioning can be viewed in the server perspective
in M/Workbench.
In addition, the Serie M/ resource store represents the storage location for documents that
are in "limbo", i.e., that have been saved in the interactive M/TEXT client but not yet finalized.
Such documents can also be accessed and edited via the M/TEXT Java API as so-called persistent
documents.
The resource store is filled at freely selectable times via repository synchronization from any
source, which can be a branch in the VCS or a local directory (workspace of the M/workbench).
Repository synchronization is usually automated as part of the resource deployment process.
Through the views and commands of the M/TEXT Server perspective, M/Workbench provides
management functions for the Serie M/ resource repository.
The following views are available for this purpose:
• Folders: runtime application folders, the activated projects and resources, and imported and
created favorites (see Section 1.4.2, “The folder view for folders, projects and favorites”).
• Documents: Documents of the runtime environment (s. Section 1.4.4, “List of documents in
M/TEXT Editor”)
• User permissions: User and role permissions for the M/TEXT Editor (see Section 1.4.6,
“Permissions for M/TEXT Editor folders”)
• Packages: Overview of the activated projects
• Project explorer: Project management of the M/Workbench
• Server: Overview of all servers defined during configuration and their status
• Server Info: View with information about the servers with which a connection has been
established in the current environment.
Resource Management in the Serie M/ 6.26 13

The workspace in its various representations
•
Via , View Menu you can customize the columns of the view.
•
Via , Filters or via the toolbar you can select show/hide documents and
show/hide models.
• Via Column Setup you can the columns of the view.
•
All views can be refreshed via or the context menu of the view.
1.4.1 Resource versions and resource activation
Resources in the Serie M/ resource store are subject to automatic, internal versioning, which runs
additionally and completely independently of any version management system that may be in
use.
Versioning in the Serie M/ resource store maintains a history for each resource so that the
system has access to older versions of that resource in addition to the current, active version.
When a new version of an existing resource in the resource store is reloaded into the Serie M/
resource store under the same name (and path), the overwritten resource is historized and thus
becomes inactive, and the newly loaded resource becomes active. This internal procedure is
similar to the way the widespread version management systems work.
In Serie M/ Workspace, resources are identified by their path (see also Section 2.2, “Referencing,
inheritance of resources and search order”). In source files such as templates, models, etc.,
only the current (and thus latest) version of a resource can be referenced via a resource path.
So if a referenced resource once had a different content at an earlier point in time, but was
then overwritten under the same name (and path), this historized resource can no longer
be addressed from the view of the Serie M/ Workspace. Only the Serie M/ system can access
historized resource versions internally.
This is necessary, for example, for document formatting, since here an unchangeable
"snapshot" of the document content and its externally stored resources (such as logo)
Resource Management in the Serie M/ 6.26 14

The workspace in its various representations
is formed at the formatting time and stored in the MFD. During formatting, all mutable
document data is fixed and references to external resources such as images are stored
in the MFD in such a way that they refer to the resource version active at the time of
formatting. The referenced resources are therefore not themselves contained in the
MFD but are referenced. In Serie M/, formatting and rendering of documents are two
different processes that run with a time delay. Resolving and embedding the referenced
resources in the output format (PDF, AFP, ...) only occurs at the time of rendering. Split
documents waiting for their final processing in M/OMS contain the MFD resources
of the documents, i.e. for the final processing of the split documents the resources
referenced from the MFD resources are retrieved from the Serie M/ resource store at
the version status of the formatting of the MFD.
Resources are transferred to the Serie M/ resource store via resource activation. Resource
activation is an internal process that the user rarely comes into contact with. Repository
synchronization triggers this internal process.
1.4.2 The folder view for folders, projects and
favorites
The Folder view includes three areas:
• Folders: management of the folders of the M/TEXT Editor (runtime folders), i.e. create, rename
and/or delete folders. At the same time, you can select here the folders whose documents
are to be managed and for which user rights are to be defined (see Section 1.4.4, “List of
documents in M/TEXT Editor” and Section 1.4.6, “Permissions for M/TEXT Editor folders”).
• Projects: the activated projects and resources as well as the possibility to delete a selected
project. At the same time, you can select a project here whose packages are to be managed
(see Section 1.4.5, “List of resources in the selected project folder”).
• Favorites: Imported and newly created favorites and their availability at runtime.
1.4.2.1 Delete projects
It is possible to delete activated projects on the server. In doing so, the projects and all their
resources are physically deleted from the database.
Delete projects only if there are no more dependent projects on the server and
the resources of the project are no longer needed in any existing document. This is
especially true for documents existing in M/OMS that are still to be printed, if applicable,
because the resources embedded in the documents (e.g. logos, signatures, etc.) would
no longer exist and would not be recoverable. The document could therefore no longer
be created in its original state.
To do this, select the project in the Folder view and choose Delete Project... in the context menu.
The project will be deleted from the M/TEXT server.
Within M/Workbench it is still available and on the client you will receive a message if requested
resources are no longer available.
Resource Management in the Serie M/ 6.26 15

The workspace in its various representations
1.4.3 Manage favorites
Favorites can be managed via the menu item Favorites in the M/TEXT client. In addition, there is a
Favorites folder in the folder view of the M/TEXT Servers perspective of M/Workbench.
User and group specific favorites folders are displayed in this folder. On the right side, the
associated favorites are listed.
• The user-specific favorites are created and managed by users in their client environment. Here,
the user-specific favorites are identified by the GUID of the user.
• The group-specific favorites are imported from predefined ZIP files and assigned via M/USER
roles.
In the server perspective of M/Workbench, group-specific and user-specific favorites as well as
empty favorites folders can be deleted if the corresponding rights are available.
Favourites can be imported and exported. M/TEXT Classic and M/TEXT TONIC favourites are
exported. When importing favourites from a ZIP file, you can select which folders are imported
into which directories.
Resource Management in the Serie M/ 6.26 16

The workspace in its various representations
1.4.3.1 About the relationship between the favorite rights
• The user attribute Rights.MText.FavoritesAccesscontrols in general what the user can do
with the favorite (write, read or nothing). For example, it affects both user-specific and group-
specific favorites.
• Group favorites are assigned via the user roles in M/USER: So if a user is assigned to roles A
and B, he has access to favorites of groups A and B.
• For group favorites, the folder permissions for the group favorites folders are used. The rights
are defined in the same way as for document folders, so for example, the right to create a
document in a folder for favorites folders means the right to create a favorite.
This organization of favorites can be used to map different use cases.
Examples:
• Users should not work with favorites: Set the FavoritesAccess user permission to No
Access.
• Users should be able to read and use the defined group favorites, but not be allowed
to create user-specific favorites: Set the FavoritesAccess user permission to Read
only.
• Users should be able to read and use the defined group favorites and be allowed to
create user-specific favorites: Set the FavoritesAccess user permission to Full Access
and the permission to create a document to No Access in the folder permissions of
the group favorites folder for the user.
1.4.3.2 Create group favorites
1. Under Favorites, select the Group folder.
2. Select Create Group Favorites in the context menu.
3. Select an M/USER role.
A new folder is created under the role name.
You can now import favorites that will be available to the participants of the role at runtime.
1.4.3.3 Importing group favorites
1. Select a folder under Favorites.
2. Select Import group favorites in the context menu.
3. Select a zip file containing the favorites from the file system.
The data of the selected zip file will be imported into the selected folder and can be viewed via
the document list on the right.
Resource Management in the Serie M/ 6.26 17

The workspace in its various representations
1.4.4 List of documents in M/TEXT Editor
The documents of the folder that is selected in the folder view are listed.
Some tips on handling the view can be found at Section 1.4, “Resource management in
the M/TEXT resource store”.
The following functions are available via the context menu:
• Open document
• Delete document
If you delete a versioned document, all saved versions of the document are also
deleted.
• Unlock document (s. Section 1.4.4.1, “Unlock documents”)
• Version document... (s. Section 1.4.4.2, “Versioning documents in M/TEXT Classic”)
• Display the page view of the document
• Export...
• Import... (s. Section 1.4.4.4, “Import documents”)
• Update
• Search reference
• Open reference hierarchy
1.4.4.1 Unlock documents
The status "locked" is set
• while documents are open for editing
• or if they have not been closed correctly.
In M/TEXT Editor the lock on a document means the following:
It is possible to open locked documents
• to open them for reading only
• to print them from the list and from the document
Resource Management in the Serie M/ 6.26 18

The workspace in its various representations
• open the print preview or
• export them.
It is not possible to edit locked documents ...
• edit them,
• rename or
• delete them.
A lock that is set because a document is being edited is automatically removed as soon as the
document is closed again. A lock that is set because the program was not closed correctly can be
released in the M/TEXT Editor and in M/Workbench ( Unlock option in the context menu).
1.4.4.2 Versioning documents in M/TEXT Classic
Whether or not documents are versioned basically depends on the metadata of the document
template with which the document was created.
However, there is a Version column in the document list, from which you can see whether
versioning has been agreed for the document. If this is the case, you can switch the agreed
versioning on and off here.
If you expand the document in the Name column via the arrow in front of the document name,
the line of the document will be expanded by all versions.
The current version is marked with it corresponds to the version with the highest version
number. Then all other document versions are listed and can be opened from the list.
To switch versioning of a versioned document off and on again, select the document and press
or select Set versioning flag... in the context menu.
A Change version ing dialog for the current document opens:
Resource Management in the Serie M/ 6.26 19

The workspace in its various representations
• Versioning: this option saves all versions of the document.
• No versioning: With this selection the versioning of the document is canceled and the current
document is saved. Here you have the additional choice to decide whether the previous
versions are saved. If you agree to versioning again at a later time, the previous versions will
also be displayed again - provided they have not been deleted.
1.4.4.3 Versioning documents in M/TEXT TONIC
Whether or not documents are versioned basically depends on the metadata of the document
template with which the document was created. To change the corresponding metadata, open
the document template and switch to Metadata in the lower left corner.
For documents with versioning enabled, M/TEXT TONIC Editor displays a list of versions in the
Document tab.
Resource Management in the Serie M/ 6.26 20

The workspace in its various representations
It is possible to view old versions and compare two versions.
Two versions can be compared by marking them with CTRL + mouse click and then selecting the
Compare button. Changes to the document are then displayed in green (added content) or in red
and crossed out (deleted content).
The shortcuts CTRL + COMMA and CTRL + DOT can be used to switch to the previous or next
difference.
1.4.4.4 Import documents
Here .mtxz documents from M/TEXT projects can be imported into a runtime folder so that they
are available in the runtime environment.
1.4.5 List of resources in the selected project folder
• Select a project in the folder view to get the resources of the project listed under Documents.
Some tips on handling the view can be found at Section 1.4, “Resource management in
the M/TEXT resource store”.
1.4.5.1 Export resources
Resources (documents, models, images, configurations) can be exported from the server to a
directory of your choice via the context menu.
A security query is issued in each case if files with the same name exist in the target folder.
1.4.6 Permissions for M/TEXT Editor folders
Basically, rights must be assigned so that the folders and the assigned documents can be
managed and edited in M/TEXT Editor. The assignment of rights is done within the USER RIGHTS
in the M/TEXT Server perspective. It is based on the role and user rights as defined in M/USER.
Conversely, folder rights that are agreed here for individual users or roles are subsequently
transferred to the attribute list of the user or role in M/USER.
Resource Management in the Serie M/ 6.26 21

The workspace in its various representations
1.5 Resources for the client
The M/TEXT client manages a persistent resource cache, which is automatically created and
dynamically filled with the resources used. To positively influence the startup time of the client,
client caches can be prepared and distributed to the clients in advance.
To do this, select in the menu File - New - Other... - M/TEXT Configuration - Build client resource
cache.
After calling, first select the M/TEXT server system on whose database the cache is to be built,
and perform the user login.
The user must have the permission to connect to the server in M/Workbench.
In the next step, a list of all projects available on the server system is displayed. From this list, the
projects that are to be transferred to the client cache to be prepared are selected. The last step is
to determine the file system folder in which the cache is to be created. The cache created there
can then be distributed to the client system.
Resource Management in the Serie M/ 6.26 22

The workspace in its various representations
1.6 Updating the M/TEXT Server in-memory
resource cache
During repository synchronization, the resources from the version control system (VCS) are
updated on a serie M/ server. In a cluster with several nodes, the updated node sends a message
via JMS to the other nodes in the cluster network to update their in-memory resource caches.
The update of the resource levels is documented in the M/TEXT log file of the respective server
with log level WARN. In a few cases, some nodes may not receive this JMS message due to load or
misconfiguration and therefore have an inconsistent in-memory resource cache.
There is no guarantee that the in-memory resource caches of the cluster nodes will be
successfully updated. The implementation is optimistic and assumes a functioning JMS
infrastructure. If the error case occurs that a cluster node has not performed an update, no
error is written to the M/TEXT log file. Only successful updates are logged. This naturally leads
to problems if two or more servers have different resource statuses and you are not actively
informed about this.
To avoid this problem in general, you can always update the in-memory resource cache yourself
after each successful repository synchronization on each node.
You must use the M/TEXT Activation API for this automatic process. To do this, call the following
method:
MTextActivationServer#refreshServerNode(MTextActivationServer.ServerCacheType cacheType)
with the ServerCacheType RESOURCES.
The advantage here is that the updating of the in-memory resource cache is not controlled via
JMS. However, this also means that the MTextFactory must connect to each individual server
via the communication layer defined in client.ini. This means that 4 different client.ini files are
required for 4 nodes.
Repository synchronisation can also be called up via a REST interface. Repository synchronisation
can be started with /start and the call is asynchronous. Due to possible long-running activations,
no blocking REST function is provided for repository synchronisation. The status can be queried
using the /status REST method via the database ID returned by /start. As soon as the status has
the value FINISHED_SUCCESS, the nodes in the cluster can be called individually by calling /
refresh-node-cache and the respective in-memory resource cache is updated as a result.
Further information can be found in the assembled API documentation or on
kwconnect.
If you notice in the log file that a server has not been updated correctly, you can also update it
manually via M/Workbench:
1. Open the Server view and connect M/Workbench to the server via the context menu.
2. Select Refresh resource caches in the context menu.
Resource Management in the Serie M/ 6.26 23

2. Projects and resource references
Projects are used to structure resources and form the top level of folder structures in the
workspace. They can contain files/resources and arbitrarily nested directories, furthermore
they carry special properties that can only be declared on project level and refer to the entire
substructure. Thus, general settings such as the default encoding for contained text files can be
made here, but very special settings that depend on the project type, such as the configuration
of M/TEXT project languages, can also be found here.
Project folders contain a .project file where the Eclipse framework stores basic data
about the project. Furthermore, project folders often contain a .settings directory that
contains project-specific settings. These technical directories and files are not made to
be edited by the user in the source code.
Please transfer the file .project file into version control. We recommend to use the
directory .settings directory into version control, since project settings are usually
user-specific and would therefore overwrite each other.
Technically, the Eclipse platform and thus M/Workbench supports different project
types (Java, J2EE, Plugin, M/TEXT, JavaScript, ...), of which mainly M/TEXT projects are
used in M/Workbench for application design. The project type (or more precisely:
nature, "project genre") is defined during project creation. Here you also determine an
internally defined template, which specifies a number of required settings as well as a
default directory structure.
Depending on the selected project type
• the project gets one or more "Nature" labels reflecting the project type,
• context menus contain special menu items, and
• the setting options differ.
2.1 M/TEXT projects
An M/TEXT project contains all resources necessary for document production in the runtime
environment. This includes documents, templates, models, forms, graphics, procedures,
variables, AFP overlays, PageSegments, font metrics, etc.
Special Wizards are available for the development of M/TEXT applications and modules, which
provide specific information and combine the individual components into a project.
2.1.1 Configuration project
In the configuration project the configuration defaults are managed centrally for
• M/TEXT (see also "The M/TEXT configuration file" in the manual 'M/Workbench PART 1 - User
Manual Configuration')
• M/OMS (see also section "The M/OMS configuration file" in the manual 'Configuration and
Administration of Output Applications M/OMS')
• M/OMS DO (see also section "The M/OMS DO configuration files" in the 'Configuration and
Administration M/OMS Dispatch Optimizer' manual)
Resource Management in the Serie M/ 6.26 24

Projects and resource references
2.1.2 Application and library project
Projects are divided into applicationproject and library project project types.
• Library projects manage common resources that are needed in different contexts. They serve
as a resource source for the application projects, but are not to be used as a base project for
documents. The configuration project is stored as a library project. In M/TEXT TONIC, models
that are stored in a library project can be locked in a document template. Then they cannot
be changed or resolved from the template. In addition, their structure, with the exception of
content enhancements, is not displayed in the structure tree.
• Application projects are the basis for M/TEXT documents (.BASE statement at the beginning
of each document). They include all components needed for a specific work situation in the
runtime environment.
The projects and their resources are linked to each other via project references in order to reuse
resources.
For more details on how projects are linked to each other, see Section 2.2.1,
“Inheritance of resources, project references”.
2.1.3 Project components
The central components of a project are usually created using special Wizards and Designers. In
detail these are:
• Templates
• Models
• Data models
• Data mappings
• Style collection
• Layouts and layout-packages
• Output settings
• JavaScript-files
• Forms
• Test documents
• Model search trees
• Metadata
• Graphics are imported from the file system using the Import function in the context menu of
the project explorer. We recommend to save the graphics of a project in a separate directory
each time.
• Variables
Resource Management in the Serie M/ 6.26 25

Projects and resource references
Basically, resource names may contain a maximum of 96 characters, depending on the
character set. Umlauts and special characters require several bytes in UTF-8 and thus
shorten the maximum length of a resource name.
2.1.3.1 Overview of the extensions of the project components
Here is an overview of the most important M/TEXT-specific file extensions in the Project Explorer:
The file extensions determine which editor is used when opening the object.
| Object type                               | Icon | Extension / file extension |
| ----------------------------------------- | ---- | -------------------------- |
| Configuration files (e.g. mtext.conf.xml) |      | .conf.xml                  |
| Data model                                |      | .datamodel                 |
| data mapping                              |      | .mapping                   |
| M/TEXT TONIC document template            |      | .template                  |
| M/TEXT TONIC layout                       |      | .pageLayout                |
| M/TEXT TONIC layout package               |      | .pageLayouts               |
| M/TEXT TONIC style collection             |      | .styleCollection           |
| Responsive Layout                         |      | .responsiveLayout          |
| M/TEXT TONIC model                        |      | .model                     |
| M/TEXT TONIC output settings              |      | .outputSettings            |
| form.io-dialog                            |      | .formio                    |
| model search tree                         |      | .mst                       |
| document search tree                      |      | .dst                       |
| test data                                 |      | .xml                       |
| Metadata                                  |      | .metadata                  |
| document / test document                  |      | .mtx, .mtxz                |
| M/TEXT Classic document template          |      | .mtxt                      |
| M/TEXT Classic data binding               |      | .databinding               |
| M/TEXT Classic model                      |      | .mtxm                      |
| M/TEXT Classic plain text model           |      | .mtxm                      |
| (pure) M/TEXT Classic form                |      | .mtxm                      |
Resource Management in the Serie M/ 6.26 26

Projects and resource references
Object type Icon Extension / file extension
Packages .mtxp
Procedure .proc
Variable .var
2.2 Referencing, inheritance of resources
and search order
Projects and subdirectories are mainly used for domain-specific resource organization. However,
a clever division of resources, together with the use of relative resource paths, can result in a
project-specific overlap of resources. Details on this can be found at Section 2.2.3.1, “Overlaying
resources”. In the following first the bases are explained.
2.2.1 Inheritance of resources, project references
Among other things, M/TEXT supports modularization at the project level by allowing resources
from shared base projects to be made available to other, more specialized projects. In order for
the shared resources to be available in the more specialized projects ("found by the system"), the
shared projects must be made known to the specialized projects. To do this, project references
(or: project references) are configured in the special projects to the shared projects. A project
reference thus makes the resources of the referenced project known in the referencing project,
so that these resources can be used there.
If projects B and C are referenced by project A (i.e. references to projects B and Care
entered in project A), the resources from B and C are also visible in project A, i.e. they
can be addressed there via relative path specifications as if they were located in project
A.
A common example is one or more shared common projects that contain basic
resources such as document header and footer modules, address model, and shared
data models such as correspondence data. More specialized line-of-business projects
such as automotive and buildings reference the Common project and can thus use the
header and footer and address models as well as the shared data models.
This technique allows models, images, and other resources to be reused in different projects
by offloading them to a parent (referenced) project. In this way, they can be shared, "inherited,"
by different dependent projects. Multi-level inheritance is also possible, because resources
inherited from other projects are themselves inherited further. This means that for the visibility
of a resource it is irrelevant whether it is inherited directly or indirectly.
2.2.2 Addressing variants, resource paths
If resources such as templates use/integrate other resources such as models, logos, layouts, etc.,
this is usually done by entering the path to the used resource in the source code of the using
resource (e.g. //Common/Models/Address.model). A resource path is composed of:
Resource Management in the Serie M/ 6.26 27

Projects and resource references
• (optional) //project/ (e.g. //Common/): The project name is the directory name of the project in
the workspace under which the referenced resource can be found. Only absolute paths carry
this prefix.
• Folder1/Folder2/.../ (e.g., models): Path within the target project. If the referenced resource is
located directly in the project directory, this part remains empty.
• Resource name (e.g. address.model): File name of the resource in the workspace. The file
extension must usually be specified, in M/TEXT Classic the file extension is partly optional.
Serie M/ supports both / and \ as separators , therefore a path \\Project\Folder\Resource is also a
valid resource path.
The specification of the project prefix(//Common) is optional, therefore two alternative addressing
modes result:
• Absolute: resources can be specified by their fully qualified path. A fully qualified path
contains the project, path, and resource name information, and thus refers to the
root directory of the workspace itself. A data model Data models/Brief.datamodel in the
project Common is entered in the template via the absolute path //Common/Data models/
Brief.datamodel. With the absolute addressing the resource to be used is fixed and there is no
dynamic resolution with respect to the base project.
• Relative: Resources can also be referenced by their relative path specification (without leading
//Project). For example, a //Common/Models/Anrede.model model can be addressed from the
template or from other models by its relative name Models/Anrede.model. This addressing is
used to resolve models, graphics, layouts, etc. differently in different specialist contexts and
thus, for example, to display project-specific logos in templates from different projects. Details
will be described in the next sections.
Relative path specifications always refer to the project folder level, i.e. a relative address
Models/X.model is searched for in the current and in all directly and indirectly referenced
projects. Details are explained below.
Relative addressing is not supported by the system for all resource types, e.g. data models can
only be addressed absolutely.
2.2.3 Resolving resource references and search
order
When a resource is referenced by a resource path, the system must locate the specific
referenced file. Thus, if a document is created from a template that uses the A.model and B.model
models, the system searches for the models by their names(A.model and B.model, respectively)
at the time the document is created . The same happens for all other referenced resources such
as layout files, styles, data models, images, etc. The process of finding a resource using a given
resource path is called resolving (or Resolve).
This process is very simple for absolute resource paths (such as \\Project1\Images\Graphic1.png),
since only one location in the file system can be considered as a target. However, for relative
resource paths, depending on the resource constellation and project references, there may be
multiple resources that match the relative path. Therefore, there is a well-defined order in which
the projects are searched. The resource at the first location with a matching relative path is used
by the system.
Resource Management in the Serie M/ 6.26 28

Projects and resource references
Figure 2.1. Search order when resolving resources
In Serie M/ a relatively addressed resource is searched according to the following scheme (search
order, search tree):
• First, the resource is searched for in the base project, i.e. in the project of the referencing
template.
• If it is not found there, it is searched for in all directly referenced projects, in alphabetical order
by project name.
• If it is not found in any directly referenced project, it is searched for at the level of indirectly
referenced projects. This process is repeated until a matching resource is found or all project
references have been searched. This process is called a breadth-first search.
• You can view the project references (or dependencies) of a project via the context
menu of the project explorer in M/Workbench.
• The Configuration project does not need to be referenced. The configuration
resources such as the mtext.conf.xml file are automatically searched for by the system
in the Configuration project.
Example from the sample workspace in M/Workbench:
• In the project General, models are stored that are used in all divisions of the company.
Generally valid resources such as layout files and the address model are stored here.
• In the project General_KFZ, division-specific data models and e.g. a division-specific
board line are declared as a model. This project refers to the project General and thus
inherits the general resources from there.
• In the project KFZ_Bestand templates and models are declared, which are used for the
communication with existing customers. This project refers to the project General_KFZ
and inherits all general KFZ resources.
The resolution of used (referenced) resources happens at the formatting time of the document.
Although M/Workbench already resolves references at development time to display the
WYSIWYG preview, the information about which resource was specifically resolved for a
reference is not transferred to the Serie M/ server, but only the resources themselves, such
as templates and models, are transferred as individual files. The resolution of the resource
references therefore happens (again) at the time of document formatting.
Resource Management in the Serie M/ 6.26 29

Projects and resource references
2.2.3.1 Overlaying resources
Relative resource paths such as Graphics/Logo.jpg are searched for at production time starting
from the project in which the including template is located. This project is also called the base
project, which means that the "search tree" for resolving each relative addressed resource starts
at the template, even if the resource reference is not directly in the template's code but in one
of the referenced models, etc. That is, the search order depends on the project in which the
including template is located and not on which resource the reference is located. Combining this
fact with the technique of project references and special resource paths, one can achieve that
a resource referenced from a general project is overlapped by a resource of the same name in a
more special project, i.e. depending on which project the template is located in, the system will
find e.g. the logo in different places depending on the presence of resources of the same name.
In the example, there is a shared project(Common) that contains a Header.model module
that embeds the logo graphics/logo.jpg.
The subject project(subject project) has a project reference to Common:
In this example, the resources from Common are "visible" in the subject project, so the
Header.model module inherited from Common is available for use in the template from
the subject project. In the concrete case, this would involve using a Common logo that
applies to the entire text application.
If the template now includes the header module and this has a relative reference to the
logo (i.e. Graphics/Logo.jpg), the system searches for the Logo .jpg file in this order:
1. In the base project Subject project, so in the template → Graphics/Logo. jpg is not
found.
2. Inherited projects, so here Common → Graphics/Logo. jpg is found here, so this file
is used.
In the following example, the logo is present under the relative path Graphics/Logo.jpg in
both projects:
In this case, the system already finds the logo file in step 1 in the subject project. In a
concrete case, this could be used when an application area uses a slightly modified
logo.
This technique is called overlaying (or overwriting). It is often used to provide a template, model
or layout framework in a general project, which is to be adapted in individual aspects in special
Resource Management in the Serie M/ 6.26 30

Projects and resource references
specialist projects if required. For this purpose, the individual files are overlaid in the specialist
projects. Examples could be modified layouts, styles, graphics or models.
2.2.4 Fragment projects
Fragment projects provide "project fragments", i.e. directories and resources that are added to
the parent project depending on a selector value. Usually several fragment projects exist for a
parent project, which are used in each case for a certain, possible selector value. This offers the
possibility to keep e.g. client-dependent resources such as logos or layouts interchangeable. For
this purpose, one fragment project is created per supported variant (e.g. per client/tenant), which
contains the resources for this variant. The system is given a variable in which it can determine
the name of the current variant. At formatting time, the system thus determines the variant to be
used and uses the resources of this variant by inserting the resources in the search tree.
To do this, resources are included in the parent project that are implemented or overwritten
in the fragment projects for each variant. These resource references are relative references,
whereby the technique of overlapping ensures that at formatting time the resources are pulled
from the correct fragment project. To do this, the parent project simply needs to announce a
value in a data model as a selection selector to be used for fragment resolution.
Like independent projects, a fragment project also contains models, images and other resources.
Under M/TEXT Classic, fragment projects were also used to produce documents in
different languages by offloading the language-dependent resources into fragment
projects. In M/TEXT TONIC, multilingual documents are supported directly in the
document model and can be maintained in the document itself, so under M/TEXT
TONIC fragment projects are no longer used to map document languages.
Example of mapping language-specific resources via fragments (M/TEXT Classic
only):
For a project KFZ, the language-dependent fragment projects KFZ[GER] and KFZ[ENG]
are created. Templates, data models and other generally valid resources of the KFZ
division are stored in the KFZ project, while all texts are located in the two fragment
projects.
Fragment projects thus offer the possibility of providing the resources with the same name in
different variants, depending on the context. A common use case is that documents with the
same layout are to be produced for different clients depending on the current data situation. The
current client is referred to here as the fragment context. At the time of document formatting,
the fragment context thus determines which client modules and other client-dependent
resources are used by the layouts and the template.
For this purpose, all resources of the projects (models, graphics, ...) that are dependent on the
fragment context are swapped out into special fragment projects. A fragment project always
belongs to a parent project and contains its context-dependent resources.
2.2.4.1 Resource search order for fragment projects
In "conventional" projects, the search order of the projects is static, i.e. the search order of the
resources is determined only by the inheritance hierarchy of the projects and is therefore always
the same and independent of runtime data.
In contrast, using fragment projects, the resource search order is dynamically influenced at
production time based on document metadata.
Resource Management in the Serie M/ 6.26 31

Projects and resource references
Figure 2.2. Search order for fragment projects
All used resources in a template or model in addition to the default search order also searched
in the matching fragment projects, where a resource in a fragment project has priority over
a resource of the same name in the base project of the fragment. So in the example above,
resources would be searched in the order shown.
A common example of the use of fragment projects under M/TEXT TONIC is the
mapping of different clients in the text system. For example, the requirement might
be to maintain templates for both parent and subsidiary in the same text system, with
the subsidiary having a different layout, logo or similar, but otherwise using the same
framework.
2.2.4.2 Assigning the fragment context in the template
To ensure that the system draws on the correct resources when formatting, the fragment context
is declared in the template, in the example here the client.
The TONIC declaration can be made in the Designer at the document level in the Properties view
using fragments:
Resource Management in the Serie M/ 6.26 32

Projects and resource references
In M/TEXT TONIC code, it looks like this:
<RootPart>
...
<DataDefinition>
<ParamDef name="DATA" ref= "Document.datamodel"/>
</DataDefinition>
<Fragments>
<Fragment>$DATA.tenant</Fragment>
</Fragments>
...
</RootPart>
In M/TEXT Classic the assignment works as follows:
.BASE DokumentProjekt
.USES Document.dataModel AS $DATA
.FRAGMENT $DATA.tenant
If now the data node for the tenant (tenant) can take the values company1 and company2, now
the fragment projects for the fragments with the same name (company1, company2) should be
created with the corresponding resources.
2.2.4.3 Fragment projects with two-level fragment context
The fragment context can also be two-level if there are several criteria that affect different
aspects of the templates. So you want to provide the same documents (templates) each time
without copying the actual document structure/template multiple times, and still keep resources
variable at multiple points depending on a context.
There are now the following cases to consider:
• A resource is exclusively dependent on criterion A.
• A resource is exclusively dependent on criterion B.
• A resource is dependent on both criterion A and criterion B.
These cases can be mapped as follows.
• Project resources that are dependent on both criteria are stored in combined fragment
projects, e.g. Project [A1,B1], Project[A2,B1] Project[A1,B2] Project[ A2,B1] etc. Since the search
is based on priority, it is necessary to create only those combinations for which resources
actually exist that depend on both criteria.
• Project resources that are exclusively dependent on criterion A are stored in projects
Project[A1], Project[A2].
• Project resources that are exclusively dependent on criterion B are stored in projects
Project[B1], Project[B2].
Resource Management in the Serie M/ 6.26 33

Projects and resource references
In the document template, the fragment context is declared using the two data model nodes a
and b as follows:
For M/TEXT TONIC:
<RootPart>
<DataDefinition>
<ParamDef name="DATA" ref= "Document.datamodel"/>
</DataDefinition>
<Fragments>
<Fragment>$DATA.a</Fragment>
<Fragment>$DATA.b</Fragment>
</Fragments>
...
For M/TEXT Classic:
.BASE DokumentProjekt
.USES Document.dataModel AS $DATA
.FRAGMENT $DATA.a,$DATA.b
...
Resources are then searched in this order:
1. Fragment Project [A, B]
2. Fragment project [A]
3. Fragment project [B]
4. Parent project
The search order for (2) and (3) can be reversed by reversing the naming of the fragment
elements in the fragment declaration in the <Fragments> element. In this case, however, the
naming of the selector values must also be reversed for the combined fragment projects.
Resource Management in the Serie M/ 6.26 34

3. Conception of a workspace
The workspace of the text application has to fulfill many different requirements, which result
from the company structures, the professional and technical requirements and the ideas of
employees from different departments.
Like the business systems, the Serie M/ Workspace is very much tailored to the company.
From our experience, we can say that there is no such thing as the one ideal workspace that is
equally suitable for all companies. Rather, a number of criteria flow into the design, which are
weighted differently depending on the organization, employees and experience. From these
many requirements and the many technical possibilities of the Serie M/, a workspace concept is
developed.
A workspace in its final stage of development is very complex and fulfills many tasks. The basic
structures of the workspace are difficult to change in retrospect, so we recommend that the
design be well planned and documented.
®
kwsoft also provides its customers with different workspaces that are tailored to
different requirements:
• The Starterframework is a workspace that covers a wide range of requirements. It
is available free of charge and can be customized as required. You can obtain the
English starter framework via the WELCOME page of M/Workbench. The German
version of the Starterframework is available on kwconnect. Detailed information on
the Starterframework can be found in the manual 'The Serie M/ Starterframework '.
• In our training courses, we work with different workspaces depending on the purpose
of the training. These workspaces are extended in the course of a training and are
aligned to the corresponding booked training.
3.1 Planning the text application
When designing a new text application, try to identify the factors influencing your workspace
design in advance. If possible, clarify all aspects before setting up the workspace. For example, a
mistake often made is to neglect the output controls in M/OMS when setting up the workspace
and "add on" at the end of the project.
The later in the process you have to incorporate a change in the design, the more time-
consuming (and therefore expensive) it becomes.
You can start with the following aspects and add your own points if necessary:
• Specialist systems/data sources: Which business units/departments/subject systems are
to be connected to the text system? Which document data is required in which application
scenarios for document generation? In which data structures are they available/are they
delivered? Does the data have to be processed or standardized by an adapter, if necessary?
• Version management system: Which VCS is in use and what are the requirements? What
is the general branching and staging concept and what impact does it have on resource
development?
• Which employees in which roles should participate in the (further) development of the text
system? What experience do they bring to the table?
• Documents: Is the structure of the documents known, is there a general scheme? If necessary,
a document analysis is carried out in advance, from which statements about the structure of
the documents can be derived.
Resource Management in the Serie M/ 6.26 35

Conception of a workspace
• Organizational structure: What structures should the workspace be based on? Possible
criteria include clients, divisions or departments.
3.2 Planning and structure of the projects
The workspace consists of a fixed project called Configuration and a number of company-
specific projects.
3.2.1 The Configuration project
The Configuration project consists of some fixed files and directory structures as well as some
company-specific parts. Initially, the project can be created via the Welcome page (menu Help/
Welcome). Workspace-wide settings are then made there in the individual settings files.
A description of the individual configuration files can be found in the manual 'M/
Workbench for M/TEXT - Administration and Configuration'.
Many basic Serie M/ settings are stored in various other configuration files (.ini files).
These . ini files are necessary to configure the runtime system of the Serie M/, for
example basic connection settings in the Serie M/ server and in the clients. Only
when all these basic configuration settings are made, the system can start up and
communicate correctly.
The settings in the Configuration project, on the other hand, affect the running Serie M/
and can be changed during runtime and brought into the system via repository
synchronization.
Resource Management in the Serie M/ 6.26 36

Conception of a workspace
3.2.2 Projects of the text application
All other projects of the text application (i.e. except the Configuration project) contain resources
for M/TEXT only. These projects are usually built using a logical hierarchy in which resources in
general projects are inherited by more specific projects.
3.2.2.1 Structure of the projects
The Serie M/ is flexible enough to accommodate all application scenarios. Each workspace looks
(rightly) different. There are two possible ways for the general workspace design:
• Manual design of all projects: Here, you create the individual resources such as templates and
models yourself and create data models, mappings and other resources. This variant offers the
greatest flexibility.
• Using the starter framework provided by kwsoft. The Starter Framework provides a good
starting point for medium to large enterprises. It is already prepared for many common use
cases and contains a large number of standard data models, models and templates. Please
contact our consulting team for more information.
3.2.2.2 The manual project setup
There are many areas to consider before starting to build the workspace. It is important to think
about all the requirements of your workspace before it is created. The following aspects should
be included in the planning with a high weighting.
• Structure of projects and project references:
You can structure the projects in the workspace according to specialist reference, according to
divisions, application areas or without any specialist reference at all. It makes sense to have a
separate project for each data supplier/business application, from which all projects supplied
by this business application inherit.
• Overlay
Which resources can/can be overlaid from specialist departments? If the use of a special
resource is mandatory (i.e. it may not be overlaid in a specialist project), reference it via an
absolute path.
• Roles and rights
Which employees and which departments in the company need which rights in the workspace?
Which files do they need access to? Are there any role dependencies? It makes sense to align
the projects with the roles of the agents to allow independent editing of resources.
• Test data can either be in a separate test data project in the workspace or in the subject-
related projects.
• Are there things to consider if regression testing is to occur later?
• Naming projects and resources:
Try to assign "long-lived" project and resource names. The name of a department may change,
but the topics of the employees tend not to. Do you find thematic names?
Speakable names are quicker for everyone to understand, abbreviations reduce file names.
Resource Management in the Serie M/ 6.26 37

Conception of a workspace
Be careful not to include umlauts or special characters in file names. Spaces
in project, folder and file names also cause problems from time to time when
dealing technically with resources from scripts, so avoid them if possible. Instead,
underscores ("_") are often used or the individual terms are separated from each
other via "CamelCase" (e.g. "FachProjekt").
• Output control
Consider the requirements for controlling and supplying the output channels at an early stage.
• The complexity and number of projects and dependencies have a direct influence on loading
times and validation processes.
In summary, every workspace is different and shaped by the technical and business
requirements. The language and culture within a company also have an impact on the
workspace, so there is no real rule that can be applied to every workspace!
A well-organized workspace follows these criteria:
• Recognizability
• Clarity
• Redundancy avoidance
• Overlapping
3.3 Recommendations on Organization and
Staging
Resource development involves creating consistent resource structures, which can be highly
complex depending on the requirements and are often closely integrated with surrounding
systems. For example, M/TEXT data mappings are precisely tailored to the input data passed by
the calling system. M/OMS also has points of interaction with surrounding systems, such as data
transfer to output channels.
The tasks involved in developing, testing, and deploying resource levels are very similar to those
in software development; for this reason, the proposed process model is based on software
development practices and uses procedures already established within the company.
Changes to resources must be tested by the developer themselves in their local Workspace
as much as possible during development. Due to the close integration of text applications
with surrounding systems, one or more integration test environments are usually created in
addition, which more or less replicate the production environment and enable the testing of
text resources and system configurations – from data delivery through document creation/
management, output processing, and archiving all the way to the output channels.
Figure 3.1. Application environments on the way from development to production
Changes to resources are gradually deployed to and tested in the environments, starting
from development and moving through to production. Corresponding changes made to
databases, data sets, or peripheral systems must be implemented simultaneously in the relevant
Resource Management in the Serie M/ 6.26 38

Conception of a workspace
environments. Finally, versions that have been approved can be deployed to the production
environment.
Each of these environments is based on the current state of resources (or the state to be tested)
and more or less replicates the target (production) environment and its systems. Test instances
are available for each environment from the Serie M/ Server and, in some cases, from the
peripheral systems. Data scenarios are also mapped as realistically as possible in the respective
environment databases. The closer the environment is to the production environment, the
more closely the processes are modeled after production, and the more peripheral systems are
included in the test runs. Resource states for each environment are maintained in corresponding
branches in the VCS.
An environment may look something like this:
Figure 3.2. Setup of an environment (schematic)
As a result, the overall picture looks something like this:
Figure 3.3. Environments (complete)
Resource Management in the Serie M/ 6.26 39

Conception of a workspace
The development environment is typically the only environment in which M/Workbench is used
for manual resource editing.
Staging to other environments is performed via the VCS using a merge process:
Figure 3.4. Passing resource changes via VCS merge
Merging is a standard method in software development for exchanging code or resource
changes between branches and is typically implemented using version control system (VCS)
techniques.
When using a distributed version control system (VCS) such as Git, this merge process
can certainly span multiple repositories by setting up a separate repository for each
stage and pushing the changes to the next stage using git push, for example.
Changes are typically deployed from one environment to the next automatically/job-driven
without any manual intervention by a developer. This ensures that the exact changes that were
tested are deployed to the next environment without further modification.
Since the development process in software development typically closely resembles
that of text-based applications, existing organizational structures and the setup of test
environments can likely be adapted from those.
For simpler text-based applications or to gain experience with staging techniques, for example,
only a few environments are used.
Figure 3.5. Examples of environments for smaller text applications
In larger text applications, additional environments are usually used:
Figure 3.6. Examples of environments for more demanding text applications
Resource Management in the Serie M/ 6.26 40