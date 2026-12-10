Serie M/ 6.26
Serie M/ 6.16 Logging
This manual was released at 01.04.2026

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
1. Serie M/ Logging with kwsoft-logging-6.16 ............................................................................. 1
1.1. General problem ......................................................................................................... 1
1.2. Supported Appenders................................................................................................. 1
1.3. Supported Filters ........................................................................................................ 3
1.4. Supported Layouts ...................................................................................................... 4
1.5. Options for Legacy Appenders .................................................................................... 4
1.5.1. Legacy ConsoleAppender ................................................................................. 4
1.5.2. Legacy NullAppender ....................................................................................... 5
1.5.3. Legacy FileAppender ........................................................................................ 5
1.5.4. Legacy SMTPAppender ..................................................................................... 6
1.5.5. Legacy RollingFileAppender .............................................................................. 7
1.5.6. Legacy DailyRollingFileAppender ...................................................................... 8
1.5.7. Legacy ConcurrentFileAppender ....................................................................... 9
1.5.8. Legacy ConcurrentRollingFileAppender ............................................................ 9
1.5.9. Legacy ConcurrentDailyRollingFileAppender ..................................................... 9
1.6. Supported options for other Appenders ................................................................... 10
1.6.1. GelfLogAppender........................................................................................... 10
1.6.2. FileAppender .................................................................................................. 12
1.6.3. RollingFileAppender ....................................................................................... 12
1.6.4. RollingRandomAccessFileAppender ................................................................ 13
1.6.5. RandomAccessFileAppender........................................................................... 14
1.6.6. ConsoleAppender ........................................................................................... 15
1.6.7. NullAppender ................................................................................................. 16
1.6.8. SmtpAppender............................................................................................... 16
1.6.9. HttpAppender................................................................................................ 17
1.6.10. JmsAppender ................................................................................................ 18
1.7. Supported options for Filters .................................................................................... 19
1.7.1. DenyAllFilter ................................................................................................... 19
1.7.2. Legacy LevelMatchFilter .................................................................................. 19
1.7.3. LevelMatchFilter............................................................................................. 20
1.7.4. Legacy LevelRangeFilter .................................................................................. 20
1.7.5. LevelRangeFilter ............................................................................................. 21
1.7.6. Legacy StringMatchFilter ................................................................................ 21
1.7.7. StringMatchFilter............................................................................................ 21
1.7.8. Legacy LevelFilter ........................................................................................... 22
1.7.9. RegexFilter ..................................................................................................... 22
1.7.10. ThresholdFilter ............................................................................................. 23
1.8. Supported options for Layouts ................................................................................. 23
1.8.1. PatternLayout................................................................................................. 23
1.8.2. JsonLayout...................................................................................................... 24
1.8.3. Legacy JsonLayout .......................................................................................... 24
1.8.4. Legacy PatternLayout ..................................................................................... 25
1.8.5. Legacy SimpleLayout ...................................................................................... 25
2. Examples............................................................................................................................. 27
2.1. Time Based RollingFileAppender from the kwsoft package ........................................ 27
2.2. Time Based RollingFileAppender from log4j2 ............................................................ 28
2.3. Time Based Rolling Policy RollingFileAppender from log4j2 ....................................... 29
2.4. Size Based RollingFileAppender from the kwsoft package ......................................... 30
2.5. Size Based RollingFileAppender from log4j2 .............................................................. 31
2.6. ThresholdFilter.......................................................................................................... 32
2.7. LevelRangeFilter........................................................................................................ 33
2.8. StringMatchFilter....................................................................................................... 34
2.9. JsonTemplateLayout.................................................................................................. 35
2.10. HTTP Layout........................................................................................................... 36
Serie M/ 6.16 Logging 6.26 iii

Serie M/ Logging with kwsoft-logging-6.16
1. Serie M/ Logging with kwsoft-logging-6.16
1.1 General problem
The old implementation in kwsoft-logging-2.1 was based on Apache log4j-1.2. With this solution it was possible to configure almost everthing that
is available in log4j-1.2 because constructors and setters could be called via reflection. The new implementation in kwsoft-logging-6.16 is based on
Apache log4j2. With this version it is not possible to configure the logging framework by calling constructors and setters via reflection because those
methods are not public anymore.
The configuration needs to be done via the published factory methods. For this reason only a subset of the log4j2 functionality is available in kwsoft-
logging-6.16 (the mapping from ini entries to the necessary factory calls needs to be implemented specifically for each supported Logger, Appender,
Filter, ...). For compatibility reasons a lot of the classes available in log4j-1.2 is also available in kwsoft-logging-6.16. Most of this functionality is mapped
to components available in log4j2.
More about the logging configuration of the Serie M/ can be found in the manual "Serie M/ Configuration Files" in the chapter "Serie M/
Logging Configuration".
1.2 Supported Appenders
| Class                                     | Source    | Comment |
| ----------------------------------------- | --------- | ------- |
| org.apache.log4j.ConsoleAppender          | log4j 1.2 |         |
| org.apache.log4j.DailyRollingFileAppender | log4j 1.2 |         |
| org.apache.log4j.FileAppender             | log4j 1.2 |         |
|                                           | log4j 1.2 |         |
org.apache.log4j.varia.NullAppender
| org.apache.log4j.RollingFileAppender | log4j 1.2 |     |
| ------------------------------------ | --------- | --- |
| org.apache.log4j.net.SMTPAppender    | log4j 1.2 |     |
Serie M/ 6.16 Logging 6.26 1

