Serie M/ 6.26

Concept documentation

Serie M/ - Staging and
deployment

This manual was released at 02.04.2026

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1.  Introduction ........................................................................................................................... 1
2. Management of resources ..................................................................................................... 2
2.1. The resource development process ............................................................................ 2
2.2. Connection of the Serie M/ resource state with the VCS .............................................. 2
2.3. Recommendations for organization and staging ......................................................... 3
3. Resource deployment ............................................................................................................ 6
3.1. Rule-based deployment .............................................................................................. 6
3.2. Automated deployment .............................................................................................. 6
3.3. Manual deployment .................................................................................................... 7
3.4. Releasing resources for deployment ........................................................................... 7
3.4.1.  Manual  release ................................................................................................ 7
3.4.2. Automated release via workflow ...................................................................... 8
4.  Conclusion ............................................................................................................................. 9

Serie M/ - Staging and deployment 6.26

iii

1. Introduction

In the Serie M/ CCM system, all resources (templates, models, enclosures, graphics, fonts, etc.)
are stored in a version control system (VCS) at the time of resource creation and resource
maintenance (development process). Serie M/ is connected to the VCS via standard connectors
and is therefore completely independent of the specific VCS. The version control functionality
(creating a new version, version history and version comparison, comments, etc.) is seamlessly
integrated into M/Workbench by using the Eclipse connectors. The versioning of resources is
achieved entirely via the VCS and its standard functions. In the runtime system (integration,
test, pre-production, production environment), the resources are versioned in the underlying
database.

Resource deployment (transport from development via the stages to production) takes place
via "repository synchronization". This can be triggered manually via M/Workbench or
automatically by a controlling system. Rule-based deployment can be implemented on
the basis of the VCS functions, for example by triggering repository synchronization via commit
triggers.

The release of resources for deployment takes place organizationally via a VCS branch, which
contains the changes to be released and is checked into the corresponding environment via
version control with the help of a merge.

Serie M/ - Staging and deployment 6.26

1

2. Management of resources

Various resources are managed in the resource store of the Serie M/ server. These are the
"components" on which the subsequent document generation is based, e.g. document
templates, models, graphics, fonts, but also configuration settings for the M/TEXT server
(mtext.conf.xml) or for M/OMS (moms.conf.xml). Taken together, these resources form a
consistent state that is loaded from the resource store for configuration, metadata management
and document creation in the Serie M/ runtime system.

Depending on the area of application, resources may need to be changed frequently. The
process of resource development and modification is therefore an important core process when
using a Serie M/ system.

2.1 The resource development process

The process of developing text applications is similar to the development of program source
code. There are one or more text administrators who work on the text resources, test them and
then commit them to a consistent state. The deployment process for text applications is also
roughly the same as for program source code.

In addition, the text administrators each edit and test a specific related set of resources in their
local working directory (workspace) (organizationally delimited if necessary). Several independent
changes can be made at the same time. When the work is completed, the changes to the
resources are transferred (checked in) to a version control system (VCS) such as Git or SVN.

In this way, there is always a consistent state of all resources in the VCS, as the collaboration of
different developers is synchronized via the VCS.

When using a VCS, the usual tools and working methods used in development can be applied,
including the merging of resources, but especially the use of branches - both for the overlapping
development of different features and for mapping independent development strands (e.g.
development, test, production).

When working with the VCS in the various environments (development, test, production), a
resource state is ultimately created that is synchronized with the Serie M/ server (deployment).

2.2 Connection of the Serie M/ resource
state with the VCS

During the work of the text administrators, new states are constantly created in the VCS that
represent the intermediate results of the work. Once a bundle of resource changes and tests has
been completed in M/Workbench, the state to be tested can be synchronized (deployed) from
the VCS to the Serie M/ server.

The process of transferring resources from the VCS to the resource store of a Serie M/ server
is called repository synchronization. Repository synchronization transfers a complete resource
status from a branch in the VCS to the Serie M/ resource store or compares them with each
other.

Serie M/ - Staging and deployment 6.26

2

Management of resources

Any branch can be used as the source in the version control system for repository
synchronization. In this way, the procedure offers great flexibility when setting up the
development, testing and deployment processes.

The VCS branch that serves as the source for synchronization is the "resource master". This
ensures that the activated resource status is available as a revision in the VCS, which was used
for testing by the developer in M/Workbench, among others.

The trigger/time of the repository synchronization can be selected when setting up the system
depending on the requirements of the corresponding environment.

2.3 Recommendations for organization and
staging

During resource development, consistent resource statuses are created, which can be
very complex depending on the requirements and are sometimes strongly interlinked with
surrounding systems. For example, M/TEXT data mappings are precisely matched to input data
that is transferred by the calling system. There are also points of contact with surrounding
systems in M/OMS, such as data transfer to the output channels.

