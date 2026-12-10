Serie M/ 6.26
User Manual
M/User ADS/LDAP
Synchronisation
This manual was released at 07.04.2026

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
1. Introduction........................................................................................................................... 1
1.1. Purpose ...................................................................................................................... 1
1.2. Functionalities............................................................................................................. 1
1.3. Prerequisites ............................................................................................................... 1
2. The Call Parameters .............................................................................................................. 3
2.1. Command line options ............................................................................................... 3
3. The XML Configuration File .................................................................................................... 4
3.1. The Sections ............................................................................................................... 4
3.2. Server Configuration ................................................................................................... 4
3.2.1. Password encryption ........................................................................................ 7
3.3. Minimal M/USER Master Data ..................................................................................... 8
3.4. Extended M/USER Master Data ................................................................................. 10
3.5. M/USER Role Definition ............................................................................................. 14
3.5.1. Public Roles .................................................................................................... 14
3.5.2. Roles (User Roles) .......................................................................................... 14
3.6. Synchronize LDAP attributes to M/USER attributes .................................................... 16
4. The XML configuration File Editor ........................................................................................ 18
4.1. Creating a project specific XML configuration file ...................................................... 18
4.2. Adjusting the XML Configuration File ........................................................................ 19
5. The Synchronization Log File ............................................................................................... 20
6. Synchronizing users with LDAP ............................................................................................ 22
6.1. How it Works ............................................................................................................ 22
M/User ADS/LDAP Synchronisation 6.26 iii

1. Introduction
1.1 Purpose
M/USER ADS/LDAP Synch reads user and role information from the Microsoft Active Directory
Server (ADS) or out of the Lightweight Directory Access Protocol (LDAP) and, from this, creates or
updates user and role assignments in M/USER.
IBM Tivoli LDAP is supported. To enable it, enter<protocol>IBM</protocol> in the
XML configuration file.
The product is designed as standalone application (jar file) – but within M/Workbench you will
find an editor to edit the configuration file (see The XML configuration File Editor).
1.2 Functionalities
The following product features are available:
• Configuration via XML file or in M/Workbench
• XML schema-based validation of the XML configuration file
• Check of roles/users against those in M/USER
• Creation/Update of users in M/USER
• Test mode to simulate synchronization
• Writing a synchronization log file
• Optional deletion and/or inactivation of users via command line option
• Optional setting of a default password
1.3 Prerequisites
1. Java Runtime Environment from version 17
2. Required entry in the file profile.properties:
installer.product= synch-muser
3. To create a synch-muser folder, the following properties must be set in the
profile.properties file:
Example for Oracle:
M/User ADS/LDAP Synchronisation 6.26 1

Introduction
synch-muser.database-driver-libs=\\\\demo-x64\\folder\\ojdbc8.jar
clientini.M/USER\ Java.Schema=mxcs
clientini.M/USER\ Java.Database=seriem
clientini.M/USER\ Java.Driver=oracle.jdbc.driver.OracleDriver
clientini.M/USER\ Java.TechnicalUser=seriem
clientini.M/USER\ Java.Server=jdbc:oracle:thin:@url
4. Connection between M/User ADS/LDAP Synch and ADS/LDAP via user/password or
anonymous user (Default) must be ensured.
By default, the LDAP/ADS server returns 1000 entries (e.g. users). In order to be
able to update more entries, adjustments may need to be made on the LDAP/ADS
server.
5. The file muser.xml (M/User ADS/LDAP Synch XML configuration file in the same path as the
application)
M/User ADS/LDAP Synchronisation 6.26 2

2. The Call Parameters
After successful assembly, you will find the call script run-sync-prod.cmd in the directory \target
\bin\synch-muser.
The call parameters are:
• SYNC for the synchronization run with a log or
• TEST, to produce just a log without a synchronization run.
Absolute path to the M\User configuration XML or just the file name, if the XML is in the same
directory. Ideally, you could assemble the call in a batch file; for this, you will need to set the class
paths for the call.
2.1 Command line options
The command line options have been replaced by options in the configuration file.
Nevertheless, they are still supported.
There are the four following options:
• -deleteMissing: users that are not found in Active Directory/LDAP are deleted (except users
specified in “preservedFromDelete“ in the configuration XML)
• -deactivateMissing: users that are not found in Active Directory/LDAP are deactivated (except
users specified in “preservedFromDelete “ in the configuration XML)
• -enableDeletionByAttribute: gives the possibility to delete users selected by an attribute or
its value (see selectForDeletion under Extended M/USER Master Data )
• log directory: directory where the synchronization.log file is stored. Default is the directory
where you call the program.
Syntax:
…MuserSyncADS_LDAPSynchronisation SYNC/TEST
[-deleteMissing/-deactivateMissing] [log directory] muser.xml
In the configuration XML there is list of loginIDs which are preserved from deletion/deactivation:
<preservedFromDelete>
<loginId>TestUserId</loginId>
<loginId>TestUserId2</loginId>
…
</preservedFromDelete>
Only one of these options can be used at runtime.
M/User ADS/LDAP Synchronisation 6.26 3

