Serie M/ 6.26

Concept documentation

Release management of the
Serie M/

This manual was released at 27.04.2026

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1. The products of Serie M/ ....................................................................................................... 1
2. Release dates and compatibility ............................................................................................ 2
2.1. Annual release change ................................................................................................ 2
2.2.  GA  versions ................................................................................................................ 2
3. The structure of the release and delivery numbers ............................................................... 4
3.1. The Serie M/ delivery number ..................................................................................... 4
3.2. The version numbers of the individual products ......................................................... 4
4. Features, improvements, bugs ............................................................................................... 5
5. Software maintenance and error correction management ..................................................... 6
5.1.  Hotfixes ...................................................................................................................... 6
6.  Conclusion ............................................................................................................................. 7

Release management of the Serie M/ 6.26

iii

1. The products of Serie M/

Serie M/ consists of the two main product components M/TEXT and M/OMS, the product
component M/OMS DO as an extension of M/OMS and a number of additional modules for
special tasks. Depending on the desired artifacts and installation scenario (see installation
documentation for JEE or Quarkus), the Serie M/ product components are assembled either
classically using the AssemblyTool or via the ServiceBuilder.

• When using the AssemblyTool, the installation artifacts can be downloaded in a download
package for each release. It is available in the Downloads section of the kwsoft® Jira service
portal and in the Resources section of the kwsoft® customer portal, kwconnect.

• The ServiceBuilder automatically downloads the appropriate packages that belong to the

specified release number. You can find the ServiceBuilder in the Downloads section.

Release management of the Serie M/ 6.26

1

2. Release dates and compatibility

2.1 Annual release change

The Serie M/ receives an update once a year.

This update includes new features. In the annual release, the major release number is
incremented by one, e.g. from 6.26 to 6.27. The release date is at the beginning of April. From
this point onwards, kwsoft® makes the delivery packages for the new version available to its
customers via the download area.

The software's feature set generally remains unchanged within an annual release, so new
features are usually only made available with (annual) releases. An annual release typically
includes a few new features and, if applicable, new product components. Changes are included
in many product components and, in some cases, in interfaces, so that switching to a new annual
release (e.g., from 6.26 to 6.27) can result in anything from minimal update effort to necessary
database updates.

Note on compatibility

All Serie M/ components (clients and servers) must be completely updated for an
annual release change; the individual components are not compatible between
different annual releases.

2.2 GA versions

After the annual release in April, minor improvements and selected bug fixes are normally made
to the existing version every two to four weeks and made available as a new GA version. The GA
versions have names such as 6.26.1, 6.26.2 etc.

New GA versions are created regularly for the current release and, if required, for the
two previous releases. The current release and the two previous releases form the 3-year
maintenance interval for Serie M/.

The latest delivery of the latest GA version of a release represents the current status.

Release management of the Serie M/ 6.26

2

Release dates and compatibility

Each GA version has a version number (e.g. 6.26.2) and is made available in a delivery package
(e.g. 6.26.2.1). In justified individual cases, we provide a revised delivery package (formerly known
as a "hotfix") for a GA version, which has a newer delivery ID. In the picture this is e.g. 6.26.2.2.

Note on compatibility

Within a major release (e.g. 6.26), the Serie M/ and all interfaces remain externally
compatible, so that an update within the same minor release can be carried out at any
time.

When updating to a new GA version (e.g. from 6.26.1 to 6.26.2), the following applies
from release version 6.26 onwards:

• All server components of the new version must always be installed. A mix of server

components from different GA versions is not possible.

• It is recommended to update the clients as well (Classic Clients, M/Workbench, Java
Clients, Cmd-Line-Tools, ...). The client update can be omitted if the client and server
GA versions are compatible. Information on the minimum client version required for
a server version can be found in the release notes.

Release management of the Serie M/ 6.26

3

3. The structure of the release and
delivery numbers

3.1 The Serie M/ delivery number

Up to and including release 6.16 (release year 2025), the release numbers were
independent of the release year.

In 2026, the major release number jumps so that instead of a Serie M/ version 6.17,
a version 6.26 is released, corresponding to the year of release. The major release
numbers 17 to 25 will therefore be skipped, and the annual release change in April 2026
will be from version 6.16 to 6.26.

Each delivery of Serie M/ has a delivery number, which looks like this, for example:

6.26.2.1

The delivery number consists of the major and minor release numbers (here e.g. 6.26 and 2) and
a comprehensive counter for all deliveries (here e.g.: 1). The delivery number is identical in all
accesses available to customers for the same Serie M/ version, i.e. regardless of whether the
Serie M/ is obtained via a download package or the ServiceBuilder or whether a container is
used.

3.2 The version numbers of the individual
products

The individual products of a Serie M/ release are developed and versioned separately internally,
which is why each individual product (M/TEXT, M/OMS, M/OMS DO, M/USER, ...) has its own
internal version number.

This version number of the individual products has four digits (e.g. 6.26.0.235).

It contains the same major version number as the delivery number, followed by a 0 and a build
number.

Release management of the Serie M/ 6.26

4

4. Features, improvements, bugs
Individual changes to the software are organized by kwsoft® into issues, which form the work
units in the software development process. These are divided into three categories according to
common usage:

• A feature (new function) is a change to the software in which new functionality is integrated

into the product. A feature is usually expressed on the application interface, but can also be an
extension of an interface or a new function in the core, e.g. a new setting in the renderer.

• An improvement is a change to the software in which existing functionality is improved or

extended, e.g. to improve usability or to better map certain use cases.

• A bug (registered error) refers to a malfunction in the software. This can be, for example, a

display problem in the client in a certain situation or an error in a database script. The change
to rectify the bug is called a bugfix.

The classification of an issue into one of the categories has an impact on priority and processing
sequences. For example, only selected changes in the bug category are integrated into versions
that have already been released (in the form of a bugfix).

Release management of the Serie M/ 6.26

5

5. Software maintenance and error
correction management

The further development of the software always takes place for the next annual version, i.e. all
new features are always made available with the next annual release. Selected software changes
and bug fixes are also applied to releases that have already been released and are then included
in the next GA version of the release.

5.1 Hotfixes

Error corrections are normally included in the GA versions so that, if necessary, an update to a
new GA version is usually sufficient for customers.

Hotfixes are made available in the current GA version of a release and only for production
downtimes (without workaround option) and critical vulnerabilities. All other fixes are only
made available with a subsequent GA version.

Changes/bug fixes for which a new delivery of the current GA version is created in the event of a
hotfix are automatically included in the next GA version of the release.

Release management of the Serie M/ 6.26

6

6. Conclusion

The release strategy of Serie M/ is precisely tailored to the work processes involved in operating
the software (ITSM). The software undergoes a release change once a year in order to make new
features available to customers. In addition, both the current and the last two software versions
receive updates during the course of the year as part of software maintenance. In critical cases,
updates can also be made available ad hoc in the form of a hotfix.

Release management of the Serie M/ 6.26

7