Serie M/ Logging with kwsoft-logging-6.16
Class Source Comment
de.kwsoft.logging.appender.ConcurrentDailyRollingFileAppender kwsoft Own implementation derived from
org.apache.log4j.FileAppender.
de.kwsoft.logging.appender.ConcurrentFileAppender kwsoft Own implementation derived from
org.apache.log4j.FileAppender.
de.kwsoft.logging.appender.ConcurrentRollingFileAppender kwsoft Own implementation derived from
org.apache.log4j.FileAppender.
de.kwsoft.logging.appender.ConsoleAppender kwsoft Unchanged extension of
org.apache.log4j.ConsoleAppender.
de.kwsoft.logging.appender.DailyRollingFileAppender kwsoft Unchanged extension of
org.apache.log4j.
DailyRollingFileAppender.
de.kwsoft.logging.appender.FileAppender kwsoft Unchanged extension of
org.apache.log4j.FileAppender.
de.kwsoft.logging.appender.RollingFileAppender kwsoft Unchanged extension of
org.apache.log4j.
RollingFileAppender.
de.kwsoft.logging.appender.SMTPAppender kwsoft Unchanged extension of
org.apache.log4j.net.SMTPAppender.
de.kwsoft.logging.appender.rolling.ConcurrentDailyRollingFileAppender kwsoft Improved own
implementation derived from
org.apache.log4j.FileAppender.
org.apache.logging.log4j.core.appender.FileAppender log4j 2
org.apache.logging.log4j.core.appender.RollingFileAppender log4j 2
org.apache.log4j.rolling.RollingFileAppender log4j 2
org.apache.logging.log4j.core.appender.ConsoleAppender log4j 2
org.apache.logging.log4j.core.appender.NullAppender log4j 2
org.apache.logging.log4j.core.appender.SmtpAppender log4j 2
org.apache.logging.log4j.core.appender.HttpAppender log4j 2
org.apache.logging.log4j.core.appender.RandomAccessFileAppender log4j 2
Serie M/ 6.16 Logging 6.26 2

Serie M/ Logging with kwsoft-logging-6.16
| Class | Source  | Comment |
| ----- | ------- | ------- |
|       | log4j 2 |         |
org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppender
org.apache.logging.log4j.core.appender.mom.JmsAppender log4j 2
org.apache.logging.log4j.core.appender.SyslogAppender log4j 2
|     | logstash- |     |
| --- | --------- | --- |
biz.paluch.logging.gelf.log4j2.GelfLogAppender
gelf-1.15.0.jar
1.3 Supported Filters
| Class                                    | Source    | Comment |
| ---------------------------------------- | --------- | ------- |
| org.apache.log4j.varia.DenyAllFilter     | log4j 1.2 |         |
| org.apache.log4j.varia.LevelMatchFilter  | log4j 1.2 |         |
| org.apache.log4j.varia.LevelRangeFilter  | log4j 1.2 |         |
| org.apache.log4j.varia.StringMatchFilter | log4j 1.2 |         |
de.kwsoft.logging.filter.DenyAllFilter kwsoft Unchanged extension of
org.apache.log4j.varia.
DenyAllFilter.
de.kwsoft.logging.filter.LevelFilter kwsoft Own implementation which denies all
events with a lower level.
| de.kwsoft.logging.filter.LevelMatchFilter | kwsoft |     |
| ----------------------------------------- | ------ | --- |
| de.kwsoft.logging.filter.LevelRangeFilter | kwsoft |     |
org.apache.logging.log4j.core.filter.LevelMatchFilter log4j 2
org.apache.logging.log4j.core.filter.LevelRangeFilter log4j 2
org.apache.logging.log4j.core.filter.StringMatchFilter log4j 2
|     | log4j 2 |     |
| --- | ------- | --- |
org.apache.logging.log4j.core.filter.DenyAllFilter
| org.apache.logging.log4j.core.filter.RegexFilter | log4j 2 |     |
| ------------------------------------------------ | ------- | --- |
org.apache.logging.log4j.core.filter.ThresholdFilter log4j 2
Serie M/ 6.16 Logging 6.26 3