3. The XML Configuration File
M/USER ADS/LDAP Synch is configured via the XML file. This file contains the individual sections
that allocate the user data and user role memberships using ADS/LDAP attributes.
To allocate values, state the attribute name from the ADS/LDAP for the user data and public roles
and / or the search criteria for the user roles.
3.1 The Sections
Server Configuration - To configure access to ADS/LDAP and to restrict the selection of users
serverConfig who are to be sought.
Minimal M/USER Master Data - Essential to create a user
minUserData
Extended M/USER Master Data - To expand the description of a user
extendedUserData
Attributes LDAP attributes are synchronized with M/USER attributes via a
mapping.
M/USER Role Definition - To allocate pre-defined roles in M/USER
roleDefinition
The roles are added in the alphabetical order of the role
names.
M/USER Public Roles - For roles that should be assigned to all users found in ADS/LDAP
publicRoleDefiniton
3.2 Server Configuration
For access to the ADS/LDAP server, you have to state the following data:
Data for Server Configuration Explanation Example
ServerName – Hostname ADS/ URL with port number (if ldap://demo.hq.kwsoft.de/
LDAP Server available) of the ADS/LDAP
server ldap://demo.mycompany.de:389,
SearchCriteria Base DN (root nodes), from dc=hq,dc=kwsoft,dc=de
which the search within the ADS/
LDAP server will begin.
dc=kwsoft,dc=de
The highest level of a LDAP
directory structure is the base,
the so-called
"Base DN"
. A
„Base DN“
M/User ADS/LDAP Synchronisation 6.26 4

The XML Configuration File
Data for Server Configuration Explanation Example
exists generally in one of the
three forms listed below. The
following examples take into
account that we, as a company,
work with
iDevelopment
, which you can access
in the Internet under
iDevelopment.info.
GroupSearchCriteria Sub tree from which the search dc=hq,dc=kwsoft,dc=de
within the ADS/LDAP server will
begin to find user groups.
If empty user groups are tried to
be found via the SearchCriteria
entry.
Username In case the ADS/LDAP server username
demands a non-anonymous
logon, enter Username and
Password. If, however, an
anonymous logon is desired,
leave the Username and
Password parameters blank.
Password Encrypted password to log onto password
the ADS/LDAP server.
SearchFilter The anticipated results from sn=*
the ADS/LDAP server can be
restricted using search filters. In this example, only objects
containing the attribute, sn
(surname) would be retrieved.
groupSearchFilter With this parameter the group (&(objectclass=group)(Cn=*))
search results can be filtered.
For ADS, the default without the
parameter (&(objectclass=group)
(Cn=*))
For IBM, for example
(&(objectclass=groupOfNames)
(cn=*)) can be used.
deleteUnassignedRoles This entry defines that roles that True
are found in M/USER but are
not assigned to users during the
synchronization in LDAP may be
deleted.
Possible Values: True/False
Protocol Indicates whether the connection LDAP
goes to an Active Directory
Server or to LDAP
Possible Values: ADS/LDAP/IBM
groupMemberAttribute Specifies the name of Attributsname
the member attribute if
byGlobalGroup is set as the
assignment type for roles.
M/User ADS/LDAP Synchronisation 6.26 5

