Serie M/ 6.26

Product description

M/TEXT Compare Server

This manual was released at 30.04.2026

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

1. M/TEXT Compare Server ........................................................................................................ 1
1.1.  Introduction ................................................................................................................ 1
1.2. Tasks and Operations ................................................................................................. 1
1.3.  Calling  the  Server ....................................................................................................... 2
1.3.1. Web UI (manual call) ........................................................................................ 2
1.3.2. Compare call via API ........................................................................................ 2
1.3.3.  ANT  task .......................................................................................................... 5
1.4.  Use ............................................................................................................................. 7
1.4.1. AFP file comparison ......................................................................................... 8
1.4.2. Text file comparison ......................................................................................... 8
1.4.3. HTML file comparison ...................................................................................... 8
1.4.4. PostScript file comparison ................................................................................ 9

M/TEXT Compare Server 6.26

iii

1. M/TEXT Compare Server

1.1 Introduction

When creating and refining text applications, it is beneficial to be able to compare documents
produced by the application to reference documents. This can help, for example, to ensure
that the appearance of the document produced by a text application has not changed due to
additional developments or updates to the product.

The M/TEXT Compare Server can be used to make such comparisons.

1.2 Tasks and Operations

The M/TEXT Compare Server compares two documents with one another and displays the
differences between the two graphically. To do this, it creates a results PDF file that combines
the contents of both documents and highlights any differences in color. It generally compares a
document with a reference document, although there is no need for the documents to have the
same file format.

The kwsoft® engine supports the file formats TIFF, PDF, PNG, SVG,TXT,AFP, PostScript, PCL and
HTML.

You can find more information on AFP, Text, HTML and PostScript under Section 1.4.1,
“AFP file comparison”, Section 1.4.2, “Text file comparison”, Section 1.4.3, “HTML file
comparison” and Section 1.4.4, “PostScript file comparison”.

Both documents are rendered as a graphic with a configurable resolution for the comparison.
These graphics are then compared to one another pixel by pixel.

The Compare Server can be addressed both manually via a web interface and programatically via
a webservice or ANT task (see Section 1.3, “Calling the Server”). This means it can be used both
for ad-hoc comparisons during development of the text application and during systematic tests
for a large volumes of test documents.

M/TEXT Compare Server 6.26

1

M/TEXT Compare Server

1.3 Calling the Server

The M/TEXT Compare Server’s primary function is realizing automated regression test scenarios.

It can be used both manually via a web interface and programatically via a webservice or ANT
task.

1.3.1 Web UI (manual call)

Once the Serie M/ system is open, the Compare Server’s web UI can be called using the following
URL:

http://<Hostname>:<portnumber>/compareWeb

The UI has two areas, one for the reference document and one for the comparison document.

Documents can be uploaded ad-hoc to the Compare Server working directory.

The comparison is started via the Compare button. The MFD files will be formatted by the
comparison process if necessary and then the rendered document outputs will be compared to
one another. If there are any differences, these will be displayed as results.

Use the button Download Result Diff to open a PDF file that combines the contents of the
comparison document and the reference document and displays the differences between the
two in color.

• Output from the reference document is shown in green

• Output from the comparison document is shown in red.

• Blue lines on the edge of the document draw attention to differences in the line in question.

1.3.2 Compare call via API

Call the following URL:

http://<server>:<portnumber>/compareWeb

The two file parameters candidate and reference must be transferred for the comparison. They
both contain the attributes name and type (total parameter multipart/mixed).

M/TEXT Compare Server 6.26

2

M/TEXT Compare Server

Comparison of reference file and candidate file on the server

package de.kwsoft.example.compare.tools;

import de.kwsoft.mtext.compare.api.CompareException;
import de.kwsoft.mtext.compare.api.ComparisonRequest;
import de.kwsoft.mtext.compare.api.ComparisonSource;
import de.kwsoft.mtext.compare.api.FileComparisonSource;
import de.kwsoft.mtext.compare.client.CompareClient;
import de.kwsoft.mtext.compare.impl.ws.XopComparisonResult;