Serie M/ Logging with kwsoft-logging-6.16
1.4 Supported Layouts
| Class | Source | Comment |
| ----- | ------ | ------- |
org.apache.log4j.EnhancedPatternLayout log4j 1.2 Simply mapped to the new PatternLayout.
Patterns might not work identically.
|     | log4j 1.2 |     |
| --- | --------- | --- |
org.apache.log4j.PatternLayout
| org.apache.log4j.SimpleLayout | log4j 1.2 |     |
| ----------------------------- | --------- | --- |
de.kwsoft.logging.layout.EnhancedPatternLayout kwsoft Simply mapped to the new PatternLayout.
Patterns might not work identically.
de.kwsoft.logging.layout.PatternLayout kwsoft Unchanged extension of
org.apache.log4j.PatternLayout.
|     | kwsoft | Unchanged extension of |
| --- | ------ | ---------------------- |
de.kwsoft.logging.layout.SimpleLayout
org.apache.log4j.SimpleLayout.
| org.apache.logging.log4j.core.layout.PatternLayout | log4j 2 |                             |
| -------------------------------------------------- | ------- | --------------------------- |
|                                                    | log4j 2 | Requires Jackson libraries. |
org.apache.logging.log4j.core.layout.JsonLayout
de.kwsoft.logging.layout.LegacyJsonLayout kwsoft Simple clone of the logstash JSON layout
(net.logstash.log4j.JSONEventLayoutV1).
Currently not configurable.
org.apache.logging.log4j.layout.template.json.JsonTemplateLayout log4j 2
1.5 Options for Legacy Appenders
1.5.1 Legacy ConsoleAppender
•
org.apache.log4j.ConsoleAppender
• de.kwsoft.logging.appender.ConsoleAppender
Serie M/ 6.16 Logging 6.26 4