The XML Configuration File
Data for Server Configuration Explanation Example
UpdateMTEXTCSSERVER Indicates whether an M/TEXT CS true
Server is informed about the
changes after an update.
To be informed a user
name and a password are
required (s. UserMTEXT and
PasswordMTEXT).
Possible Values: True/False
UserMTEXT Name of the user who triggers mtextUser
the M/TEXT Server update.
passwordMTEXT Encrypted Password of the user mtextPassword
who triggers the M/TEXT Server
Update .
deleteMissing users that are not found in true|false
Active Directory/LDAP are
deleted (except users specified
in “preservedFromDelete“ in the
configuration XML)
deactivateMissing users that are not found in Active true|false
Directory/LDAP are deactivated
(except users specified in
“preservedFromDelete “ in the
configuration XML)
deleteEmptyDepartments Companies/departments without True|false
users will be deleted after
the LDAP synchronization is
executed.
userLanguageIdentifier checks the form of the language muser|java
indicator (e.g. GER vs. de_DE)
that is accepted by the
synchronization process
pageSize Optional parameter to increase True
the number of transferred
Active Directory accounts when If the entry is missing, no value is set
using Active Directory, so that or the value is -1, the default search
paged LDAP queries are also is used.
supported.
Server-Konfiguration: Beispiel
<serverName>ldap://demo.hq.kwsoft.de/</serverName>
<searchCriteria>dc=hq,dc=kwsoft,dc=de</searchCriteria>
<groupSearchCriteria>dc=hq,dc=kwsoft,dc=de</groupSearchCriteria>
<searchFilter>sn=*</searchFilter>
<username>Benutzer</username>
<password>password</password>
<deleteUnassignedRoles>false</deleteUnassignedRoles>
<protocol>LDAP</protocol>
<updateMTEXTServer>true</updateMTEXTServer>
<userMTEXT>mtextUser</userMTEXT>
<passwordMTEXT>mtextPassword</passwordMTEXT>
<deleteMissing>false</deleteMissing>
<deactivateMissing>false</deactivateMissing>
M/User ADS/LDAP Synchronisation 6.26 6

The XML Configuration File
3.2.1 Password encryption
The passwords for the ADS/LDAP connect and/or for the M/TEXT CS Server update are encrypted
via the pwcrypt.cmd tool after entering the passwords in a dialog.
You will find the tool on your installation medium under \AddOns\MTextCS\Tools\pwcrypt
\pwcrypt.cmd.
3.2.1.1 Search Filter Syntax at a Glance
In principle, the search filter syntax corresponds to the logical expression in prefix notation, in
which the logical operator comes before the argument.
The following table shows the symbols used to create filters:
Symbol Explanation
& conjunction (and, all the values in the list have to be valid)
| disjunction (or, one or several alternatives have to be valid)
! negation (not the specified value)
= equation (the same value)
~= approximation (to the specified value)
>= greater than or equal to (the specified value)
<= smaller than or equal to (the specified value)
=* presence (the entry must contain the attribute, the value is unimportant)
* wildcard character (indicates that one or more characters can occur from this position
onwards)
\ escape character (to indicate special symbols '*', '(', or ')' if these occur in an attribute
value)
Filter Examples
Search Filter Explanation
"(objectClass=*)" All objects will be retrieved
"(&(objectCategory=person)(objectClass=user)(!cn=Master))" All objects except those with the
family name „Master" will be
retrieved.
"(sn=Me*)" All objects, in which the surname
begins with "Me" will be retrieved.
"(&(objectCategory=person)(objectClass=contact)(|(sn=Miller) All objects, whose persons and
(sn=Meyer)))" contacts are "Miller" or "Meyer",
will be retrieved.
"(&(objectclass=group)(Cn=*))" The objects of all groups will be
retrieved.
M/User ADS/LDAP Synchronisation 6.26 7