/**
 * FileComparison class for easy compare of generated files with candidate
 * files.
 *
 * @author Armin Hasler
 *
 */
public class FileComparison {

    private final CompareClient compareClient;

    /**
     * Constructor
     *
     * @param compareUrl Url to the compareWeb service on the server.
                         host:port/compareWeb
     */
    public FileComparison(final String compareUrl) {
        this.compareClient = new CompareClient(compareUrl);
    }

    /**
     * Compares the candidate file with the former generated reference file.
     * Both files (candidate and reference) need to be located on the server!
     * The compare call and the comparison can be handled on client side.
     *
     * @param candidate The newly created file.
     * @param reference The reference file for comparison
     *
     * @throws CompareException
     */
    public XopComparisonResult compare(final String candidate, final
                         String reference) throws CompareException {

        final ComparisonSource candidateSource =
                         new FileComparisonSource(candidate);
        final ComparisonSource referenceSource =
                         new FileComparisonSource(reference);

        final ComparisonRequest compareRequest =
                         new ComparisonRequest(candidateSource, referenceSource);

        final XopComparisonResult compareResult =
                         compareClient.compare(compareRequest);
        return compareResult;
    }
}

M/TEXT Compare Server 6.26

3

M/TEXT Compare Server

Comparison of reference file on the server, candidate file on the client

/**
  * Compares the reference file (located on the server) with the temporary
  * created pdf file. The compare call and the comparison can be handled on
  * client side.
  *
  * @param reference
  *            The reference file for comparison
  * @param candidate
  *            The newly created file.
  *
  * @throws CompareException
  */
 public XopComparisonResult compare(finalString reference, finalbyte[] candidate) throws \
CompareException {

  final ComparisonSource referenceSource = new FileComparisonSource(reference);

  final ByteArrayComparisonSource candidateSource = new ByteArrayComparisonSource();
  candidateSource.setType("pdf"); // pdf, tif
  candidateSource.setData(candidate);

  final ComparisonRequest compareRequest = new ComparisonRequest(referenceSource, \
candidateSource);

  final XopComparisonResult compareResult = compareClient.compare(compareRequest);
  return compareResult;
 }

Comparison of reference file and candidate file on the client

/**
  * Compares the candidate file with the temporary created pdf file. The compare
  * call and the comparison can be handled on client side.
  *
  * @param reference
  *            The reference file for comparison.
  * @param candidate
  *            The new file
  *
  * @throws CompareException
  */
 public XopComparisonResult compare(finalbyte[] reference, finalbyte[] candidate) throws \
CompareException {

  final ByteArrayComparisonSource referenceSource = new ByteArrayComparisonSource();
  referenceSource.setType("pdf"); // pdf, tif
  referenceSource.setData(candidate);

  final ByteArrayComparisonSource candidateSource = new ByteArrayComparisonSource();
  candidateSource.setType("pdf"); // pdf, tif
  candidateSource.setData(reference);

  final ComparisonRequest compareRequest = new ComparisonRequest(referenceSource, \
candidateSource);

  final XopComparisonResult compareResult = compareClient.compare(compareRequest);
  return compareResult;
 }

You can define areas that are then ignored in the comparison. The defined area will be
displayed in black:

"{dpi:300,data:[
{"units":"mm","x":120.0,"y":10.0,"width":100.02,"height":100.66,"pages:"all"}

]}"

M/TEXT Compare Server 6.26

4

M/TEXT Compare Server

Value

dpi

units

pages

Description

Is used in order to calculate the correct size and
position of the area in the event that 'px'; is used as
a unit and the input format has a different dpi value.

inch, mm, cm, px

Comma separated expressions such as:
1-3,6,odd,even,first,last,all

The following example shows how to use the JSON:

comparisonRequest.getParams().put("page_mask_definition",
 "{dpi:300,data:[{\"units\":\"mm\",\"x\":120.0,\"y\":10.0,
\"width\":100.02,\"height\":100.66,\"pages\":\"all\"}]}");

This function is only available via use of the API.

Requirements:

The following dependencies must be embedded into the pom.xml file within the
development environment:

  <dependency>
   <groupId>de.kwsoft.mtext.compare</groupId>
   <artifactId>compareAPI</artifactId>
   <version>6.26.0.x</version>
  </dependency>
  <dependency>
   <groupId>de.kwsoft.mtext.compare</groupId>
   <artifactId>compareClient</artifactId>
   <version>6.26.0.x</version>
  </dependency>

1.3.3 ANT task

The ANT task serves to compare two file sets (e.g. directories) with help from the M/TEXT
Compare Server.

A unique ANT task is available for executing the comparison using the ANT tool.

This task could be configured as follows:

<compare results-dir="./results" embeddedComparator="false">
  <candidates>
    <fileset dir="${candidate.dir}">
      <include name="**/*.tiff" />
    </fileset>
  </candidates>
  <references>
    <fileset dir="${reference.dir}">
      <include name="**/*.pdf" />
    </fileset>
  </references>
  <server url="http://localhost:8080/compareWeb/rest"/>
</compare>

For using the ANT Task with the product component M/TEXT Compare Server the
libraries from the assembled \mtext-tools directory have to be used. These can be
copied into the target/lib directory as in the example below and the ANT Task can be
started:

M/TEXT Compare Server 6.26

5

M/TEXT Compare Server

run_compareServerANT.bat

call %ANT_HOME%\bin\ant -lib ./target/lib compare

build.xml

<?xml version="1.0" encoding="UTF-8"?>

<project name="Compare" default="compare" basedir=".">

 <target name="compare">
  <taskdef name="compare"
                classname="de.kwsoft.mtext.compare.ant.CompareTask" />
  <property name="candidate.dir" value="./testDir/candidates" />
  <property name="reference.dir" value="./testDir/references" />
  <compare resultsDir="./testDir/results" embeddedComparator="false">
   <candidates>
    <fileset dir="${candidate.dir}">
     <include name="**/*" />
    </fileset>
   </candidates>
   <references>
    <fileset dir="${reference.dir}">
     <include name="**/*" />
    </fileset>
   </references>
   <server url="http://demo-x64.local:8080/compareWeb/" />
  </compare>
 </target>
</project>

Attributes, tags and embedded
elements

Explanation

embeddedComparator

results-dir

candidates

references

<properties file="..."/>

<server url="..."/>

This controls whether the ANT compare task will load Java
comparator classes or whether the comparison will be done using
the Compare Server web service.

• True: The task loads the implementation registered to the

interface de.kwsoft.mtext.compare.spi.Comparator using Java SPI
technology.

• False: The ANT task calls the Compare Server web service from

the Serie M/ server to run the comparison.

Local directory to which the comparison PDF files will be saved.

Embedded fileset elements determine the paths to the files that
are to be compared to one another. The comparison is always run
between files with the same name.

The name of the property file for local comparison (see
Section 1.4, “Use” for information on compilation).

The url attribute is used to enter the URL for the comparison web
service on the Serie M/ Server.

M/TEXT Compare Server 6.26

6

M/TEXT Compare Server

1.4 Use

The M/TEXT Compare Server is run as a web application on the M/TEXT Server. It is available on
the installation medium as a module for assembly and is generated in the EAR file during the
assembly process.

You can generate entries in a global server.ini via the profile.properties file. The Compare
Server is thus configured via the central server.ini. All entries are optional, the Compare Server
will also work without configuration.

It remains possible to control Compare Server operations via a property file for
compatibility reasons. The entries for doing so are listed in the following table.

Configuration of the Compare Server (web UI and web service)

Property

Defaultvalue

Description

ini.CompareServer.work_directory=