Serie M/ Logging with kwsoft-logging-6.16
1.5.1.1 Options
| Option | Supported | Comment                                          |
| ------ | --------- | ------------------------------------------------ |
| follow | Yes       | Determines whether Appender honors System.out or |
System.err reassignments made after configuration.
| target   | Yes | System.out or System.err                     |
| -------- | --- | -------------------------------------------- |
| encoding | No  | In log4j2 the encoding is set in the layout. |
|          | Yes |                                              |
immediateFlush
| threshold | No  | Already not supported in kwsoft-logging-2.1. |
| --------- | --- | -------------------------------------------- |
1.5.2 Legacy NullAppender
• org.apache.log4j.varia.NullAppender
Fully supported
1.5.3 Legacy FileAppender
• org.apache.log4j.FileAppender
• de.kwsoft.logging.appender.FileAppender
1.5.3.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| append | Yes       |         |
Serie M/ 6.16 Logging 6.26 5

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
bufferedIO
| bufferSize | Yes |                                              |
| ---------- | --- | -------------------------------------------- |
| file       | Yes |                                              |
|            | No  | In log4j2 the encoding is set in the layout. |
encoding
| immediateFlush | Yes |                                              |
| -------------- | --- | -------------------------------------------- |
| threshold      | No  | Already not supported in kwsoft-logging-2.1. |
1.5.4 Legacy SMTPAppender
• org.apache.log4j.net.SmtpAppender
• de.kwsoft.logging.appender.SMTPAppender
1.5.4.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
bcc
| bufferSize | Yes |                                            |
| ---------- | --- | ------------------------------------------ |
| cc         | Yes |                                            |
|            | No  | Used to define a TriggeringEventEvaluator. |
evaluator
| from | Yes |     |
| ---- | --- | --- |
locationInfo No Set to false by default, which means that no attempts
will be made to extract the LocationInfo associated with
the event.
| replyTo | Yes |     |
| ------- | --- | --- |
Serie M/ 6.16 Logging 6.26 6

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment                                                |
| ------ | --------- | ------------------------------------------------------ |
|        | No        | If true, all buffered logging events are sent when the |
sendOnClose
appender is closed.
| smtpDebug | Yes |     |
| --------- | --- | --- |
|           | Yes |     |
smtpHost
| smtpPassword | Yes |     |
| ------------ | --- | --- |
| smtpPort     | Yes |     |
|              | Yes |     |
smtpProtocol
| smtpUsername | Yes |                                              |
| ------------ | --- | -------------------------------------------- |
| subject      | Yes |                                              |
| to           | Yes |                                              |
| threshold    | No  | Already not supported in kwsoft-logging-2.1. |
1.5.5 Legacy RollingFileAppender
•
org.apache.log4j.RollingFileAppender
• de.kwsoft.logging.appender.RollingFileAppender
Compatibility violation: If this appender was already used in kwsoft-logging based on log4j1, please check whether the behavior is exactly the
same, as the implementation is now mapped to the new log4j2 rolling file appender.
1.5.5.1 Options
| Option         | Supported | Comment |
| -------------- | --------- | ------- |
| file           | Yes       |         |
| maxBackupIndex | Yes       |         |
Serie M/ 6.16 Logging 6.26 7

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment                               |
| ------ | --------- | ------------------------------------- |
|        | Yes       | Setter with parameter of type string. |
maxFileSize
maximumFileSize Yes Setter with numeric parameter of type long.
| append | Yes |     |
| ------ | --- | --- |
|        | Yes |     |
bufferedIO
| bufferSize     | Yes |                                              |
| -------------- | --- | -------------------------------------------- |
| encoding       | No  | In log4j2 the encoding is set in the layout. |
| immediateFlush | Yes |                                              |
| threshold      | No  | Already not supported in kwsoft-logging-2.1. |
Attention: The numbering of the files is different! For maxBackupIndex=3 the following numbering of the files applies from the most recent to the
oldest:
• With log4j-1.2: rolling.log, rolling.log.1, rolling.log.2, rolling.log.3
• With log4j2: rolling.log, rolling.log.3, rolling.log.2, rolling.log.1
1.5.6 Legacy DailyRollingFileAppender
• org.apache.log4j.DailyRollingFileAppender
• de.kwsoft.logging.appender.DailyRollingFileAppender
1.5.6.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
dataPattern Yes With automatic conversion of the date pattern to the
format used in log4j2.
Serie M/ 6.16 Logging 6.26 8

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
file
| append     | Yes |     |
| ---------- | --- | --- |
| bufferedIO | Yes |     |
|            | Yes |     |
bufferSize
| encoding       | No  | In log4j2 the encoding is set in the layout. |
| -------------- | --- | -------------------------------------------- |
| immediateFlush | Yes |                                              |
| threshold      | No  | Already not supported in kwsoft-logging-2.1. |
1.5.7 Legacy ConcurrentFileAppender
•
de.kwsoft.logging.appender.ConcurrentFileAppender
For options see Section 1.5.3, “Legacy FileAppender”.
1.5.8 Legacy ConcurrentRollingFileAppender
• de.kwsoft.logging.appender.ConcurrentRollingFileAppender
For options see Section 1.5.5, “Legacy RollingFileAppender”.
1.5.9 Legacy ConcurrentDailyRollingFileAppender
• de.kwsoft.logging.appender.ConcurrentDailyRollingFileAppender
• de.kwsoft.logging.appender.rolling.ConcurrentDailyRollingFileAppender
Serie M/ 6.16 Logging 6.26 9

Serie M/ Logging with kwsoft-logging-6.16
For options see Section 1.5.6, “Legacy DailyRollingFileAppender”.
1.6 Supported options for other Appenders
1.6.1 GelfLogAppender
• biz.paluch.logging.gelf.log4j2.GelfLogAppender
1.6.1.1 Options
| Option | Supported | Comment               |
| ------ | --------- | --------------------- |
|        | Yes       | Only mandatory entry. |
host
| port               | Yes | Default is 12201.                        |
| ------------------ | --- | ---------------------------------------- |
| version            | Yes | GELF Version 1.0 or 1.1. Default is 1.0. |
| maximumMessageSize | Yes | Default is 8192.                         |
| extractStackTrace  | Yes | Default is false.                        |
| filterStackTrace   | Yes | Default is false.                        |
| facility           | Yes | Default is logstash-gelf.                |
|                    | Yes | Default is false.                        |
mdcProfiling
| includeFullMdc   | Yes | Default is false. |
| ---------------- | --- | ----------------- |
| ignoreExceptions | Yes | Default is true.  |
|                  | Yes |                   |
additionalFieldTypes
| originHost | No  | Set by this implementation to |
| ---------- | --- | ----------------------------- |
InetAddress.getLocalHost().getHostName().
Serie M/ 6.16 Logging 6.26 10