The XML Configuration File
3.3 Minimal M/USER Master Data
This data constitutes the foundation for creating a user in M/USER. If the values are missing, you
will not be able to create the user and will get an error message.
It is not possible to create a sub-company or sub-department, so you can only assign a
user directly to a department at a company.
The elements of the minimal M/USER master data can contain the following attributes:
• Default – a default value can be specified in case the assigned attribute is blank or not
available.
• Overwrite – determines whether a value may be overwritten.
• Length – determines the maximal length of an entry (not changeable). Should the retrieved or
default value exceed this, you will get an error message and not be able to create the user.
• SeparatorCharacter – to create sub-companies and/or sub-departments it is possible to define
a separatorCharacter which is used to split up the found attribute value into multiple entries.
| Attributes for the | Explanation | Example |
| ------------------ | ----------- | ------- |
Minimal M/USER
Master Data
| Company | Company in M/USER.                    | default="kühn &amp; weyh" |
| ------- | ------------------------------------- | ------------------------- |
|         | The ADS default attribute is: Company | overwrite="true"          |
|         | • Default: yes                        | length="50"               |
|         | • Overwrite: yes                      | separatorCharacter="#"    |
|         | • Length: 50                          | attributename:"company"   |
• separatorCharacter (if required)
Department Department in the company in M/USER. default="Development"
|     | The ADS default attributes are: Department, | overwrite="true" |
| --- | ------------------------------------------- | ---------------- |
Department No, Division
length="50"
• Default: yes
separatorCharacter="#"
• Overwrite: yes
attributename:"department"
• Length: 50
• separatorCharacter (if required)
| LoginID | Unique user identification in M/USER. | length="50"        |
| ------- | ------------------------------------- | ------------------ |
|         | The ADS default attribute is: UID     | attributename: UID |
• Length: 50
| Name | Name of the user in M/USER.           | overwrite="true"  |
| ---- | ------------------------------------- | ----------------- |
|      | The ADS default attribute is: Surname | length="50"       |
|      | • Overwrite: yes                      | attributename: sn |
• Length: 50
DisplayName Display name of the user in M/USER. overwrite="true"
M/User ADS/LDAP Synchronisation 6.26 8

The XML Configuration File
| Attributes for the | Explanation | Example |
| ------------------ | ----------- | ------- |
Minimal M/USER
Master Data
|     | ADS default attribute is: DisplayName | length="50"       |
| --- | ------------------------------------- | ----------------- |
|     | • Overwrite: yes                      | attributename: dn |
• Length: 50
| Active | De-/Activation of the user in M/USER.           | default="true"            |
| ------ | ----------------------------------------------- | ------------------------- |
|        | There is no default value.                      | overwrite="true"          |
|        | • Default: yes (true/false)                     | length="50"               |
|        | • Overwrite: yes                                | attributename: activeUser |
|        | • Length: 50                                    | Active-value=no           |
|        | • active-value: If the indicated value for this | Inactive-value=yes        |
attribute is found the user is activated.
This setting overwrites the default and the
activation as a result of a found attribute.
• inactive-value: If the indicated value for this
attribute is found the user is deactivated.
This setting overwrites the default and the
activation as a result of a found attribute.
<company default="kühn &amp; weyh" overwrite="true" length="50"></company>
<department default="Entwicklung" overwrite="true" length="50"></department>
<loginid length="50">sn</loginid>
<name overwrite="true" length="50">sn</name>
<displayName overwrite="true" length="50">cn</displayName>
<active default="false" length="50" overwrite="true" active-value="0"
   inactive-value="1">cn</active>
Passwords can be only be assigned manually via M/USER.
M/User ADS/LDAP Synchronisation 6.26 9

The XML Configuration File
3.4 Extended M/USER Master Data
This data comprises additional information about the user. It is not mandatory and can be de-/
activated for each user without being deleted from the configuration file.
The following attributes are available for almost all elements of the extended M/USER master
data. Additional Attrbibutes can be found in the explanatory column at the corresponding
element (see table "Elements of the extended M/USER Master Data")
Attributes for the extended Explanation
M/USER Master Data
Default A default value can be specified in case the assigned attribute is blank
or not available.
Active De-/activates this value (true/false)
Blank Determines whether a value may be blank, and creates an error
message if the attribute value is blank and the option is active. In this
case, the user cannot be created (true/false).
Overwrite Determines whether a value may be overwritten.
Length Determines the maximal length of the entry (not changeable); should
the retrieved or default value exceed this, an error message will
appear.
MD5 encoded Determines whether passwords are synchronized in MD5 encoding. If
set, the recieved password will be handled as md5 encoded. If not set,
the password has to be set in plaintext in LDAP:
Truncate too long value Determines whether the value is truncated after reaching the maximal
length. If the option is not set, an error message will be displayed if
values are too long.
M/User ADS/LDAP Synchronisation 6.26 10