The tasks that arise for the development, testing and production implementation of resource
statuses are very similar to those in software development, which is why the proposed process
model is borrowed from software development and uses established procedures within the
company.

Resource changes must be tested as far as possible during development by the developers
themselves in their local workspace. Due to the strong interlocking of text applications with the
surrounding systems, one or more additional integration test environments are usually created,
which more or less map the productive environment and enable the testing of text resources and
system configurations from data delivery to document creation/management, output processing,
archiving and output channels.

Resource changes are gradually introduced and tested in the respective environments from
development to production. Corresponding changes that are made to databases, data situations
or peripheral systems must be carried out simultaneously in the corresponding environments.
Finally, successfully tested versions can be imported into the production environment.

Each environment is based on a current resource status to be tested and more or less maps the
target (production) environment with its systems. Test instances of the Serie M/ server and some

Serie M/ - Staging and deployment 6.26

3

Management of resources

of the peripheral systems are available for each environment. Data situations are also mapped
as realistically as possible in the respective environment databases. The closer the environment
is to the production environment, the closer the processes are to production and the more
peripheral systems are included in the test runs. Resource statuses for each environment are
kept in corresponding branches in the VCS.

Staging in other environments is carried out via the VCS using a merge process:

Figure 2.1. Staging process with merge procedure

If hotfixes are required in a production-related environment (or the production environment
itself), the changes are transported back to the development environment using the merge
process.

Figure 2.2. Merge procedure for importing a hotfix

The merge is a standard method in software development for exchanging code or resource
changes between branches and is usually implemented using VCS techniques.

When using a decentralized VCS, this merge process can also extend across different repositories
by setting up a separate repository for each stage and pushing the changes to the next stage, for
example.

Serie M/ - Staging and deployment 6.26

4

Management of resources

As the development process in software development is usually very similar to the development
of text applications, an existing organizational structure and the setup of test environments can
possibly be adopted from there.

Serie M/ - Staging and deployment 6.26

5

3. Resource deployment

3.1 Rule-based deployment

Rule-based deployment can be implemented on the basis of the VCS functions by triggering
repository synchronization in the background, e.g. via commit triggers (see also chapter
"Automated deployment").

3.2 Automated deployment

The transfer of changes from one environment to the next is usually automatic or job-controlled
via repository synchronization without manual intervention by a developer. This ensures that
exactly the tested changes are transferred to the next environment without further modification.

Resource statuses in the VCS are identified via commits, branches, tags and/or revisions,
depending on the type of VCS.

Technically, the repository synchronization runs on the Serie M/ server. It is triggered either via
M/Workbench, the repository synchronization tool or the Java activation API. It can also be job-
related, e.g. controlled by a workflow:

Figure 3.1. Workflow-controlled repository synchronization (here using the example of a Redmine/Jira
workflow)

The actual repository synchronization, i.e. the check-out of resources from the VCS to the
synchronization workspace, is carried out via a server-side synchronization script that is adapted
to the respective version control system and the desired infrastructure. Templates are available
for the most common version control systems.

The synchronization service usually receives the fully qualified branch or tag name from
the caller as a parameter. This can be entered in the repository synchronization dialog in
M/Workbench or passed as a parameter via the repository synchronization tool or the Java
activation API.

Serie M/ - Staging and deployment 6.26

6

Resource deployment

3.3 Manual deployment

In the development environment, the synchronization process is usually triggered manually
via the M/Workbench, while in the production environment it is usually job-controlled or
automatically activated. For manual synchronization, the permitted template creator selects the
"Repository synchronization" menu item in the M/Workbench.

The checked-in resources are then compared with the selected and connected runtime
environment and synchronized if necessary.

Figure 3.2. Triggering manual repository synchronization (here for the "kw-REDpaper" runtime
environment)

3.4 Releasing resources for deployment

The release of templates or text models for deployment is based on the underlying version
management system and the respective configuration.

3.4.1 Manual release

The resource can be released, for example, by checking it in or tagging it.

Serie M/ - Staging and deployment 6.26

7

Resource deployment

Figure 3.3. Release of a resource by commit

3.4.2 Automated release via workflow

The release can also be carried out by a workflow from the task control system, which triggers
the deployment process automatically in the background.

Figure 3.4. Release of a resource via workflow (here using the example of a Redmine/Jira workflow)

Serie M/ - Staging and deployment 6.26

8

4. Conclusion

In the Serie M/, the staging and deployment processes are mapped and implemented in the
M/Workbench using version control. Different staging environments can be maintained in
the VCS in the form of branches. The various environments are updated to the status of the
respective branch via repository synchronization. The deployment process can be manual or
automated, whereby workflow methodology can also be used.

By connecting the VCS, its range of functions is available in the M/Workbench, which means that
the staging and deployment methods can be adapted to those of your company (including rule-
based).

Serie M/ - Staging and deployment 6.26

9