Serie M/ Logging with kwsoft-logging-6.16
Option Supported Comment
patternFields Yes Name of a section with additional pattern fields, see
example.
literalFields Yes Name of a section with additional literal fields, see
example.
mdcFields Yes Name of a section with additional MDC fields, see
example.
1.6.1.2 Example
[Logging|Appender|gelfAppender]
class=biz.paluch.logging.gelf.log4j2.GelfLogAppender
[Logging|Appender|gelfAppender|options]
Host=udp:localhost
Port=12201
Version=1.1
MaximumMessageSize=8192
;AdditionalFieldTypes=fieldName1=String,fieldName2=long,fieldName3=Long,fieldName4=double,fieldName5=Double,
fieldName6=discover
PatternFields=patternFields
LiteralFields=literalFields
MdcFields=mdcFields
[Logging|Fields|patternFields]
timestamp=%d{dd MMM yyyy HH:mm:ss,SSS}
level=%level
simpleLoggerName=%c{1}
loggerName=%c
server=%host
server.fqdn=%host{fqdn}
[Logging|Fields|literalFields]
greetings=Hello
[Logging|Fields|mdcFields]
mdc1=mdcValue
Serie M/ 6.16 Logging 6.26 11

Serie M/ Logging with kwsoft-logging-6.16
1.6.2 FileAppender
• org.apache.logging.log4j.core.appender.FileAppender
1.6.2.1 Options
| Option         | Supported | Comment |
| -------------- | --------- | ------- |
| append         | Yes       |         |
| createondemand | Yes       |         |
|                | Yes       |         |
filegroup
| filename        | Yes |     |
| --------------- | --- | --- |
| fileowner       | Yes |     |
| filepermissions | Yes |     |
| locking         | Yes |     |
| bufferedio      | Yes |     |
| buffersize      | Yes |     |
|                 | Yes |     |
immediateflush
| layout | Yes |     |
| ------ | --- | --- |
| filter | Yes |     |
1.6.3 RollingFileAppender
•
org.apache.logging.log4j.core.appender.RollingFileAppender
Serie M/ 6.16 Logging 6.26 12

Serie M/ Logging with kwsoft-logging-6.16
1.6.3.1 Options
| Option         | Supported | Comment |
| -------------- | --------- | ------- |
| append         | Yes       |         |
| createondemand | Yes       |         |
|                | Yes       |         |
filegroup
| filename  | Yes |     |
| --------- | --- | --- |
| fileowner | Yes |     |
|           | Yes |     |
filepattern
| filepermissions | Yes |     |
| --------------- | --- | --- |
| locking         | Yes |     |
| policy          | Yes |     |
| strategy        | Yes |     |
| bufferedio      | Yes |     |
| buffersize      | Yes |     |
|                 | Yes |     |
immediateflush
| layout | Yes |     |
| ------ | --- | --- |
| filter | Yes |     |
1.6.4 RollingRandomAccessFileAppender
•
org.apache.logging.log4j.core.appender.RollingRandomAccessFileAppender
Serie M/ 6.16 Logging 6.26 13

Serie M/ Logging with kwsoft-logging-6.16
1.6.4.1 Options
| Option    | Supported | Comment |
| --------- | --------- | ------- |
| append    | Yes       |         |
| filegroup | Yes       |         |
|           | Yes       |         |
filename
| fileowner   | Yes |     |
| ----------- | --- | --- |
| filepattern | Yes |     |
|             | Yes |     |
filepermissions
| policy           | Yes |     |
| ---------------- | --- | --- |
| strategy         | Yes |     |
| buffersize       | Yes |     |
| immediateflush   | Yes |     |
| layout           | Yes |     |
| ignoreexceptions | Yes |     |
|                  | Yes |     |
filter
1.6.5 RandomAccessFileAppender
• org.apache.logging.log4j.core.appender.RandomAccessFileAppender
1.6.5.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| append | Yes       |         |
Serie M/ 6.16 Logging 6.26 14

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
filename
| buffersize     | Yes |     |
| -------------- | --- | --- |
| immediateflush | Yes |     |
|                | Yes |     |
ignoreexceptions
| layout | Yes |     |
| ------ | --- | --- |
| filter | Yes |     |
1.6.6 ConsoleAppender
• org.apache.logging.log4j.core.appender.ConsoleAppender
1.6.6.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| direct | Yes       |         |
| follow | Yes       |         |
|        | Yes       |         |
target
| bufferedio     | Yes |     |
| -------------- | --- | --- |
| buffersize     | Yes |     |
| immediateflush | Yes |     |
| layout         | Yes |     |
| filter         | Yes |     |
Serie M/ 6.16 Logging 6.26 15