The XML Configuration File
| Elements of the | Explanation and Attributes | Example |
| --------------- | -------------------------- | ------- |
extended M/USER
Master Data
| Location | Location of the user in M/USER.        | default="true" |
| -------- | -------------------------------------- | -------------- |
|          | The ADS default attribute is: Location | active=”true”  |
The attributes described in the Table "Attributes for
blank=”true”
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
truncateLongValue="false"
Attributname: location
| Firstname | First name of the user in M/USER.       | default="true" |
| --------- | --------------------------------------- | -------------- |
|           | The ADS default attribute is: givenName | active=”true”  |
The attributes described in the Table "Attributes for
|     | the extended M/USER Master Data" can be assigned. | blank=”true” |
| --- | ------------------------------------------------- | ------------ |
overwrite="true"
length="50"
truncateLongValue="false"
Attributname: givenName
| RoomNumber | Room number of the user in M/USER.                    | default="true" |
| ---------- | ----------------------------------------------------- | -------------- |
|            | The ADS default attribute is: roomNumber              | active=”true”  |
|            | The attributes described in the Table "Attributes for | blank=”true”   |
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
truncateLongValue="false"
Attributname:
roomNumber
| Fax | Fax number of the user in M/USER | default="true" |
| --- | -------------------------------- | -------------- |
|     | The ADS default attribute is:    | active=”true”  |
facsimileTelephoneNumber
blank=”true”
The attributes described in the Table "Attributes for
|     | the extended M/USER Master Data" can be assigned. | overwrite="true" |
| --- | ------------------------------------------------- | ---------------- |
length="50"
truncateLongValue="false"
Attributname:
facsimilieTelephoneNumber
Telephone Telephone number of the user in M/USER default="true"
|     | The ADS default attribute is: telephoneNumber         | active=”true” |
| --- | ----------------------------------------------------- | ------------- |
|     | The attributes described in the Table "Attributes for | blank=”true”  |
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
M/User ADS/LDAP Synchronisation 6.26 11

The XML Configuration File
| Elements of the | Explanation and Attributes | Example |
| --------------- | -------------------------- | ------- |
extended M/USER
Master Data
truncateLongValue="false"
Attributname:
telephoneNumber
Language Standard language of the user in M/USER. The value default="English"
has to be given as follows: "Deutsch", English",
active=”true”
"Italiano" , etc.
blank=”true”
The ADS default attribute is: PreferredLanguage
|     | The attributes described in the Table "Attributes for | overwrite="true" |
| --- | ----------------------------------------------------- | ---------------- |
the extended M/USER Master Data" can be assigned.
length="50"
truncateLongValue="false"
Attributname:
preferredLanguage
| eMail | E-mail address of the user in M/USER                  | default="true" |
| ----- | ----------------------------------------------------- | -------------- |
|       | The ADS default attribute is: mail                    | active=”true”  |
|       | The attributes described in the Table "Attributes for | blank=”true”   |
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
truncateLongValue="false"
Attributname: mail
| Position | Position of the user in M/USER                        | default="true" |
| -------- | ----------------------------------------------------- | -------------- |
|          | There is no ADS default attribute.                    | active=”true”  |
|          | The attributes described in the Table "Attributes for | blank=”true”   |
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
truncateLongValue="false"
Attributname: position
PositionNumber Position number of the user in M/USER default="true"
|     | There is no ADS default attribute.                    | active=”true” |
| --- | ----------------------------------------------------- | ------------- |
|     | The attributes described in the Table "Attributes for | blank=”true”  |
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
truncateLongValue="false"
Attributname: PositionNo
Deletion flag gives the possibility to delete users selected by an default="true"
| selectForDeletion | attribute or its value. |     |
| ----------------- | ----------------------- | --- |
active="true"
There is no ADS default attribute.
blank="true"
The following attributes can be assigned:
M/User ADS/LDAP Synchronisation 6.26 12

The XML Configuration File
| Elements of the | Explanation and Attributes | Example |
| --------------- | -------------------------- | ------- |
extended M/USER
Master Data
|     | • value   | overwrite="true" |
| --- | --------- | ---------------- |
|     | • Default | length="50"      |
|     | • Active  | value=" "        |
• Allowed blank
| Title | Title of the user in M/USER.                          | default="true" |
| ----- | ----------------------------------------------------- | -------------- |
|       | The ADS default attribute is: Title                   | active=”true”  |
|       | The attributes described in the Table "Attributes for | blank=”true”   |
the extended M/USER Master Data" can be assigned.
overwrite="true"
length="50"
truncateLongValue="false"
Attributname: title
Password Allows to set a default password to the user. default="true"
|     | There is no ADS default attribute.                    | md5encoded="true" |
| --- | ----------------------------------------------------- | ----------------- |
|     | The attributes described in the Table "Attributes for | active=”true”     |
the extended M/USER Master Data" can be assigned.
blank=”true”
overwrite="true"
length="50"
truncateLongValue="true
"
homeFolder Allows to set a home folder for the user. default="true"
|     | There is no ADS default attribute.                    | active="true" |
| --- | ----------------------------------------------------- | ------------- |
|     | The attributes described in the Table "Attributes for | blank="true"  |
the extended M/USER Master Data" can be assigned,
overwrite="true"
except for the attribute MD5 encoded.
length="50"
truncateLongValue="false"
Attribute name:
homeFolder
M/User ADS/LDAP Synchronisation 6.26 13

