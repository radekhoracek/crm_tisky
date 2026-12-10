<a id="chapter_vlt_nm4_22c"></a>

# Exporting a Diagnostic Package

In the event of an error or if problems occur, a diagnostic package for an M/TEXT TONIC template can be exported from M/Workbench as a ZIP file for kwsoft® support.

- A diagnostic package contains all the resources needed to create the document and render it to the selected destinations (including mtext.conf.xml, font files, project metadata, etc.).
- The resources added in the first step are processed to find all references to models, data models, and style collections. Referenced resources are added if they are not already included and processed to find their further references. The idea is to include all resources that may be used by the template, even those that were not needed in the selected test case.
- In the ZIP file, all resources are stored in the *workspace* folder in a folder structure that corresponds to their original storage location.
- The *logs* folder contains rendered files created by the selected destinations as well as the log file from the workspace.

    The *workbench.log* file is only included if it is in its default location, i.e. in the log subdirectory of the M/Workbench installation. The tool does not attempt to read the logging configuration in workbench.ini and find log files that are stored elsewhere.

To export a diagnostic package, a wizard can be opened via *File - Export... - M/TEXT TONIC - TONIC Diagnostic Package* (or &lt;CTRL&gt; + &lt;break&gt;). Here an output file, a template and the destinations to be considered can be specified. If a template is open for editing when the wizard is opened, it will be preselected.

[Text Administration chapter index](README.md)