Serie M/ Logging with kwsoft-logging-6.16
1.6.7 NullAppender
• org.apache.logging.log4j.core.appender.NullAppender
1.6.7.1 Options
No options available.
1.6.8 SmtpAppender
• org.apache.logging.log4j.core.appender.SmtpAppender
1.6.8.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
to
| cc           | Yes |     |
| ------------ | --- | --- |
| bcc          | Yes |     |
| from         | Yes |     |
| replyto      | Yes |     |
| subject      | Yes |     |
| smtpprotocol | Yes |     |
|              | Yes |     |
smtphost
| smtpport     | Yes |     |
| ------------ | --- | --- |
| smtpusername | Yes |     |
Serie M/ 6.16 Logging 6.26 16

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
smtppassword
| smtpdebug  | Yes |     |
| ---------- | --- | --- |
| buffersize | Yes |     |
|            | Yes |     |
layout
| filter           | Yes |     |
| ---------------- | --- | --- |
| ignoreexceptions | Yes |     |
1.6.9 HttpAppender
• org.apache.logging.log4j.core.appender.HttpAppender
1.6.9.1 Optionen
| Option | Supported | Comment       |
| ------ | --------- | ------------- |
|        | No        | NOT SUPPORTED |
Ssl
| verifyHostname       | Yes |     |
| -------------------- | --- | --- |
| url                  | Yes |     |
| method               | Yes |     |
| connectTimeoutMillis | Yes |     |
| readTimeoutMillis    | Yes |     |
| headers              | Yes |     |
|                      | Yes |     |
layout
| filter           | Yes |     |
| ---------------- | --- | --- |
| ignoreexceptions | Yes |     |
Serie M/ 6.16 Logging 6.26 17

Serie M/ Logging with kwsoft-logging-6.16
1.6.10 JmsAppender
• org.apache.logging.log4j.core.appender.mom.JmsAppender
1.6.10.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| layout | Yes       |         |
| filter | Yes       |         |
|        | Yes       |         |
factoryname
| providerurl            | Yes |     |
| ---------------------- | --- | --- |
| urlpkgprefixes         | Yes |     |
| securityprincipalName  | Yes |     |
| securitycredentials    | Yes |     |
| destinationbindingname | Yes |     |
| factorybindingname     | Yes |     |
|                        | Yes |     |
username
| password                | Yes |     |
| ----------------------- | --- | --- |
| reconnectintervalmillis | Yes |     |
Serie M/ 6.16 Logging 6.26 18

Serie M/ Logging with kwsoft-logging-6.16
1.7 Supported options for Filters
1.7.1 DenyAllFilter
• org.apache.logging.log4j.core.filter.DenyAllFilter
• org.apache.log4j.varia.DenyAllFilter
• de.kwsoft.logging.filter.DenyAllFilter
1.7.1.1 Options
No options available.
1.7.2 Legacy LevelMatchFilter
• org.apache.log4j.varia.LevelMatchFilter
• de.kwsoft.logging.filter.LevelMatchFilter
1.7.2.1 Options
Option Supported Comment
levelToMatch Yes
Serie M/ 6.16 Logging 6.26 19

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
acceptOnMatch
1.7.3 LevelMatchFilter
•
org.apache.logging.log4j.core.filter.LevelMatchFilter
1.7.3.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| level  | Yes       |         |
1.7.4 Legacy LevelRangeFilter
• org.apache.log4j.varia.LevelRangeFilter
• de.kwsoft.logging.filter.LevelRangeFilter
1.7.4.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
levelMin
| levelMax      | Yes |     |
| ------------- | --- | --- |
| acceptOnMatch | Yes |     |
Serie M/ 6.16 Logging 6.26 20

Serie M/ Logging with kwsoft-logging-6.16
1.7.5 LevelRangeFilter
• org.apache.logging.log4j.core.filter.LevelRangeFilter
1.7.5.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
minLevel
| maxLevel | Yes |     |
| -------- | --- | --- |
1.7.6 Legacy StringMatchFilter
• org.apache.log4j.varia.StringMatchFilter
1.7.6.1 Options
| Option        | Supported | Comment |
| ------------- | --------- | ------- |
| stringToMatch | Yes       |         |
|               | Yes       |         |
acceptOnMatch
1.7.7 StringMatchFilter
• org.apache.logging.log4j.core.filter.StringMatchFilter
Serie M/ 6.16 Logging 6.26 21

Serie M/ Logging with kwsoft-logging-6.16
1.7.7.1 Options
| Option      | Supported | Comment |
| ----------- | --------- | ------- |
| matchString | Yes       |         |
| onMatch     | Yes       |         |
| onMismatch  | Yes       |         |
1.7.8 Legacy LevelFilter
• de.kwsoft.logging.filter.LevelFilter
1.7.8.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| level  | Yes       |         |
1.7.9 RegexFilter
• org.apache.logging.log4j.core.filter.RegexFilter
1.7.9.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| regex  | Yes       |         |
Serie M/ 6.16 Logging 6.26 22