Entry optional

Entries for the comparison process

ini.CompareServer.default_bitmap_dpi=

Entry optional

ini.CompareServer.bitmap_queue_length=

ini.CompareServer.diff_conflate_ident_pages=

Default= False

ini.CompareServer.compare_server_resources_dir=

Working directory for uploaded
files and temporary files during
the comparison.

The entry
ini.CompareServer.work_directory=
\opt\seriem\work in the
profile.properties file is used to
generate the following entry in
the server.ini:

[CompareServer]
work_directory=\opt\
  seriem\work

If this entry is not
set, the system temp
directory will be used
to save the files.

Resolution of the intermediate
files created for the comparison,
in DPI.

Higher values allow
for a more precise
comparison but also
require more time.

Size of the comparison input
queue

Each page is converted into a
Bitmap as the input formats are
imported. The size of the queue
can drastically increase memory
requirements.

If the value of this property is set
to TRUE, the PDF output file only
contains those pages that differ
from one another. This may be
useful when comparing multi-
page files.

The resources are saved on the
server in the directory entered
here.

M/TEXT Compare Server 6.26

7

M/TEXT Compare Server

Property

Defaultvalue

Description

During the AFP
comparison,
referenced resources
can be input with
help from the API call
uploadResources ().

If the Compare Server is controlled via a property file, the relevant path must be made known to
the Server via the start parameter.

-Dkwsoft.compareserver.propertiesfile=<Path-To-File>

EXAMPLE:
<system-properties>
<property name="kwsoft.compareserver.propertiesfile"
  value= "/opt/serie-m/server/CompareWeb/compareWeb.properties"/>
</system-properties>

1.4.1 AFP file comparison

The Compare Server can also be used to compare AFP files to one another.

Property

AFP Comparator Settings

Explanation

ini.CompareServer.compare_server_resources_dir=

Compare Server’s resource directory

ini.CompareServer.compare_server_resources_dir_expiration= Compare Server resource expiration time in

ms Default: 86400000 (1 day).

Default: ".".

1.4.2 Text file comparison

The Compare Server can also be used to compare text files to one another. The result is a PDF
file displaying the differences between the two.

Property

Text Comparator Settings

Explanation

ini.CompareServer.text_comparator_supported_types= Comma separated list of supported file

extensions.

Default: txt

1.4.3 HTML file comparison

The wkhtmltopdf.org project is used for automated HTML renderer tests that also support
structured HTML output with embedded objects such as images and fonts. It uses a WebKit core
in order to convert the HTML format into a PDF.

The following properties are available for configuration:

M/TEXT Compare Server 6.26

8

M/TEXT Compare Server

Property

HTMLImageProcessor Settings

Explanation

ini.CompareServer.image_processor_html_binary=

HTML to PDF binary path.

ini.CompareServer.image_processor_html_binary_options= This entry can be used to define options for the

C:\\Program Files\\wkhtmltopdf\\bin\
\wkhtmltopdf.exe

HTML to PDF converter for comparing HTML
files.

For example, -l is used to create a
low quality PDF/PS.

Additional options are
displayed using the command
wkhtmltopdf.exe -?.

1.4.4 PostScript file comparison

Just as with the HMTL comparison, where an external tool converts the HTML into a
PDF, PostScript is also converted using an external tool. As of Serie M/ Version 6.14, an
ExternalImageProcessor is used for this purpose.

To configure the ExternalImageProcessor to support Postscript files, the ini parameters must be
set as follows:

external-handlers=gs
ext.gs.file-extensions=ps
ext.gs.work-directory=c:\\tmp
ps_work
ext.gs.command="c:
Program Files\\gs\\gs10.00.0\\bin
gswin64c.exe" -dBATCH -dNOPAUSE -dNOPROMPT -sOutputFile={1} -sDEVICE=pdfwrite -
dAutoRotatePages=/PageByPage {0}

M/TEXT Compare Server 6.26

9