The XML Configuration File
3.5 M/USER Role Definition
There are two types of roles: public roles(see Section 3.5.1, “Public Roles”) and user roles (see
Section 3.5.2, “Roles (User Roles)”).
All roles that were previously created in M/USER under the same name are available for
selection. If the roles are located in subfolders, the full path must be specified.
Example: M/USER Role Definition
The path specified here is Dedoc.test.Administration.
Note:
• Roles that do not exist in M/USER cannot be assigned; an error message will appear in
the synchronization log file.
• Roles assigned to users in M/USER but not found in the synchronization may be
deleted or kept (s. „deleteUnassignedRoles“ entry under Server Configuration).
• If you later wish to delete roles from M/USER, make sure that you have completed the
synchronization configuration first.
3.5.1 Public Roles
Allowing for the filter options, Public Roles are assigned to all users found in ADS/LDAP.
3.5.2 Roles (User Roles)
The User Roles are assigned to users according to attributes and/or their values or because the
user is part of a sample space which results from a ADS/LDAP query.
Multiple allocation of a role name will lead to the synchronization being aborted.
M/User ADS/LDAP Synchronisation 6.26 14

The XML Configuration File
Attributes for M/USER Role Explanation
Definition
By Attribute The affiliation of a user to a role is determined by the existence of an
attribute and, optionally, its value in the list of user attributes.
<roleName assignment="byAttribute"
attributeOrGroup="admin">Administrator</
roleName>
Here, the search will be based on the attribute „admin“, and all ADS/
LDAP users who have this attribute will be assigned the „Administrator“
role.
In addition, you can run a search based on a value for the attribute.
<roleName assignment="byAttribute"
attributeOrGroup="admin" value="4711">
Administrator</roleName>
Now the „Administrator“ role will be assigned only to users who have
this attribute and the value „4711“.
By Membership The affiliation of a user to a role is determined via a search for an
attribute or attributes and, optionally, its/their values. This search
is appended as a sub-search to the search filters in the server
configuration.
<roleName assignment="byMembership"
attributeOrGroup="(uid=mtb*)""> ADM-MTEXT- CS</
roleName>
Here, the restriction uid=mtb* will now be appended to the ADS/LDAP
filter, e.g. sn= (query according to name). Consequently, a search will
be run for all possible users who also appear in the crop of results of
this sub-query. Only these users are then assigned the ADM-MTEXT-CS
role.
The entries for attributeOrGroup have to be enclosed in
round brackets. Furthermore, all elements of the ADS/LDAP
filter syntax are allowed here.
In addition, you can run a search based on a value for the attribute.
<roleName assignment="byMembership"
attributeOrGroup="uid=" value="12567">ADM-
MTEXT-CS</roleName>
By GlobalGroup The affiliation of a user to a role is determined via a search for the
membership in a global group on the Active Directory Server.
<roleName assingment="byGlobalGroup"
attributeOrGroup="Domain User""> Standard
User</roleName>
Here, all groups of the Active Directory Server are retrieved and it is
checked whether the user is member of the indicated group.
M/User ADS/LDAP Synchronisation 6.26 15