Serie M/ Logging with kwsoft-logging-6.16
| Option | Supported | Comment |
| ------ | --------- | ------- |
|        | Yes       |         |
patternFlags
| useRawMsg | Yes |                         |
| --------- | --- | ----------------------- |
| onMatch   | Ja  | ACCEPT, NEUTRAL or DENY |
|           | Ja  | ACCEPT, NEUTRAL or DENY |
onMismatch
1.7.10 ThresholdFilter
•
org.apache.logging.log4j.core.filter.ThresholdFilter
1.7.10.1 Options
| Option | Supported | Comment |
| ------ | --------- | ------- |
| level  | Yes       |         |
| match  | Yes       |         |
|        | Yes       |         |
mismatch
1.8 Supported options for Layouts
1.8.1 PatternLayout
• org.apache.logging.log4j.core.layout.PatternLayout
Serie M/ 6.16 Logging 6.26 23

Serie M/ Logging with kwsoft-logging-6.16
1.8.1.1 Options
| Option  | Supported | Comment |
| ------- | --------- | ------- |
| charset | Yes       |         |
| pattern | Yes       |         |
1.8.2 JsonLayout
•
org.apache.logging.log4j.core.layout.JsonLayout
1.8.2.1 Options
| Option  | Supported | Comment |
| ------- | --------- | ------- |
| charset | Yes       |         |
|         | Yes       |         |
compact
| eventeol     | Yes |     |
| ------------ | --- | --- |
| complete     | Yes |     |
| properties   | Yes |     |
| locationinfo | Yes |     |
1.8.3 Legacy JsonLayout
• de.kwsoft.logging.layout.LegacyJsonLayout
Serie M/ 6.16 Logging 6.26 24

Serie M/ Logging with kwsoft-logging-6.16
1.8.3.1 Options
No options available.
1.8.4 Legacy PatternLayout
• org.apache.log4j.PatternLayout
• de.kwsoft.logging.layout.PatternLayout
• org.apache.log4j.EnhancedPatternLayout
• de.kwsoft.logging.layout.EnhancedPatternLayout
1.8.4.1 Options
Option Supported Comment
conversionpattern Yes
charset Yes
1.8.5 Legacy SimpleLayout
• org.apache.log4j.SimpleLayout
• de.kwsoft.logging.layout.SimpleLayout
Serie M/ 6.16 Logging 6.26 25

Serie M/ Logging with kwsoft-logging-6.16
1.8.5.1 Options
| Option  | Supported | Comment |
| ------- | --------- | ------- |
| charset | Yes       |         |
Serie M/ 6.16 Logging 6.26 26

Examples
2. Examples
2.1 Time Based RollingFileAppender from the kwsoft package
[Logging|Logger|de|kwsoft|test]
Level=DEBUG
Appender=testAppender
[Logging|Appender|testAppender]
class=de.kwsoft.logging.appender.DailyRollingFileAppender
[Logging|Appender|testAppender|options]
File=log/rolling.log
DatePattern='.'yyyy-MM-dd
Append=true
Layout=kwLayout
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%d %-5p - %m%n
charset=utf-8
Serie M/ 6.16 Logging 6.26 27

Examples
2.2 Time Based RollingFileAppender from log4j2
[Logging|Logger|de|kwsoft|test]
Level=DEBUG
Appender=testAppender
[Logging|Appender|testAppender]
class=org.apache.logging.log4j.core.appender.RollingFileAppender
[Logging|Appender|testAppender|options]
FileName=log/timeBased.log
FilePattern=log1/timeBased-%d{MM-dd-yyyy}.log
Append=true
Layout=kwLayout
Policy=timePolicy
[Logging|TriggeringPolicy|timePolicy]
class=org.apache.logging.log4j.core.appender.rolling.TimeBasedTriggeringPolicy
[Logging|TriggeringPolicy|timePolicy|options]
modulate=true
interval=10
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%d %-5p - %m%n
charset=utf-8
Serie M/ 6.16 Logging 6.26 28

Examples
2.3 Time Based Rolling Policy RollingFileAppender from log4j2
[Logging]
Level=DEBUG
Appender=logfile
[Logging|Appender|logfile]
Class=org.apache.log4j.rolling.RollingFileAppender
[Logging|Appender|logfile|options]
RollingPolicy=timeBased
Layout=fileLayout
[Logging|Layout|fileLayout]
Class=org.apache.log4j.PatternLayout
[Logging|Layout|fileLayout|options]
ConversionPattern=%d %-5p %c{1} - %m%n
[Logging|RollingPolicy|timeBased]
Class=org.apache.log4j.rolling.TimeBasedRollingPolicy
[Logging|RollingPolicy|timeBased|options]
FileNamePattern=log4j.%d{yyyy-MM-dd'T'HH-mm}.log
Serie M/ 6.16 Logging 6.26 29