The XML Configuration File
3.6 Synchronize LDAP attributes to M/USER
attributes
During the synchronization process, LDAP attributes can be synchronized with M/USER attributes
by mapping from attribute to attribute.
Based on a configured LDAP attribute value, an instance of a user-specific attribute is created for
the synchronized user.
• Only unique M/USER attribute types are supported (no lists or ranges)
• String attributes are copied directly, integer and currency attributes are converted from the
string (currency with a '.' as decimal character)
• For Boolean attributes the LDAP value must be "true" (not case-sensitive) or 1 (which is
interpreted as 'true'). "false" are all other values
• Date attributes require the usual LDAP time format (see http://tools.ietf.org/html/
rfc4517#section-3.3.13). If the conversion fails, the date format "DD.MM.YYYY" is
expected.
• When synchronizing attributes from LDAP whose value is longer than the maximum possible
value in M/USER, the user's synchronization fails. Via Truncate too long value this can be
avoided.
M/User ADS/LDAP Synchronisation 6.26 16

The XML Configuration File
<attributes>
<attribute>
fullName="Config.MText.DaemonClientJMSSubscriberId"
active= "true "
blank= "true "
convertCase= "lower">sAMAccountName</attribute>
default=""
overwrite="true"
truncateLongValue="true"
convertCase="lower"
</attribute>
</attributes>
• Values of certain attributes are converted to lowercase (convertCase)
• fullName is the M/USER Attribute and sAMAccountName is the value in the field
LDAP-Attribute.
M/User ADS/LDAP Synchronisation 6.26 17

4. The XML configuration File Editor
Within M/Workbench there is an editor specifically designed to easily edit the XML configuration
file of the M/USER ADS/LDAP synchronization program. You can use this editor to create
a specific configuration file for each project on the basis of the muser_ads-ldap-conf-
template.xml. The editor allows you to remove items – except the minimal user data.
4.1 Creating a project specific XML
configuration file
1. Select a project
2. Context menu, NEW/OTHER…/M/USER/ M/User ADS/LDAP Synchronization Configuration
Editor option
3. Click Next
The wizard is opened:
The file name muser.ads_ldap.conf.xml is proposed. (This file name is editable.)
Click Finish to open the default configuration from the muser_ads-ldap-conf-template.xml
template.
M/User ADS/LDAP Synchronisation 6.26 18

The XML configuration File Editor
The data and values correspond to the chapters that describe the XML configuration:
• Server Configuration (see Server Configuration)
• Minimale user data (see Minimal M/USER Master Data)
• Extended user data (see Extended M/USER Master Data)
• Definition of public and user roles (see M/USER Role Definition)
• Users preserved from deletion/deactivation (see Command line options)
4.2 Adjusting the XML Configuration File
Within the editor you can use the Remove button to delete selected user and role fields from the
synchronization.
The minimal user data are not allowed to be removed.
M/User ADS/LDAP Synchronisation 6.26 19

5. The Synchronization Log File
In the log file you will find all changes and errors.
Validation errors like a missing accordance between the data specified in the configuration XML
file and the supplied M/USER schema will be recorded in the synchronization log file and lead to
synchronization being aborted.
Errors like i.e. a role, which is to be assigned and is not created with the same name beforehand
in M/USER will cause an error message – but do not lead to an abort.
M/User ADS/LDAP Version is: 6.4.0.x
Begun synchronizing Active Directory / LDAP against M/User. at :
Wed Jan 30 12:10:42 CET 2013
Validating Configuration File : muser.xml
Configuration file muser.xml is valid.
Reading Configuration File: muser.xml
Reading Minimal User Data
Minimal User Data is read
Reading Role DefinitionMinimal User Data
Role Definition Data is read
Reading Public Role Definition Data
Public Role Definition Data is read.
Reading Extended User Data
Extended User Data is read
Reading Server Data
Server name is: ldap://mailer.hq.kwsoft.de
SearchCriteria is: dc=hq,dc=kwsoft,dc=de
SearchFilter is: sn=*
Username is:
Delete Unassigned Roles is: active
Protocol is: ADS
Update MTEXT is: active
User MTEXT CS is: 3084
Server Data is read.
Configuration File: muser.xml is read.
Connecting to Active Directory/LDAP Server with URL: ldap://mailer.hq.kwsoft.de
Successfully connected to the Active Directory/LDAP Server.
Connecting to M/User
Connected to M/User
Retrieving all roles from to M/User
Retrieved all roles from to M/User
Retrieving all users from to M/User
Retrieved all users from to M/User
Validating Roles
Role :M/TEXT exists in M/User.
Role :OMS exists in M/User.
Role :Administrator exists in M/User.
Role :Abteilungsleiter exists in M/User.
Public Role: Azubis exists in M/User.
Validated Roles
Searching Global Groups from Active Directory/LDAP.
Total number of GlobalGroups found : 0
Finished searching Global Groups from Active Directory/LDAP.
Searching Active Directory/LDAP for all user data.
Minimal User Data found ---------------------------
Login ID: Abel
Name: Abel
Company : suva
Department :test
Display name :Bernd Abel
Active : true
Extended User Data found-------------------------
Location : Zentrale
Firtsname : Bernd
M/User ADS/LDAP Synchronisation 6.26 20

The Synchronization Log File
Room Number :
Fax : 0761-885266
Telephone : 255
Language :Italiano
eMail :b.abel@kwsoft.de
Position :null
Position Number :null
Tile : null
Start M/User : false
Home folder : /home/kw3016
Roles found-----------------------------
Role name : Azubis
Role name : Administrator
Role name : Administrator
.
.
.
Total number of Users found : 191
Finished searching Active Directory/LDAP for all user.
Validating Users
User with Login ID : Abel already exists in M/User, User data will be updated.
Updating User: Abel
DisplayName - Matthias Abel / Bernd Abel
FirstName - Matthias / Bernd
Telephone - / 255
Email - vertrieb-bayern@kwsoft.de / b.abel@kwsoft.de
Attribute HomeFolder - /home/mtb_3038 / /home/kw3016
Updated User: Abel
.
.
.
Found : 176 existing Users.
Found : 0 new Users.
Found : 15 invalid Users.
Updated : 132 existing users.
Deleted : 0 missing Users.
Validated Users
Updating M/TEXT CS Server
Successfully updated M/TEXT CS Server
Finished synchronizing Active Directory / LDAP against M/User. at : Wed Jan 30
12:10:45 CET 2013
Total time taken for synchronization was : 2897 ms.
M/User ADS/LDAP Synchronisation 6.26 21

6. Synchronizing users with LDAP
M/USER Java is an essential prerequisite for the synchronization of ADS/LDAP with
M/USER.
To notify an M/TEXT server about the user changes, the entries for MTEXTServer and MTextClient
are also necessary. These are in the configuration file SERVER.INI as follows:
[M/USER Java]
Database=Oracle
Server=jdbc:oracle:oci:@demo
Driver=oracle.jdbc.driver.OracleDriver
TechnicalUser=teambridge
TechnicalPassword=M/TEXT encoded user password oder
PasswordFile=C:\M\Files\muserJava.pwd *
schema=wie für M/USER, nur bei DB2 notwendig
These entries are necessary for the notification of the M/TEXT server:
MTextClient|ActivationServer|Communication|EJB]
ProviderUrl=jnp://<mtext cs server>:port
[MTextServer|Notification|ClientEJB]
ProviderUrl=jnp://<mtext cs server>:port
[MTextServer|Notification|Sender]
ProviderUrl=jnp://<mtext cs server>:port
If an M/USER Java password file (*.pwd) is to be used instead of an encrypted password
(TechnicalPassword), this must be created beforehand. How to create this file is
described in the chapter "The MUser Hash tool" in the manual 'Serie M/ Tools'.
6.1 How it Works
1. The data specified in the configuration XML file is first checked against the supplied M/USER
schema. Any validation errors will be recorded in the synchronization log file and lead to
synchronization being aborted.
2. The data from the validated configuration file is now imported into the subdivided sections.
3. Connection to the current M/USER. All roles and users will be read.
4. First, the section of the public roles and user roles will be imported and checked against
those in M/USER. Roles, which exist under the same name in M/USER, will be considered
valid and can be assigned to the found users during synchronization. Invalid roles will be
noted in the synchronization log file, but will lead to the procedure being aborted.
5. A connection will be made to the ADS/LDAP server.
6. The user data will be processed in the order in which they are found in ADS/LDAP. First, the
„minimal user master data“ will be sought. Users, who do not fulfil this criteria will be noted
and cannot be synchronised.
7. Next the „extended user master data“ will be sought. If these are not available the
procedure will continue. If the missing value has been assigned to a mandatory field, the
user will marked as invalid and cannot be synchronised.
8. After a successful check of the users, the valid users will be assigned the valid roles.
M/User ADS/LDAP Synchronisation 6.26 22

Synchronizing users with LDAP
9. The M/USER changes are announced to all applications that are concerned.
Synchronization is complete and all the executed operations and errors have been entered in the
log file.
M/User ADS/LDAP Synchronisation 6.26 23