Examples
2.4 Size Based RollingFileAppender from the kwsoft package
[Logging|Logger|de|kwsoft|test]
Level=DEBUG
Appender=testAppender
[Logging|Appender|testAppender]
class=de.kwsoft.logging.appender.RollingFileAppender
[Logging|Appender|testAppender|options]
File=log/sizeBased.log
Append=true
Layout=kwLayout
MaxBackupIndex=3
MaxFileSize=1MB
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%-5p - %m%n
charset=utf-8
Serie M/ 6.16 Logging 6.26 30

Examples
2.5 Size Based RollingFileAppender from log4j2
[Logging|Logger|de|kwsoft|test]
Level=DEBUG
Appender=testAppender
[Logging|Appender|testAppender]
class=org.apache.logging.log4j.core.appender.RollingFileAppender
[Logging|Appender|testAppender|options]
FileName=log/sizeBased.log
FilePattern=log/sizeBased-%i.log
Append=true
Layout=kwLayout
Policy=sizePolicy
[Logging|TriggeringPolicy|sizePolicy]
class=org.apache.logging.log4j.core.appender.rolling.SizeBasedTriggeringPolicy
[Logging|TriggeringPolicy|sizePolicy|options]
maxFileSize=1 MB
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%-5p - %m%n
charset=utf-8
Serie M/ 6.16 Logging 6.26 31

Examples
2.6 ThresholdFilter
For filtering out logging events with a lower level.
[Logging]
Level=TRACE
Appender=rootAppender
[Logging|Appender|rootAppender]
class=org.apache.logging.log4j.core.appender.FileAppender
[Logging|Appender|rootAppender|options]
FileName=log/kwsoft.log
Append=true
Layout=kwLayout
Filter=tresholdFilter
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%-5p %c{1} - %m%n
charset=utf-8
[Logging|Filter|tresholdFilter]
class=org.apache.logging.log4j.core.filter.ThresholdFilter
[Logging|Filter|tresholdFilter|options]
level=warn
Serie M/ 6.16 Logging 6.26 32

Examples
2.7 LevelRangeFilter
For filtering out logging events outside the specified level range.
[Logging]
Level=DEBUG
Appender=rootAppender
[Logging|Appender|rootAppender]
class=org.apache.logging.log4j.core.appender.FileAppender
[Logging|Appender|rootAppender|options]
FileName=log/kwsoft.log
Append=true
Layout=kwLayout
Filter=rangeFilter
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%-5p %c{1} - %m%n
charset=utf-8
[Logging|Filter|rangeFilter]
class=org.apache.logging.log4j.core.filter.LevelRangeFilter
[Logging|Filter|rangeFilter|options]
minLevel=ERROR
maxLevel=WARN
Serie M/ 6.16 Logging 6.26 33

Examples
2.8 StringMatchFilter
For filtering out logging events with messages that do not match the specified string.
[Logging]
Level=TRACE
Appender=rootAppender
[Logging|Appender|rootAppender]
class=org.apache.logging.log4j.core.appender.FileAppender
[Logging|Appender|rootAppender|options]
FileName=log/kwsoft.log
Append=true
Layout=kwLayout
Filter=stringMatchFilter
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%-5p %c{1} - %m%n
charset=utf-8
[Logging|Filter|stringMatchFilter]
class=org.apache.logging.log4j.core.filter.StringMatchFilter
[Logging|Filter|stringMatchFilter|options]
matchString=kw warn
Serie M/ 6.16 Logging 6.26 34

Examples
2.9 JsonTemplateLayout
For writing JSON log files without needing an external JSON library.
[Logging]
Level=DEBUG
Appender=rootAppender
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.layout.template.json.JsonTemplateLayout
[Logging|Layout|kwLayout|options]
eventTemplateUri=classpath:EcsLayout.json
eventTemplateAdditionalFields=key1=value1,key2=value2
[Logging|Appender|rootAppender]
class=org.apache.logging.log4j.core.appender.FileAppender
[Logging|Appender|rootAppender|options]
FileName=log/jsonTemplateLayout.log
Append=false
Layout=kwLayout
Serie M/ 6.16 Logging 6.26 35

Examples
2.10 HTTP Layout
[Logging]
Level=DEBUG
Appender=rootAppender
[Logging|Layout|kwLayout]
class=org.apache.logging.log4j.core.layout.PatternLayout
[Logging|Layout|kwLayout|options]
pattern=%d %-5p %c{1} - %m%n
charset=utf-8
[Logging|Appender|rootAppender]
class=org.apache.logging.log4j.core.appender.HttpAppender
[Logging|Appender|rootAppender|options]
url=http://localhost:8080/postReceiverServlet/post-receiver
method=POST
Layout=kwLayout
headers=headerFields
[Logging|Fields|headerFields]
x-something-1=some-value
x-something-2=some-other-value
Serie M/ 6.16 Logging 6.26 36