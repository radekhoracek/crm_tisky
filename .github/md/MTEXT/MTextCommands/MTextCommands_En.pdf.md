Serie M/ 6.26
Reference
M/TEXT Classic Commands
This manual was released at 27.04.2026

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
1. Commands............................................................................................................................ 1
1.1. An Introduction to Commands .................................................................................... 1
1.1.1. Protected control characters in M/TEXT ............................................................ 2
1.1.2. Units of length for M/TEXT commands ............................................................. 3
1.2. .ADA Increasing a Number/Letter by One ................................................................... 3
1.3. .ADD Addition ............................................................................................................. 4
1.4. .ALI Substituting Models when Printing ....................................................................... 5
1.5. .ASSIGN Calculate and Format Variable Values ............................................................ 5
1.6. .BASE Referring to a Project ........................................................................................ 6
1.7. .BSM Calling the Editor and a further Model ............................................................... 7
1.8. .CASE Simple Alternatives for Conditions ..................................................................... 7
1.9. .CHK Checking the Contents of a Variable ................................................................... 8
1.10. .COM (De)activating Commands .............................................................................. 10
1.11. .CON Including/Excluding Sections of Text............................................................... 11
1.12. .COS Calculating a Cosine ........................................................................................ 12
1.13. .CVR Converting a Number to Roman Numerals ...................................................... 13
1.14. .DEBUG Displaying Debug Information in M/Workbench ......................................... 13
1.15. .DEC Selecting Decimal Markers .............................................................................. 13
1.16. .DIV Division ............................................................................................................ 14
1.17. .DONEMODELOPTIONS Saving/Closing Documents after #DONE model .................. 15
1.18. .DSC Comment Line ................................................................................................ 16
1.19. .DSC DPY Constructing Model Lines in Document Structure .................................... 16
1.20. .DSC EXPLAINMODE Optional Display of the Model Dialog ...................................... 17
1.21. .DSC GUI HIDE Hiding Model Lines in the Document ............................................... 18
1.22. .DSC GUI MODELINFO Accentuation of Model Lines in the M/TEXT Editor ................ 18
1.22.1. The COLOR Parameter ................................................................................. 18
1.22.2. The ICON Parameter .................................................................................... 20
1.22.3. The SHORTCUT Parameter ........................................................................... 20
1.23. .DSC GUI StyleInfo Paragraph Templates in the Editor ............................................. 21
1.24. .DSC GUI VARIABLE Limit List of insertable Variables ............................................... 23
1.25. .DSC KEY Defining Keywords for the Model Browser ............................................... 23
1.26. .DSC LIB Overwriting Document Comment Line ...................................................... 23
1.27. .DSC SET Supplying Text to Local Variable ............................................................... 24
1.28. .DSC STG Supplying a Substring to Local Variable .................................................... 25
1.29. .DSC TEXT Defining the Model Print Preview for the Model Browser ........................ 25
1.30. .DSC TEXT HINT Defining Hints for the Select Model Dialog ..................................... 26
1.31. .ECK Ending Model Dialog Processing ...................................................................... 26
1.32. .ELS Introducing an Alternative in a Logical Query ................................................... 27
1.33. .END End of a Logical Query ................................................................................... 27
1.34. .EOJ Ending Processing ............................................................................................ 27
1.34.1. .EOJ XPL - End of Explain Mode .................................................................... 30
1.35. .ERR Calling the Error-handling Model..................................................................... 30
1.36. .ETX Ending the Definition of a Model Dialog .......................................................... 31
1.37. .EXP Calculating Exponents ..................................................................................... 31
1.38. .FIELDTYPE Defining Role Based Rights for Model Dialog Components .................... 31
1.39. .FIXME Setting the FixMe Flag .................................................................................. 32
1.40. .FON Activating Fonts .............................................................................................. 33
1.41. .FOREACH Processing Elements of Repeat Structures in a Loop ............................... 34
1.42. .FORM Global Properties for Interactive PDF Form Elements ................................... 36
1.43. .FORMFIELD Interactive PDF Form Elements............................................................ 36
1.43.1. JavaScript Events .......................................................................................... 51
1.44. .FRAGMENT Context Dependent Project Resources ................................................. 52
1.45. .FWD Forwarding Variables from resolved Models ................................................... 52
1.46. .GET Resolving a Model from Within ........................................................................ 53
1.47. .GOT Branching within a Document ......................................................................... 53
M/TEXT Classic Commands 6.26 iii

Table of Contents
1.48. .GRF M/TEXT Graphic Commands ............................................................................ 54
1.49. .HDR Generating and Executing a Head Command ................................................. 54
1.50. .IF Defining a logical Condition ................................................................................ 55
1.51. .IMAGE Inserting an External resource .................................................................... 59
1.51.1. Inline images in the text ............................................................................... 64
1.52. .IMG Designing a Model Dialog ............................................................................... 66
1.53. .INC Including one Document in another during Formatting .................................... 66
1.54. .IP Defining Insertion Points Within a Protected Template ....................................... 67
1.55. .JS Including Functions from JavaScript Files ............................................................ 68
1.56. .KEY Putting Meta Data to the MFD Document ........................................................ 69
1.57. .LAB Specifying the Label for .GOT ........................................................................... 70
1.58. .LAYOUT Defining Page Settings .............................................................................. 70
1.59. .LEN Determining the Number of Characters in Variables ........................................ 75
1.60. .LOG Calculating Natural Logarithms ....................................................................... 76
1.61. .LOW Converting Upper Case Letters to Lower Case ................................................ 76
1.62. .MAX Limiting Insertions in a Model Dialog ............................................................. 76
1.63. .MODEL Defining Model Properties ......................................................................... 77
1.63.1. The Model Type ........................................................................................... 77
1.63.2. The Singleton Flag ........................................................................................ 78
1.63.3. Static Models ................................................................................................ 78
1.63.4. Model title .................................................................................................... 79
1.64. .MSG Issuing Model Dialog Messages ...................................................................... 79
1.65. .MUL Multiplication ................................................................................................. 80
1.66. .NDL Preventing the Deletion of a Model in the Document ...................................... 81
1.67. .NEW Calling a Model from within a Model ............................................................. 81
1.67.1. .NEW in the Web Interface ........................................................................... 84
1.68. .NGT Preventing the Resolution of Models .............................................................. 84
1.69. .NOTE Add Footnote/Endnote ................................................................................. 85
1.70. .OCL DBL Line Height.............................................................................................. 87
1.71. .OCL OVL|IPS Incorporating Overlays and Page Segments in Documents ................ 87
1.72. .PAR Defining a New Paragraph............................................................................... 88
1.72.1. Defining the parameters .............................................................................. 90
1.73. .PLAINTEXT Embedding Plain Text in Models ......................................................... 104
1.74. .PGM Calling a User-Created Program ................................................................... 105
1.75. .PRO Protecting a Document Section ..................................................................... 105
1.76. .PUT Buffer Output ................................................................................................ 106
1.77. .PWI Password for an Include Document ............................................................... 107
1.78. .SECTION Defining a New Section .......................................................................... 107
1.78.1. .SECTION: Header and Footer Examples with page or section break ............ 124
1.79. .SERIAL Creating Serial Letters within the Data Mapping ........................................ 129
1.80. .SET Assigning a Value to a Variable ...................................................................... 130
1.81. .SETCONTENT Filling Variables with Text Excerpts .................................................. 130
1.82. .SIN Calculating a Sine ........................................................................................... 131
1.83. .SPLIT Parsing a String ........................................................................................... 132
1.84. .SQR Calculating a Square Root ............................................................................. 132
1.85. .STG Isolating a Sub-String from a Variable ............................................................ 133
1.86. .STK Storing Lines in a Stack .................................................................................. 133
1.87. .STYLE Defining Paragraph Templates .................................................................... 134
1.87.1. Define individual styles of lists and enumerations ...................................... 136
1.87.2. Inline Styles to Change the Character Format within a Paragraph ............... 137
1.88. .SUB Subtraction ................................................................................................... 137
1.89. .SWITCH Defining a Simple Condition .................................................................... 138
1.90. .TABLE Defining a Table ......................................................................................... 139
1.90.1. .TABLEFOOTER Repeating a Table Footer .................................................... 143
1.90.2. .TABLEHEADER Repeating a Table Header ................................................... 144
1.90.3. .ROW Defining a Table Row ........................................................................ 145
1.90.4. .CELL Defining a Table Cell .......................................................................... 147
1.90.5. Tables, Rows and Cell Borders in Practice ................................................... 151
M/TEXT Classic Commands 6.26 iv

Table of Contents
1.91. .TEXTFRAME Defining a Textframe ......................................................................... 154
1.92. .TODO Setting the ToDo Flag ................................................................................. 157
1.93. .UCT Converting to Upper Case ............................................................................. 158
1.94. .USES Referencing the Data Model ........................................................................ 158
1.95. .WATERMARK Outputting Watermarks ................................................................... 159
1.96. .WHILE Defining Condition Loops .......................................................................... 160
1.96.1. .BREAK Exiting the Condition Loop ............................................................. 163
1.96.2. .CONTINUE Jumping to the Beginning of the Condition Loop ...................... 163
1.97. .WITH Defining Alias Names for Data Model Nodes ............................................... 164
1.98. .ZON Creating a Numerically Zoned Field .............................................................. 165
2. M/TEXT Procedure Commands .......................................................................................... 166
2.1. Introduction Procedure Commands ........................................................................ 166
2.1.1. Procedure Commands Syntax ...................................................................... 166
2.2. CREATE Creating a New Document .......................................................................... 167
2.3. DELETE Deleting a Document .................................................................................. 168
2.4. DISPLAY Displaying a Document ............................................................................. 168
2.5. EDIT Editing a Document ........................................................................................ 169
2.6. EXEC Executing a Procedure .................................................................................... 169
2.7. EXPLAIN Displaying Model Dialogs .......................................................................... 170
2.8. EXPORT Exporting a Document ............................................................................... 170
2.9. FIND Finding/Displaying a Character String ............................................................. 171
2.10. GET Copying an existing Document into another One ........................................... 171
2.11. IMPORT Importing a Document ............................................................................ 172
2.12. JUMP Changing to Folder ...................................................................................... 173
2.13. LIB Displaying Directories ...................................................................................... 173
2.14. MESSAGE Generating a Message in a Procedure ................................................... 174
2.15. OFF Ending an M/TEXT Session (Signing Off) ......................................................... 174
2.16. PASSWORD Confirming a Document Password ..................................................... 174
2.17. PGM JAVA Opening Customer Specific Java Classes ............................................... 174
2.18. PRINT Formatting and Printing a Document .......................................................... 175
2.19. QUIT Ending an M/TEXT Session (Signing Off) ........................................................ 175
2.20. SAVE Copying or Saving a Document ..................................................................... 176
2.21. SET Setting Parameters for Processing .................................................................. 176
2.22. SIGN Signing a Document ..................................................................................... 178
2.23. TO Specifying a Target Folder ................................................................................ 179
2.24. UNSIGN Removing Signatures from a Document ................................................... 179
2.25. UPIP Closing a Document ..................................................................................... 180
3. Controlling M/OMS via M/TEXT Commands ....................................................................... 181
3.1. General Rules for the .OCL MSPLIT Command ......................................................... 181
3.2. Determining Jobs .................................................................................................... 181
3.3. Synchronous Splitting .............................................................................................. 183
3.4. Mark documents as confidential ............................................................................. 183
3.5. Virtual Jobs .............................................................................................................. 183
3.5.1. Opening and Closing Virtual Jobs ................................................................. 184
3.5.2. Allocating a Virtual Job ................................................................................. 184
3.5.3. Defining Jobs ................................................................................................ 184
3.5.4. Rules for Implementing .OCL MSPLIT VIRTUAL .............................................. 185
3.6. Duplicates............................................................................................................... 185
3.6.1. Rules for Implementing.OCL MSPLIT DUP ..................................................... 186
3.7. Supplying Parameters with Values .......................................................................... 187
3.7.1. Rules for Implementing .OCL MSPLIT PARA ................................................... 187
3.7.2. Parameters (Optional) Instituted in M/OMS .................................................. 188
3.7.3. Customer Parameters .................................................................................. 188
3.8. The Replace Function .............................................................................................. 188
3.8.1. Rules for Implementing .OCL MSPLIT REPL ................................................... 190
3.9. Defining Output Markings ....................................................................................... 191
3.10. Stapling................................................................................................................. 192
3.11. Printer Control (simplex/duplex) ............................................................................ 193
M/TEXT Classic Commands 6.26 v

Table of Contents
3.12. Generating Empty Back Pages during Duplex Printing ........................................... 193
3.13. ARCHIVE Extensions ARC ....................................................................................... 193
3.14. Process Documents Directly After Splitting (Instant Stack) ..................................... 194
3.15. .OCL MSPLIT commands separated of the context in which they are used .............. 194
4. The .GRF Command for Forms ........................................................................................... 196
4.1. Basics for Graphic Commands ................................................................................ 196
4.2. Co-ordinate System and Positioning ........................................................................ 196
4.2.1. Absolute Co-ordinates .................................................................................. 197
4.2.2. Relative Co-ordinates ................................................................................... 197
4.2.3. Graphic Placement in a Field ........................................................................ 198
4.3. Overview: Graphic Commands ................................................................................ 198
4.3.1. Instruction Formats ...................................................................................... 199
4.4. Restrictions in the Support of Commands ............................................................... 200
4.4.1. AFP............................................................................................................... 200
4.4.2. PCL............................................................................................................... 201
4.5. Output Commands ................................................................................................. 201
4.5.1. M/TEXT Graphic Output ................................................................................ 202
4.5.2. Pixel Graphic Output .................................................................................... 203
4.6. Graphic Commands ................................................................................................ 205
4.6.1. .APV Activate and Deactivate Margin Lines ................................................... 205
4.6.2. .BCF Group Begin ......................................................................................... 205
4.6.3. .CAA Surface Attributes ................................................................................. 206
4.6.4. .CMYK Color Definition ................................................................................. 207
4.6.5. .COMB Comb Field ........................................................................................ 207
4.6.6. .DBR Box ...................................................................................................... 208
4.6.7. .DTV Continue Lines ..................................................................................... 209
4.6.8. .ECF Group End ............................................................................................ 209
4.6.9. .ELL Circle and Ellipse ................................................................................... 209
4.6.10. .FTN Select a Font ....................................................................................... 210
4.6.11. .LNA Line Attributes .................................................................................... 211
4.6.12. .PFR Frame a Graphic ................................................................................. 213
4.6.13. .RGB Defining a Color ................................................................................. 213
4.6.14. .SDA Polygon Starting Point ........................................................................ 214
4.6.15. .SLN Line Starting Point .............................................................................. 214
4.6.16. .TCW Text Position and Character Size ........................................................ 214
4.6.17. .TRT Select a TrueType Font ........................................................................ 215
4.6.18. .TSP Text Start Position ............................................................................... 216
4.6.19. .TXL Text Display ......................................................................................... 216
5. The .IMG Command for Model Dialogs .............................................................................. 218
5.1. Overview: The .IMG Command ................................................................................ 218
5.1.1. Parameters of the .IMG Command ............................................................... 219
5.1.2. The .IMG Command in Detail ....................................................................... 222
6. Commands to Generate Bar Codes ................................................................................... 227
6.1. Overview: M/TEXT Commands to Generate Bar Codes............................................ 227
6.1.1. .OCL BAR BEGIN ........................................................................................... 227
6.1.2. .OCL BAR CLRINV .......................................................................................... 228
6.1.3. .OCL BAR CODE ............................................................................................ 228
6.1.4. .OCL BAR DATACOLUMNS ............................................................................. 229
6.1.5. .OCL BAR DATALINES .................................................................................... 229
6.1.6. .OCL BAR ENCODING .................................................................................... 230
6.1.7. .OCL BAR END .............................................................................................. 231
6.1.8. .OCL BAR ERRORLEVEL .................................................................................. 231
6.1.9. .OCL BAR INPUT ............................................................................................ 232
6.1.10. .OCL BAR ORI .............................................................................................. 233
6.1.11. .OCL BAR ORIINV ........................................................................................ 233
6.1.12. .OCL BAR POSITION .................................................................................... 233
6.1.13. .OCL BAR RESOLUTION ............................................................................... 234
6.1.14. .OCL BAR ROTATIONCOMPATIBILITY ............................................................ 234
M/TEXT Classic Commands 6.26 vi

Table of Contents
6.1.15. .OCL BAR SIZE ............................................................................................. 234
6.1.16. .OCL BAR TILESIZEX ..................................................................................... 235
6.1.17. .OCL BAR TILESIZEY ..................................................................................... 235
6.1.18. .OCL BAR TRANSPARENT ............................................................................. 236
6.2. Commands to Generate Data Matrices ................................................................... 236
6.3. Commands to Generate PDF417 ............................................................................. 236
6.4. Commands to Generate Code39 ............................................................................. 237
6.5. Commands to Generate Interleaved 2 from 5......................................................... 237
6.6. Commands to Generate Code128 ........................................................................... 238
7. M/TEXT Variables ............................................................................................................... 239
7.1. What are Variables? ................................................................................................ 239
7.2. Types of Variables ................................................................................................... 239
7.2.1. Local Variables ............................................................................................. 239
7.2.2. Global Variables ........................................................................................... 240
7.3. User Specific Information ........................................................................................ 246
7.4. DataProvider Functions ........................................................................................... 246
7.5. Place Holders for Variable Values obtained through Formatting .............................. 248
8. Annexe............................................................................................................................... 250
8.1. Typographic Commands ......................................................................................... 250
8.2. 'Deprecated' Commands ......................................................................................... 250
8.2.1. .ABS Setting up Paragraph Protection ........................................................... 251
8.2.2. .ANN Conditional Statement with Numeric AND ........................................... 253
8.2.3. .ARC Putting Meta Data to the MFD Document ............................................. 254
8.2.4. .BOT Calling a Footer Model ......................................................................... 254
8.2.5. .BOX Drawing a Box around Text .................................................................. 255
8.2.6. .CEN Centering Text ...................................................................................... 256
8.2.7. .CLM Multiple Column Text Formatting ......................................................... 257
8.2.8. .COL Formatting Text in Two Columns .......................................................... 258
8.2.9. .COP Printing Multiple Copies of a Document ............................................... 259
8.2.10. .DBL Setting Line Spacing ........................................................................... 259
8.2.11. .DSC GUI WRAP Automatic Line Break with Centering ................................. 260
8.2.12. .EST Beginning Fixed Text Editing ................................................................ 260
8.2.13. .GRF MGRAF FIX A0 A0 ................................................................................ 261
8.2.14. .GRF .SYM Drawing Symbols ........................................................................ 261
8.2.15. .GRF .TXW TEXT Position and Size ............................................................... 262
8.2.16. .HYP Switching Hyphenation On/Off ........................................................... 262
8.2.17. .IF Alphanumeric Relation Condition ........................................................... 263
8.2.18. .IFN Logische Abfrage, numerisch ............................................................... 264
8.2.19. .LIN Specifying a Starting Line for Printing .................................................. 265
8.2.20. .LOC Number of Local Variables in the Model Dialog .................................. 265
8.2.21. .MOV Define Text Frames ........................................................................... 266
8.2.22. .NOT Alphanumeric Comparison Condition ................................................ 267
8.2.23. .OCL Controlling the Printer ........................................................................ 267
8.2.24. .OCL Page Layout Functions ....................................................................... 268
8.2.25. .OCL IMM Incuding Medium Maps .............................................................. 272
8.2.26. .ORN Conditional Statement with Numeric OR ............................................ 272
8.2.27. .PAG Page Break ......................................................................................... 273
8.2.28. .PAG FORCE Inserting Blank Pages .............................................................. 274
8.2.29. .PAn Increasing the Paragraph Number by 1 ............................................... 274
8.2.30. .PNn Resetting a Paragraph Number to 1 ................................................... 275
8.2.31. .POS Setting the Left Margin for Printing .................................................... 276
8.2.32. .PRT Printing Multiple Copies of a Page ...................................................... 276
8.2.33. .PSZ Specifying the Number of Lines to Print on a Page .............................. 277
8.2.34. .SIZ Setting the Page Size as a Number of Lines .......................................... 277
8.2.35. .SPC Adding Blank Lines ............................................................................. 278
8.2.36. .STF Continuous Text with Ragged Right Margins ........................................ 278
8.2.37. .STR Continuous Text with Right-justified Margins ....................................... 280
8.2.38. .SYN Ending the Formatting of Text in Columns .......................................... 280
M/TEXT Classic Commands 6.26 vii

Table of Contents
8.2.39. .TAB Defining and Activating Tabs ............................................................... 281
8.2.40. .TOP Calling a Model for Formatting a Header ............................................ 284
8.2.41. .TXT Explanatory Text for Local Variables in the Model Dialog ..................... 285
M/TEXT Classic Commands 6.26 viii

1. Commands
1.1 An Introduction to Commands
In M/Workbench, commands are entered in modules and can no longer be entered directly in
documents.
However, documents that are generated via applications can continue to hold certain
commands. An obligatory stipulation is, for example, the .BASE command for selecting projects.
Other instructions that are processed include .SET for transferring variables, and .PRO ON|OFF
and .DSC EXPLAINMODE for determining the processing rules for the document.
The commands named below definitely get lost in documents. Please check therefore
when taking over documents of Version 4.x into M/TEXT 6.x, whether these commands
have been used in the documents:
• .ALI
• .GOT / .LAB
• .CON
• .EOJ
• .IF/ .AND/ .OR/ .END (all logical queries)
The following scheme is used to represent command:
.COMMAND <par1> …<parn>
Each command starts with a dot, followed by the code word STA. The code word is separated
from its parameters (par) by a blank and if it has more than one parameter, these are also
separated by blanks or commas.
You can select commands from a list in the the module designer (<Ctrl> + space bar).
If a command prescribes the compulsory specification of parameters, the instruction will be
shown in red:
You can also select the parameters from a list. You have to enter a blank after the command and
then use <Ctrl> + space bar to display the parameter list.
M/TEXT Classic Commands 6.26 1

Commands
Parameters are separated by blanks or by commas.
A block of related instructions will be indented:
You can set the parameter values as fixed values or they can be transferred via variables.
You will find more information in the "M/Workbench for M/TEXT - Administration and
Configuration" manual (MWorkbench_En.pdf).
1.1.1 Protected control characters in M/TEXT
Control Character Explanation
^ non-breaking space
_ soft hyphen
_ line continuation character (underscore at the end of a line)
Example 1
.PAR
Hell_
o
will be formatted as a single word "Hello".
Example 2
The feature can be used if you put a command like .SET in a
middle of a character sequence or you concatenate content of a
following model without an automatically inserted blank.
.SET *PLURAL,true
.PAR
Hello boy_
.IF *PLURAL= true
s
.END
and girl_
.IF *PLURAL= true
s
.END
; tab, but only when paragraph tabs are active.
M/TEXT Classic Commands 6.26 2

Commands
Control Character Explanation
The tab character (hex 09) can be used in place of the semicolon
for a tab stop.
# On its own, this symbol is not an issue, however if there is a character
placed directly after it, the hash symbol becomes a model call (e.g.
#headermodel).
$ On its own, this symbol is not an issue, however if there is a character
placed directly after it, the dollar symbol becomes a data model reference
(e.g. $address).
* On its own, this symbol is not an issue, however if there is a character
placed directly after it, the asterisk symbol becomes a variable reference
(e.g. *var).
< or > Not a problem when on its own. However, opened and then closed angle
brackets can become a tag within the syntax (e.g. <style>).
. A period at the beginning of the source code line can, if followed by
characters, become a command (e.g. .PAR). In M/Workbench you can
configure the leading period as M/TEXT control character.
<A0D> Soft line break (return).
' String (apostrophe)
1.1.2 Units of length for M/TEXT commands
Numbers <nn> can be declared in various units, e.g. 5mm.
The unit is tagged directly onto the number, i.e. there are no blanks.
The following units are supported:
• mm
• cm
• inch
• pt (1/72 inch)
• mpt (1/1000 pt)
• mgraf (1/100 mm)
mgraf is the default when no unit is stated. Within the Properties-View of M/Workbench
the default unit is 'cm'.
1.2 .ADA Increasing a Number/Letter by
One
The command .ADA increases the value of a variable by one. Numbers increase by 1 and the
initial letter in a character sequence moves up one letter in the alphabet:
a --> b, A --> B, b --> c and so on., and z --> A or Z --> 0; under certain circumstances, a literal can
become a number.
M/TEXT Classic Commands 6.26 3

Commands
.ADA *variable
Parameter Explanation
*variable Variable (global or local) which contains a number, a letter, or a literal.
The command .ADA adds 1 to whole numbers and to decimal numbers, each with up to 20
places (for decimal numbers this means one place before the decimal point and up to 19 after,
or up to 19 before and one after). Leading zeros are permitted before the decimal point but
the 20-character maximum must not be exceeded. The result includes the thousands comma,
whether or not it was previously present.
.ADA is particularly useful for numbering paragraphs. Use the command .SET to assign the initial
value to the counter variable. Then, as the following examples show, .ADA increases the counter.
Example 1 of the use of .ADA with counter variables
.SET *89,a Numbering with lower case letters:
.ADA *89 a becomes b,
.ADA *89 b becomes c (and so on)
.ADA *89 z becomes A!
Example 2 of the use of .ADA with counter variables
.SET *89,A Numbering with upper case letters:
.ADA *89 A becomes B (and so on)
.ADA *89 Z becomes 0 (zero)!
You can restart or change the numbering at any point by resetting the counter variable.
For more information see .ADD Addition and .DEC Selecting Decimal Markers.
1.3 .ADD Addition
The command .ADD adds a number or the content of one variable to the content of another
variable.
.ADD *variable,<number>
Parameter Explanation
*variable Variable to which the actual value <number> is added. *variable then contains
the sum of these.
<number> Summand as a variable or an actual value
The command .ADD adds both whole numbers and decimal numbers. Whole numbers may
count up to 15 places, decimal numbers are also permitted up to 15 places all in all, on the left
and the right of the decimal point. Thousands comma and decimal points as well as leading
zeros are not counted.
The number of places after the decimal point in the sum is based on the number of decimal
places in the first operand before the addition. If, for example, you want to have four decimal
places in the sum, you must use the command .SET to initialize the first operand with four post-
decimal places (.SET *VARIABLE, 0,0000).
M/TEXT Classic Commands 6.26 4

Commands
Example .ADD
.SET *hv_page,*99
.ADD *hv_page,1
For more information see .DEC Selecting Decimal Markers and .SET Assigning a Value to
a Variable.
1.4 .ALI Substituting Models when Printing
You can use the command .ALI to temporarily substitute the name of one model for the name of
another at formatting/printing time.
.ALI <#original model> <#new model>
One document can have up to ten different .ALI commands. .ALI takes effect as of the document
line in which it is located.
The insertions in the model calls of one model are processed during formatting by the model
which was substituted via .ALI.
Parameter Explanation
<#original model> Name of the model to be replaced.
<#new model> Name of the model to be used instead of <#original model>.
When the command .ALI occurs, this means that when formatting a document, the model
<#new model> is used in place of the model <#original model>. The model calls in the document
do not have to be modified or replaced. Formatting then occurs according to the processing logic
in <#new model>.
The command .ALI works on all model names, including header, and footer models.
You can, for example, use .ALI to format and print in various ways an address data file which is in
the form of model calls in a document: Print out the address list, Print out one form per address
for hand-written replies…
You are formatting the same document for all of the above. All you need to do is use .ALI to
switch to the appropriate model.
1.5 .ASSIGN Calculate and Format Variable
Values
The command .ASSIGN allows for simple calculation and formatting of numerical variables.
.ASSIGN *var, format('format pattern'; arg1; arg2; ...argN)
• format pattern correlates to the java.text.MessageFormat (see http://docs.oracle.com/javase/7/
docs/api/java/text/MessageFormat.html).
M/TEXT Classic Commands 6.26 5

Commands
Only the JavaMessageFormat number is supported.
• The format()-function arguments (in this case: arg1, arg2 and argN) must be numerical,
although they may also comprise an expression that results in a number.
The operations +, -, *, /, % (% is the modulo) are supported with numbers, variables or
DataProviders. You can also use the following functions:
Syntax Explanation
sin(arg) Sine of arg
cos(arg) Cosine of arg
sqr(arg) Square root of arg
exp(arg) ln(e^arg) arg (Euler number)
log(arg) Natural logarithm of arg
pow(arg1;arg2) arg1 to the power of arg2
round(arg1;arg2) arg1 is rounded to the decimal place given by arg2, arg2 is
optional. If arg2 has not been set, arg1 will be rounded to the
closest whole number (arg2 is 0).
Command Examples:
.ASSIGN *01, format('Answer is {0,number,##.000} '; 42)
// The contents of *01 is: Answer is 42.000
.ASSIGN *01, format('Answer is {0,number,##.000} '; 42 + 22)
// There will be an error message, as the result of format is not a
number
.ASSIGN *01, format('{0,number,##.000} '; 42) + 22
// The contents of *01 is: 64.000
Model Example:
.SET *b,1
.SET *c,2
.ASSIGN *a,format('1. Number: {0}, 2. Number: {1},
Calculation: {2}';*b; *c; *b+*c))
.PAR
*a
Results: 1. Number: 1, 2. Number: 2, Calculation: 3
.SET *number,1,00
.ASSIGN *result,format('{0,number,0.00}'; *number/10)
.PAR
*result
Result: 0,10
1.6 .BASE Referring to a Project
The .BASE command references a project and thus determines which modules are available in a
document.
This command is set in a document only. When a document is created, this instruction is
entered – invisibly – in the first line of the document. If a document is generated via the API, the
instruction has to be stated.
M/TEXT Classic Commands 6.26 6

Commands
.BASE <project>
If .BASE is omitted, the default used will be the name of the root folder in the folder hierarchy, in
which the document is stored.
Parameter Explanation
<project> Name of a project, which has been created in M/Workbench.
1.7 .BSM Calling the Editor and a further
Model
Use the .BSM command in a model to automatically transfer the user to a write section once
insertions have been made, and if necessary – after text has been entered in the write section –
to call a successor model.
.BSM [<#model>]
Parameter Explanation
without parameter After <Enter> the M/TEXT switches to an editor.
<#model> Name of the model whose dialog will be displayed when you leave the editor.
When you call a model with .BSM, M/TEXT always places first the text and then
the model line in the document
The .BSM command must come before the .ECK command.
For more information see .NEW Calling a Model from within a Model.
1.8 .CASE Simple Alternatives for Conditions
Use the .CASE command to formulate alternatives to the conditions defined in .SWITCH. The
alternatives are strings.
.CASE <constant>
.CASE_DEFAULT
Parameter Explanation
<constant> <constant> stands for a constant string without variables or data providers. A
string containing blanks or commas has to be placed in inverted commas.
A statement can hold more than one .CASE constant – the constants have to be
separated by a comma.
M/TEXT Classic Commands 6.26 7

Commands
Parameter Explanation
.CASE_DEFAULT This value is used when none of the preceding constants concurs with
the .SWITCH value.
This instruction has to be the last after the .SWITCH, it must not be followed by
any more .CASE instructions.
Variables and $-expressions are not permitted in .CASE. Duplicating .CASE
or .CASE_DEFAULT is also not permitted.
More information under .SWITCH Defining a Simple Condition.
1.9 .CHK Checking the Contents of a
Variable
Use the command .CHK to check the contents of local variables.
.CHK *nn,<p_1>,<p_2>,...,<p_n>
.CHK *nn,V,<value_1>,...,<value_n>
.CHK *nn,F,<format>
These are checked against certain criteria, which consist of either defined parameters or a
predetermined list of values. If you use the list of values you can frequently skip a large number
of conditional statements which you would otherwise have to write into your model.
The values you enter into the command are not converted to upper case, which allows lower
case values to be checked as well.
If M/TEXT finds an error, it redisplays the model dialog with an error message. The cursor is at
the field containing the error, and you can overwrite the entry. The error message is either a
standard message or a user-designed message via the command .MSG.
Parameter Explanation
*nn Local variable (1 - 20 or 1 - 89), whose content is to be checked according to
parameters <p_1> to <p_n>.
<p_1>,[<p_2>,...] parameter(s). Separate multiple parameters with commas.
If you have one local variable, which you either want to make compulsory or
check for an acceptable number, then check 'compulsory' with the first .CHK
command and then the numeric content with the second. You can use another
.CHK to check the content against a value list.
V Include this if you want to check a variable against a value list. V is followed
by a list of values against which the content of variable *nn is checked. The
content of the variable must match at least one value in the list for the result to
be positive. The parameter V must be the last test parameter in a series of test
parameters.
F This parameter checks if a given variable is in an expected date/time
format. The format string is the date/time format string known from Java
or JavaScript (see also https://docs.oracle.com/javase/7/docs/api/java/text/
SimpleDateFormat.html).The <format> specification can optionally be wrapped
M/TEXT Classic Commands 6.26 8

Commands
Parameter Explanation
in quotes to allow the .CHK statement to continue with other checks on the
same variable.
.DSC Date and time
.CHK *01,F,dd.MM.yyyy HH:mm:ss
.DSC Date, mandatory
.CHK *02,F,"dd.MM.yyyy",M
.DSC Time
.CHK *03,F,HH:mm
<value_1>,...,<value_n> List containing <value_1> - <value_n>, with the values separated by commas.
All the values, whether they are numbers, text, or character strings with an
asterisk (*), are treated as literals and checked accordingly. The values may not
contain any commas or blanks.
Test parameters for the command .CHK
A The variable must contain a valid arithmetic value, eg 123, 0.102 19,-- etc. If there are blanks within
the string then it is rejected.
D The variable must contain a date in the old European format dd.mm.yy[yy] or in USA date format
mm/dd/yy[yy] (declared in the M/TEXT environment table), i.e. the number of years is always to
the right. The usual separators are accepted.
E The date in the variable is checked against the new European date format (DIN 5008) yyyy-mm-dd
or yy-mm-dd. The only permitted separator is '-'.
M The variable may not be blank.
N The variable must contain a number, eg 111. If the number string contains blanks it will be
rejected.
P The variable must contain the name of a destination of the M/TEXT configuration file.
T The variable must contain the time in the valid format (DIN 5008) hh:mm:ss or hh:mm.
V Checks via a value list which follows the parameter V. The check is only of use if you are checking
for one variable with a single command and value list.
<nn> The content of the variables is limited to nn characters. This includes blanks within the character
sequence. Whenever you create user-designed model dialogs using command .IMG, you must
include the length of your insertion field. However any subsequent insertions directly into the
model line are only checked if you enter the command .CHK *nn, nn.
.CHK executes formal tests in the following modes:
• During formatting: The formal tests are also executed during formatting.
• In edit mode: Testing takes place automatically as soon as you fill in the fields in the dialog
and press <Enter>. The testing covers local variables, if so instructed. If you want to test global
variables, they must contain values before you enter the command .CHK.
If M/TEXT ascertains an error, a message will appear in the message line. The cursor then moves
to the incorrect insertion so that you can correct it.
The .CHK command accepts the following arithmetic values
• Numbers
• Thousands commas
• Decimal comma or decimal point (see M/TEXT configuration file entry <decimal-seperator>)
• Commercial entries (eg 1,-- instead of 1,00)
• Minus sign (-) after negative numbers (eg 100- for -100)
M/TEXT Classic Commands 6.26 9

Commands
• Minus sign (-) or Plus sign (+) before the numbers (eg +100- or -100)
A blank after the number in a field ends both the arithmetic and the numeric tests. Numbers
coming after the blank are not tested and are not included in arithmetic operations.
The command .CHK covers most of the tests necessary for insertions in model dialogs. For
more extensive tests, such as tests for permitted boundary values or permitted combinations of
insertions, you can use the command .MSG along with logical queries
Example .CHK
.ETX
.CHK *01,M
.CHK *02,V,Dr.,Prof.,Prof. Dr.,Dipl. Ing.,Dir. Dr.
.CHK *03,M
.CHK *04,M
.CHK *06,M
.CHK *11,M
.CHK *01,V,Frau,Herr
.CHK *06,N
.ECK
For more information see .ECK Ending Model Dialog Processing.
1.10 .COM (De)activating Commands
Use the command .COM to activate or deactivate commands and model calls during formatting.
.COM OFF|ON
Parameter Explanation
ON Commands and model calls are executed.
OFF Commands and model calls are not changed and are printed as text.
The OFF function deactivates all subsequent model calls and commands. They are not executed
during formatting but are printed as they appear in the raw text. It affects all texts, variables, line
tabs, and typographic instructions.
Any .OCL and .GRF commands which come after .COM OFF are executed but not
printed. This is also the case for typographic instructions.
Use .COM if you wish to have a printout of the raw text for the purposes of checking or
documentation. Simply enter .COM OFF in the first line of the document.
The .COM command is not valid during export.
M/TEXT Classic Commands 6.26 10

Commands
1.11 .CON Including/Excluding Sections of
Text
Use the command .CON to define sections of text which can be included or ignored during
formatting. In this way it is possible to print different versions of a single text.
.CON <nn> {INC|IGN}
.CON <nn> {ON|OFF}
The command is active in the preview, i.e. not in the editor.
Parameter Explanation
<nn> Number of the text section (1 - 9).
INC Text section <nn>, which begins following the next ON, is included in formatting
and printing. All commands, text and models in the section (which ends with
OFF) are taken into account.
IGN Text section <nn>, which begins following the next ON, is ignored; i.e. it
is neither formatted nor printed. However all commands and models are
processed except for the formatting commands.
ON Beginning of the text section, with the number <nn>. The INC or IGN condition
previously specified for this section takes effect starting here.
OFF End of the text section, with the number <nn>. The INC or IGN condition
previously specified for this section stops working.
Use the parameters ON and OFF to establish the beginning and end of a section of text. The
parameters INC and IGN determine whether the relevant section of text is to be included in the
formatting, before ON.
The default condition for all sections of text is INC. You can also use INC to re-include in the
formatting a section of text which was marked IGN.
A document can include any number of sections marked by sets of ON and OFF commands.
These can be located anywhere in the document, so the document need not therefore be
continuous. The individual sections can overlap, ie one or more lines of text can belong to two or
more sections at once.
The command .CON has many practical applications, such as the construction of standard texts.
For example bids, from different text variants: model logic selects the text variant numbered i,
which is passed directly to the command .CON in a variable.
Example: Two overlapping sections of text
.CON 1 INC
.CON 2 IGN
.STR 1 55
This sentence should begin with a few words
.CON 1 ON
go on to this part of text section ONE
.CON 2 ON
perhaps include this phrase
.CON 1 OFF
M/TEXT Classic Commands 6.26 11

Commands
Example: Two overlapping sections of text
go on to a profound thought
.CON 2 OFF
and then finish quickly.
.EST
Output
This sentence should begin with a few words, go on to this part of text 01
section ONE, and then finish quickly. 02
By changing the following two commands
.CON 1 INC in .CON 1 IGN
.CON 2 IGN in .CON 2 INC
you get the following output
Output
This sentence should consist of a few words and this 01
last part. 02
1.12 .COS Calculating a Cosine
The command .COS calculates the cosine of an angle (0 to 360°) from its arc measure, which is
given in a variable. The result is transferred to this variable
.COS *variable
Parameter Explanation
*variable Variable which contains the arc measure of an angle. After you execute .COS it
also contains the cosine of the angle.
The cosine has a minimum of 4 to a maximum of 10 places after the decimal point, depending
on how you initialize the variables used in the cosine. If the cosine value is negative, the minus
sign ('-') follows the last digit.
M/TEXT calculates cosines for a maximum of 8 π (1 π = 180°). Higher values cause M/TEXT to
interrupt the function and send an error message.
Example for the Cosinus Function
.SET *COS,0,000000 Initialize the number of decimal places
.ADD *COS,35,5 Add the degrees
.MUL *COS,3,1416 Multiply by π
.DIV *COS,180 Divide by 180
.COS *COS Calculate the cosine
For more information see .SIN Calculating a Sine.
M/TEXT Classic Commands 6.26 12

Commands
1.13 .CVR Converting a Number to Roman
Numerals
The command .CVR converts Arabic numbers into Roman numerals.
.CVR *variable
Parameter Explanation
*variable Variable whose content is to be converted into a Roman numerals. The result is
in *variable.
The contents of *variable must be a positive whole number less than 10,000.
M/TEXT does not allow you to calculate with Roman numerals. Similarly, you cannot use the
command .ADA to increase Roman numerals. However, as the following example demonstrates,
you can use a model to number paragraphs with Roman numerals
Example: Numbering paragraphs with Roman numerals
.DSC model #ROEMZAHL
.SPC 1
.ADD *ZAHL,1 Set the starting value before the first model call
.SET *ROEMZAHL,*ZAHL
.CVR *ROEMZAHL
*ROEMZAHL
1.14 .DEBUG Displaying Debug Information
in M/Workbench
The .DEBUG command can be entered in models to output messages in the log file.
.DEBUG [FATAL|ERROR|WARN|INFO|DEBUG|TRACE|ALL] <message>
When a model is explained or previewed, the messages stored with .DEBUG are output in the log
file.
You can set the lowest considered log level via the Level entry in the ini file. Select between ALL,
TRACE, DEBUG, INFO, WARN, ERROR and FATAL.
Since the message to be output can also contain variables, the value that individual variables
have at certain positions or in certain runs in the model can also be output.
1.15 .DEC Selecting Decimal Markers
In the M/TEXT configuration file mtextconf.xml the specification of the decimal separator and the
thousands separator is defined.
M/TEXT Classic Commands 6.26 13

Commands
In decimal numbers resulting from calculations, M/TEXT uses a decimal point or comma, or a
thousands point or comma, or as in Switzerland an apostrophe.
You can use the.DEC command to temporarily change the specification for the current
document.
.DEC COMMA [-]
.DEC POINT [-]
.DEC COMMA APOS
.DEC POINT APOS
Parameter Explanation
COMMA defines decimal separator = comma and thousands separator = point:
10.000,00
POINT defines decimal separator = point and thousands separator = comma:
10.000,00
[-] M/TEXT generates no thousands separator if a minus sign is present.
10000,00
A command without a minus sign cancels this mode.
COMMA APOS defines decimal separator = comma and thousands separator = apostrophe
10'000,00
POINT APOS defines decimal separator = point and thousands separator = apostrophe
10'000.00
A decimal tab set with the .PAR Tabs=(D 10.0cm) command uses the decimal separator (in
the following example the decimal comma) for positioning.
If calculation operations are performed in models, or if decimal tabs are used, then the
decimal separator in the header and footer models cannot be changed. Changing the
decimal separator in the header or footer model would affect the calculations within
the model and/or the position of decimal tabs.
1.16 .DIV Division
The command .DIV divides the content of a variable by a number. You can specify the number
directly or in a variable.
M/TEXT Classic Commands 6.26 14

Commands
.DIV *variable,<number>
Parameter Explanation
*variable Variable whose content (dividend) is divided by the divisor <number>. *variable
contains the quotient after division.
<number> The divisor <number> can be an actual value or a variable.
The command .DIV divides whole and decimal numbers. Whole numbers may count up to 15
places, decimal numbers are also permitted up to 15 places all in all, on the left and the right
of the decimal point. Thousands comma and decimal points as well as leading zeros are not
counted. The quotient contains the thousands sign and, with decimal numbers, the decimal sign.
The number of decimal places in the quotient is the same as where in the dividend before the
division. For example if you want the quotient to have up to 4 decimal places, you must use the
command .SET to initialise it with 4 decimal places before division.
For more information see .DEC Selecting Decimal Markers.
1.17 .DONEMODELOPTIONS Saving/Closing
Documents after #DONE model
In #DONE models the .DONEMODELOPTIONS command and its optional parameters <save> and
<close> control, whether a document is automatically saved and/or closed after the execution of
the #DONE model.
.DONEMODELOPTIONS <save> <close>
Parameter Explanation
<save> true|false
Per Default the document is saved after the #DONE model execution.
<close> true|false
Per Default the document is closed after the #DONE model execution.
For the sake of compatibility the following is
implemented:
• The Editor is always closed after an execution of a done model
containing .DONEMODELOPTIONS close=true.
• The Editor is never closed after an execution of a done model
containing .DONEMODELOPTIONS close=false.
• After an execution of a done model without any
explicit .DONEMODELOPTIONS close=xxx setting, the Editor is
kept open if an assignee is set and remains unchanged (if the value
of Metadata.Assignee equals to the current user GUID or if the
value of Metadata.GroupAssignee equals to one of the user role
names of current user). If the assignee changes the Editor is closed.
M/TEXT Classic Commands 6.26 15

Commands
Parameter Explanation
validationWarning= true|false
These parameters control whether or not a warning will be output during
automated saving via the done model if there are still validation errors in the
document.
1.18 .DSC Comment Line
The command .DSC creates a comment line. This is ignored during formatting.
.DSC <comment>
Parameter Explanation
<comment> Comment that may contain any character sequence. Variables will not be
processed.
Use .DSC to insert comments in a document. The command .DSC provides you with a means of
visually structuring raw text and is therefore particularly useful when you are creating models, eg
for subdivision and for explanations of model functions
M/TEXT uses the first .DSC line in a document as the document title in the directory (procedure
command LIB).
Selected lines can be commented out via <Ctrl + 7> in a way that a .DSC instruction
is inserted at the beginning of each line. Via the <Ctrl + /> key combination the .DSC
instructions at the beginning of each selected line are deleted again.
1.19 .DSC DPY Constructing Model Lines in
Document Structure
You can use the command .DSC DPY to modify the way in which model lines are constructed
to your own individual needs. We recommend that this command be entered at the end of the
model dialog definition.
.DSC DPY <comment>
Parameter Explanation
<comment> This character string can also contain local variables (*01 - *89). Any carets
used as separators are output as blanks in the model line; semicolons are not
permitted. Line tabs for positioning text and variables are denoted as <nn>.
instead of this standard model line
#LETTER;Eimer;Hr. Trog;Fassstr. 1;90434;Nürnberg;11.06.97
you could use .DSC DPY to put the following line in the document:
M/TEXT Classic Commands 6.26 16

Commands
Letter from the 11.06.97 to the Eimer firm in Nürnberg
In this way you can transfer the formal model entry to a line containing information
that conforms to the model's function. Such model lines can of course be opened in
the usual way and they then display the dialog that was defined in the model. The main
function of the command is therefore to provide a clear and informative overview of
data stored in the model.
The example above illustrates a mixture of variables (date, company name and place) and text.
This is attained via the following command:
.DSC DPY Letter from the *06 to company *01 in *05
The example below demonstrates how you achieve this in practice. Just like the previous
example, the following model #LETTER shows you how to use the command .DSC DPY.
Example: Model #LETTER with .DSC DPY
.DSC Letter model for letters to clients
.MAX *05
.IMG 04 08 S7 'First Name'
.IMG *01 04 15 A7 50 MAXLENGTH=50
.IMG 06 08 S7 'Second Name'
.IMG *02 06 15 A7 50 MAXLENGTH=50
….
.ETX
DSC ((model continued)
.DSC DPY Letter to *01 *02
.DSC ((model continued))
The command .DSC DPY should come after .ETX and after the local variables whose values are
to be used, if they have been set. However, it must be placed before the command .ECK.
After you have opened, filled and closed the model dialog, the model line modified via the .DSC
DPY command, and containing the static text and the current content of selected local variables
will be available in the document.
1.20 .DSC EXPLAINMODE Optional Display
of the Model Dialog
Via the .DSC EXPLAINMODE=1 command it is possible to define within a document that the
model dialog is not displayed while explaining the document. This setting is active until it is
changed by the next one.
.DSC EXPLAINMODE= 0 |1
M/TEXT Classic Commands 6.26 17

Commands
Parameter Explanation
0 Per Default the model dialogs are displayed and processed one by one.
1 The model dialogs are not displayed. However, the model logic is executed and
the variables are set.
The .DSC EXPLAINMODE command is not supported in the HTML Editor.
1.21 .DSC GUI HIDE Hiding Model Lines in
the Document
If you set this instruction in a model, the model line will not be shown in the document structure
of the editor.
.DSC GUI HIDE
If a model has no print output, it remains per default in the document. This is the only way that a
user can see that a model works at a particular position in the document.
1.22 .DSC GUI MODELINFO Accentuation of
Model Lines in the M/TEXT Editor
This instruction allows to accentuate a model line within the document structure of the M/TEXT
editor with a color and if desired to mark it with a symbol. In addition, a key shortcut for
executing a #done - model can be specified.
.DSC GUI MODELINFO COLOR=<color> ICON=<number> SHORTCUT=<key combination>
The instruction is part of the model definition. It can be inserted anywhere in the model, even
within a condition.
.IF (*01 = DV)
.DSC GUI MODELINFO Icon=16 Color=pink
.ELS
.DSC GUI MODELINFO Icon=41 Color= blue
.END
1.22.1 The COLOR Parameter
As COLOR you can either indicate an RGB value or a colorname.
• The value is given als RGB or CMYK value (eg. RGB(250,250,0) or
CMYK(0.0,0.2353,0.498,0.0)).
M/TEXT Classic Commands 6.26 18

Commands
• You can directly enter the names of the colors of the following list. You can also state the
names of the colors in accordance with the selected color system.
The following names can be used as <color>:
Values for the <color> parameter
black
blue
cyan
darkgrey
grey
green
lightgrey
lightyellow
magenta
orange
pink
red
white
yellow
The following names can be used if you which to select a color that is geared to the system
colors:
Color name in the system Explanation
activecaption color of active window caption
activecaptionborder color of active window caption border
activecaptiontext color of active window caption text
control color of control background (like buttons)
controldarkshadow color of control dark shadow
controlhighlight color of control highlight
controlshadow color of control shadow
controltext color of text in controls
desktop color of desktop
highlight color of highlighted text in edit fields
inactivecaption color of inactive caption
menu background color of menus
menutext color of text in menus
scrollbar color of scrollbar
text color of text in edit fields
textbackground text background in edit fields
textbackgroundhighlighted highlighted background of text in edit fields
textinactive color of text in inactive edit fields
tooltipbackground background color of tooltip window
tolltiptext text color of tooltip window
window window background color
windowborder color of window border
M/TEXT Classic Commands 6.26 19

Commands
Color name in the system Explanation
windowtext color of text in window
1.22.2 The ICON Parameter
In the M/TEXT editor, the model line can be marked with a symbol. The icons are serially
numbered from 1 to 70 and correspond to the icons you can select for the M/TEXT toolbar. It is
also possible to add further icons.
To define your own icons, you first have to create .GIF files. Each .GIF file should be between
16x16 and 20x20 pixels and have a defined transparent color. The name of the file should be
given in the following way: app<name>.gif (e.g. app70.gif).
Next, generate a zip file in which you create the following directory structure: "de\kwsoft\mtext
\editor\ui\resource". The GIF graphics have to be located in the "resource" directory. You must
then add this zip file to the class path of the editor (in the start script of the editor).
1.22.3 The SHORTCUT Parameter
The command .DSC GUI MODELINFO SHORTCUT can be used to define a key combination that
executes a #done - model.
CTRL, ALT and SHIFT can be used as modifiers, e.g. the command .DSC GUI MODELINFO
SHORTCUT=CTRL+ALT+ARROW_UP sets the keyboard shortcut CTRL + Alt + arrow up. If no
modifier is configured, CTRL is used as modifier by default. The supported key names are listed
in the org.eclipse.jface.bindings.keys.IKeyLookup.java file.
The following shortcuts are used otherwise and cannot be overwritten:
INSERT_HYPHENATION_MARK CTRL+-
EXPLAIN CTRL+D
INSERT_FAVOURITE CTRL+E
COPY CTRL+INSERT
CUT SHIFT+DELETE
PASTE SHIFT+INSERT
PASTE_AS_TEXT CTRL+SHIFT+V
PASTE_FORMATTED CTRL+T
INSERT_PAGEBREAK CTRL+ENTER
INSERT_PROTECTED_BLANK CTRL+SPACE
The following shortcut is used otherwise, but can be overwritten:
SAVE_AND_CLOSE CTRL+W
The following shortcuts to navigate the editor can be used, but this is not recommended:
wordLeft CTRL+ARROW_LEFT
markWordLeft CTRL+SHIFT+ARROW_LEFT
M/TEXT Classic Commands 6.26 20

Commands
moveCharLeft ARROW_LEFT
markCharLeft SHIFT+ARROW_LEFT
wordRight CTRL+ARROW_RIGHT
markWordRight CTRL+SHIFT+ARROW_RIGHT
moveCharRight ARROW_RIGHT
markCharRight SHIFT+ARROW_RIGHT
moveDocumentStart CTRL+HOME
markToDocumentStart CTRL+SHIFT+HOME
moveLineStart HOME
markToLineStart SHIFT+HOME
moveDocumentEnd CTRL+END
markToDocumentEnd CTRL+SHIFT+END
moveLineEnd END
markToLineEnd SHIFT+END
moveParagraphStart CTRL+ARROW_UP
markToParagraphStart CTRL+SHIFT+ARROW_UP
moveUp ARROW_UP
markUp SHIFT+ARROW_UP
moveParagraphEnd CTRL+ARROW_DOWN
markToParagraphEND CTRL+SHIFT+ARROW_DOWN
moveDown ARROW_DOWN
markDown SHIFT+ARROW_DOWN
pageDown PAGE_DOWN
markPageDown SHIFT+PAGE_DOWN
pageUp PAGE_UP
markPageUp SHIFT+PAGE_UP
deleteWordLeft CTRL+BS
deleteWordRight CTRL+DELETE
insert tab character CTRL+TAB
Also the shortcuts of the menus (CTRL+S to save etc.) can be overwritten, this is also not
recommended to avoid confusion for the user. However, since the menus are customizable, so
are the shortcuts.
1.23 .DSC GUI StyleInfo Paragraph
Templates in the Editor
Use this command to control the behaviour of predefined paragraph templates (styles) in the
editor: whether they should be displayed and under which name they should be displayed.
All paragraph templates are visible in the editor by default, save for the system’s internal
paragraph template called "default". You have to explicitly label as 'invisible' all the paragraph
templates that are not to be displayed in the editor using this command.
M/TEXT Classic Commands 6.26 21

Commands
All paragraph templates can thus be defined at a central location (e.g. in
#DOCUMENT_DEFAULTS), and you can use the .DSC GUI StyleInfo instruction to allow only a
few of them to be accessed by users in the editor.
If the styles display has to be dependent on the document type, define it in a model that
is specific to the document type.
Moreover, you can define whether the font or font color defined in a paragraph template should
be transferred too when assigning the template to an existing paragraph.
.DSC GUI StyleInfo <styleName> [inline=true|false] [DisplayName=<displayName>] [Visible=true|false]
[applyFont=true|false] [applyColor=true|false]
Parameter Explanation
Apply Color true|false
<applyColor> true : The color of the newly selected style will be applied.
false: The color of the hitherto active style remains valid.
Apply Font true|false
<applyFont> true : The font of the newly selected style will be applied.
false: The font of the hitherto active style remains valid.
Display Name If you wish, the paragraph template can be displayed under a different name
(<displayName>) in the editor.
<DisplayName>
If the name of the paragraph template contains blanks, it has to be stated
within inverted commas.
If the project is multilingual, the style name on display can be
localized using the .translation file.
Inline If you select Yes, then you will receive the template for character formatting.
Inline styles are displayed in the M/TEXT Editor in a Combobox together with
<inline> the paragraph templates, and separated by a separation line. When it comes to
inline templates, only text related properties such as the color and the font are
taken into account.
If the project is multilingual, the style name on display can be
localized using the .translation file.
Name Name of a defined paragraph template.
<styleName> You have to state this attribute. If the name of the paragraph template contains
blanks, it has to be stated within inverted commas.
If a paragraph template of this name does not exist, there will be an error
during formatting.
Visible true|false
<visible> true : The paragraph template will be displayed in the editor and can be
selected by the user (default).
false: The paragraph template will not be displayed in the editor.
M/TEXT Classic Commands 6.26 22

Commands
1.24 .DSC GUI VARIABLE Limit List of
insertable Variables
With this command the variable list of the M/TEXT Editor can be predefined via a model.
DSC GUI VARIABLE,<variable name>,[<variable description>]
Insert a variable name and optionally also a variable description as parameters to define the
restriction of the list.
This command may be embedded into an .IF statement in a way that the variable list is
dependent of the contents of other values.
1.25 .DSC KEY Defining Keywords for the
Model Browser
This notation form of the .DSC command allows you to define any number of keywords
(keywords) by which the model can be retrieved using the model browser
The keywords defined here will also be available for resource searches in M/Workbench.
.DSC KEY < keywords>
The database will be updated when the model is activated.
1.26 .DSC LIB Overwriting Document
Comment Line
Use .DSC LIB to lodge a commentary line for the document in a model. After you have opened
the model dialog in the document, the commentary lines defined in the model will be shown in
the list of documents.
.DSC LIB <comment>
You can also set variables (*variable) in the commentary.
The .DSC LIB command will only be effected if an explain has been executed. This
means that with copied documents, for example, the instruction will temporarily be
displayed in the document list but will not be saved in the database.
M/TEXT Classic Commands 6.26 23

Commands
1.27 .DSC SET Supplying Text to Local
Variable
You can use this command to assign a character string <value> to the local variable *nn. This
takes place the first time that you open the model dialog that contains this command.
As far as the model logic is concerned, this variable is now filled.
.DSC SET *nn,<value>
Parameter Explanation
*nn Local variable that is to have a value assigned to it.
nn must be between 01 and 89.
<value> <value> can be:
• a character string, which may contain blanks. It cannot begin with a blank, in
case a blank and not a comma was chosen as the separator.
• a variable, which contains the character string that is to be assigned to the
local variable.
A model can contain several of these commands, they all must come before .ETX. The command
does not work however, if the model line already contains an entry in one of the local variables.
If you use .DSC SET to initialize a value of a datamodel node the command will only be executed
if the datamodel node has no value.
• The instruction only takes effect with EXPLAIN, ie. not when printing.
• If the local variable is localized the value of the document language will be assigned
during EXPLAIN.
M/TEXT Classic Commands 6.26 24

Commands
Sample model with .DSC SET
.MAX *08
.DSC SET *03,Kind regards
.IMG MSG 'Please enter your signature'
.IMG RADIOGROUP *03 05 03 51 04 2 'Selection' TEXT
.IMG RADIOBUTTON 'Kind regards'
.IMG RADIOBUTTON 'kind regards'
.IMG RADIOBUTTON 'Yours'
.IMG RADIOEND
1.28 .DSC STG Supplying a Substring to Local
Variable
You can use this command to make sure that when opening the model dialog which contains this
instruction for the first time, the local variable *nn supplied with the contents of the variables
*variable.
.DSC STG *nn,<from>,<length>,*variable
Parameter Explanation
*nn Local variable that is to have a value assigned to it. nn must be between 01 and
89.
*variable Source variable from which the sub-string is taken.
<from> The extract starts in character position <from>.
<length> The sub-string is <length > characters long.
The parameters for this instruction correspond to those of .STG.
The instruction only takes effect with EXPLAIN, ie. not when printing. If the local
variable is localized the value corresponding to the document language will be assigned
during EXPLAIN.
For more information see .DSC SET Supplying Text to Local Variable and .STG Isolating a
Sub-String from a Variable.
1.29 .DSC TEXT Defining the Model Print
Preview for the Model Browser
This notation form of the .DSC command allows you to define a print preview for a model.
.DSC TEXT BEGIN
M/TEXT Classic Commands 6.26 25

Commands
.DSC TEXT END
The text between the parameters TEXT BEGIN and TEXT END will be displayed when the print
preview of a found model is called up in the model browser via the PREVIEW button. No format
types whatsoever are supported for this preview text. The preview text is plain text, which is
shown in the proportional font used by the client at runtime
The print preview text has to be placed at the end of a model and has to be introduced
by the command .EOJ so that it will not actually printed out.
Example: Preview
.DSC ----------------------Preview
.EOJ
.DSC TEXT BEGIN
text that can be displayed in the model browser
.DSC TEXT END
For more information see .DSC KEY Defining Keywords for the Model Browser.
1.30 .DSC TEXT HINT Defining Hints for the
Select Model Dialog
Within .DSC TEXT BEGIN and .DSC TEXT END it is possible to set the .DSC TEXT HINT command
to define hints, that will be displayed above the document preview in the Select models dialog to
simplify the model selection.
.DSC TEXT BEGIN
.DSC TEXT HINT <note>
.DSC TEXT END
A maximum of four .DSC TEXT HINT lines may be defined.
Instead of .DSC TEXT HINT you can also say .DSC TEXT HINTS.
1.31 .ECK Ending Model Dialog Processing
The command .ECK in a model indicates the end of .CHK tests and of message output via .MSG.
The command .ECK takes effect when you have finished making entries or alterations in the
model dialog.
.ECK
M/TEXT Classic Commands 6.26 26

Commands
.ECK is especially useful when you are dealing with very long models, as it means that the entire
model need not be run in edit or explain mode (instead only up to .ECK). This can lead to quicker
response times. You should put all tests, message outputs, and program calls using .PGM before
the .ECK command
It is very important to use .ECK in a model which has a loop whose end-condition depends, for
example, on the content of a global variable which gets its value from another model, or which
has no testable value until formatting time (for example system variables).
For more information see .CHK Checking the Contents of a Variable.
1.32 .ELS Introducing an Alternative in a
Logical Query
The command .ELS introduces an alternative within a logical query. Only one .ELS instruction is
allowed in a query, and the query is then closed with a single .END instruction. The document
lines, which come between .ELS and .END, constitute the alternative. This is only executed if the
query condition as a whole is not met (ie is false).
.ELS
For more information see .IF Defining a Logical Condition.
1.33 .END End of a Logical Query
The command .END closes every logical query (.IF), a loop (.WHILE) or a simple condition
(.SWITCH).
.END
For more information see .IF Defining a Logical Condition , .WHILE Defining Condition
Loops and .SWITCH Defining a Simple Condition.
1.34 .EOJ Ending Processing
The .EOJ command ends the processing and can control an additional or repeat run of the
formatting.
.EOJ
.EOJ n
.EOJ EXPRINT
.EOJ ERRPRINT
M/TEXT Classic Commands 6.26 27

Commands
.EOJ XPL
Parameter Explanation
without parameter The formatting stops at the .EOJ: the following commands are not processed.
The command .DSC TEXT BEGIN/END is interpreted.
n 1|2|3|4
• 1= Formatting is repeated after all variables are deleted. Up to 10 repetitions
are allowed. Only the last PRINT document is formatted for printing.
• 2= Formatting is repeated; the contents of all variables are retained for the
next run. Up to 10 repetitions are allowed. Only the last PRINT document is
formatted for printing.
• 3= Formatting is repeated up to 10 times, and the PRINT document is
expanded accordingly. The variables are deleted before each repetition.
• 4= Formatting is repeated up to 10 times, and the PRINT document is
expanded accordingly. Before each repetition, the variable contents of the
previous run are used but not changed.
EXPRINT Ends the formatting of the whole document, not just the current model.
ERRPRINT Ends the formatting of the whole document. An error message "Invalid print
formatting" is also produced.
XPL Ends the explain mode.
The command has to be positioned before .ECK.
For more information about calling .EOJ XPL during a dialog run or
other actions see Section 1.34.1, “.EOJ XPL - End of Explain Mode”.
You can use system variable *MT-FORMAT-COUNT to determine the number of formatting
runs. This variable contains a counter with leading zeros which has the value 000 after the first
formatting run, 001 after the second, and so on up to the tenth run (010)
Depending on the value of the parameter n, the contents of all local, system and name variables
are either deleted before the next formatting run, or are carried over into the next with the
values resulting from the previous formatting run.
You can read the counter in the system variable *MT-FORMAT-COUNT as follows and use it as a
deciding criterion in a logical query for the execution of a certain number of formatting runs.
Example 1: Single repetition with deleted variables
.ADD *SUM,1
.DSC ((Query, whether document has been formatted))
.IF (*MT-FORMAT-COUNT = 000)
.DSC ((The following .EOJ instruction formats the document again))
.EOJ 1
.END
.DSC ((The variable *SUM contains the value 1))
Example 2: Two repetitions with retained variables
.ADD *SUM,1
M/TEXT Classic Commands 6.26 28

Commands
Example 2: Two repetitions with retained variables
.DSC ((Query, whether document has been formatted))
.IF (*MT-FORMAT-COUNT = 000)
.DSC ((The following .EOJ instruction formats the document again))
.EOJ 2
.END
.DSC ((Query, whether the first formatting has been completed))
.IF (*MT-FORMAT-COUNT = 001)
.DSC ((The following .EOJ instruction formats the document again))
.EOJ 2
.END
.DSC ((The variable *SUM contains the value 3))
Example 3: Two repetitions with deleted variables
.ADD *SUM,1
.DSC ((Query, whether document has been formatted))
.IF (*MT-FORMAT-COUNT = 000)
.DSC ((The following .EOJ instruction formats the document again))
.DSC ((and the PRINT document is expanded accordingly))
.EOJ 3
.END
.DSC ((The variable *SUM contains the value 1 in the first expansion))
.DSC (Query, whether the first expansion has been completed))
.IF (*MT-FORMAT-COUNT = 001)
.DSC ((The following .EOJ instruction formats the document again))
.DSC ((and the PRINT document is expanded accordingly))
.EOJ 3
.END
.DSC ((The variable *SUM contains the value 1 in the 2nd expansion))
Example 4: One additional formatting with retained variables
.ADD *SUM,1
.DSC ((Query, whether document has been formatted))
.IF (*MT-FORMAT-COUNT = 000)
.DSC ((The following .EOJ instruction formats the document again))
.DSC ((and the PRINT document is expanded accordingly))
.EOJ 4
.END
.DSC ((he variable *SUM contains the value 2 in the 1st expansion))
When you use the command .EOJ n, you need extra CPU time and hard disk space for
the PRINT documents for each repeated or additional formatting run that you initiate.
Each additional formatting run requires the same amount of time as the first formatting
of the document. This can have a negative effect on the performance.
Tip: When working with the .EOJ n command, printing individual pages directly from
M/TEXT might not work correctly. This is because the document is not formatted for
M/TEXT Classic Commands 6.26 29

Commands
printing in its entirety. You should therefore use the print preview in which the entire
document is formatted for printing, and individual pages can be transferred correctly to
the printer.
1.34.1 .EOJ XPL - End of Explain Mode
1. Explain mode was started via 'Show all model dialogs' or 'explainDocument':
The Explain mode is ended for the current model and the rest of the document from this
code line on.
That is to say ...
• the dialog run is stopped (even if the model containing the instruction has no dialog)
• the following metadata value assignments are not executed neither in the current model
nor in the following models.
2. Explain mode was initiated by changes in the dialog of the model that contains
the .EOJ XPL instruction:
The document is put into explain mode which will be stopped for the current model and
the rest of the document from the code line .EOJ XPL on.
That is to say ...
• metadata values being assigned in the models above the current model are executed as
long as they are positioned above .ECK instructions that might appear in the code.
• metadata values that follow the instruction within the same model or in following models
are not executed.
3. Explain mode was started by other actions:
The instruction only is considered in the model that contains the instruction. The Explain
mode is stopped in the model with the .EOJ XPL code line.
That is to say metadata values that are set after the command are not executed.
In all other document models and/or done models the instruction has no effect and
metadata values that are assigned above eventual .ECK instructions are executed.
1.35 .ERR Calling the Error-handling Model
Use the .ERR command to call a model which, when a formatting error of the document occurs,
will automatically be inserted in the document at the position at which the error occurred.
In this error-handling model, the system variables made available by M/TEXT can be accessed to
locate and classify the error.
.ERR <#errorHandlingModel>
You can also call the error-handling model via the following procedure command: set
onerror <errorHandlingModel>.
M/TEXT Classic Commands 6.26 30

Commands
For more information see the Administration and Design Manual "M/Workbench for M/
TEXT - Administration and Configuration" (MWorkbench_En.pdf).
1.36 .ETX Ending the Definition of a Model
Dialog
The command .ETX indicates the end of the model dialog definition.
.ETX
For more information see .MAX Limiting Insertions in a Model Dialog.
1.37 .EXP Calculating Exponents
The command .EXP raises the base e (e = 2,71828) to the power of the content of a variable
(exponent).
.EXP *variable
Parameter Explanation
*variable Variable that initially contains the exponent and, after the .EXP command,
contains the result.
The command .EXP raises one and two figure positive and negative numbers to the power of *va
and gives the result in up to four decimal places. The range of values for the exponent is -46 to
+27.
Decimal numbers are permitted with up to 12 numbers in total, including a maximum of 10
places after the decimal point and 2 before it. The greatest possible positive exponent is 27,6310.
The result has a maximum of 10 decimal places and a minimum of 4. It can have up to 12 places
before the decimal point.
1.38 .FIELDTYPE Defining Role Based Rights
for Model Dialog Components
You can use the .FIELDTYPE command to assign role based rights to the components in model
dialogs. By this it can be controled, if dialog components are hidden, read-only or writeable for
specific users.
Once .FIELDTYPE is set it can be used in all following models of the document.
.FIELDTYPE <type name> [allowRead=<role>] [allowWrite=<role>] … [denyRead=<role>]
[denyWrite=<role>]
M/TEXT Classic Commands 6.26 31

Commands
Parameter Explanation
<'type name>' Name od the field type
The name can contain a blank in which case it has to be in appostrophes.
.FIELDTYPE administrator
allowRead=(admin)allowWrite=(admin)
These field types can be assigned to the the components of a model dialog
within the .IMG commands in the following form [fieldType=<'type name'>],
where <'type name'> is one of the field types previously defined in .FIELDTYPE
command.
.IMG *01 05 34 A7 01 MAXLENGTH=0
fieldType=administrator
<role> Name of a role which has to be defined in M/USER
<role> is a comma delimited list of M/USER role names in brackets. The list
may be empty which has the same meaning as if the parameter is compeletely
missing.
.FIELDTYPE administrator allowRead=(admin)
allowWrite=(admin)
.FIELDTYPE readonly allowRead=(everyone,admin)
allowWrite=(admin)
List of roles is retrieved from current server connection. Once retrieved,
it is cached locally so that next time you will get the list of roles for coede
completion in the workbench even without connecting.
allowRead If no field type is assigned all users are allowed to modify the field in the model
dialog.
denyRead
There is a positive and a negative list for the read and write rights. The lists are
allowWrite evaluated as follows:
denyWrite
Fields which are read only by nature (bevel, label, image) just check the 'read
right' and are invisible if the user does not have it.
1.39 .FIXME Setting the FixMe Flag
You can insert the .FIXME command in models to set a flag.
These flags can be displayed in the Eclipse task bar (menu WINDOW/SHOW VIEW/TASKS).
.FIXME <message>
If a model containing the .FIXME instruction is activated, a warning will be issued.
For more information see .TODO Setting the ToDo Flag.
M/TEXT Classic Commands 6.26 32

Commands
1.40 .FON Activating Fonts
The .FON command defines a font and assignes it to a font number <Fn>, which then can
be used to switch the font – even within a line. If the parameter font number is not set in the
command, it uses <F0> as a default.
You can only use unicode fonts because Java only supports unicode fonts. The Windings font is
therefore not supported.
The M/TEXT standard font is: .FON COURIERNEW,12,ON,0,100
Use the paragraph formatting commands .PAR or .STYLE to define the different fonts.
For more information see .STYLE Defining Paragraph Templates and .PAR Defining a
New Paragraph.
.FON <font name>,<size>,{ON|OFF|INLINE },0,[linespacing], [F n]
Parameter Explanation
<font name> name of a font which has to be defined in the M/TEXT configuration file:
<fonts>
<font-set name="standard-fonts">
<font-name-alias from-name="ARIAL" to-name="Arial"/>
<font-name-alias from-name="COURIER" to-name="Courier New"/>
</font-set>
<size> dot size of the font
Permitted values for pts are between 4 and 100, ie. 9.5.
You can define non-integral values.
ON The parameter has to be defined without being interpreted
OFF is not interpreted
INLINE The .FON command starts a new paragraph.
0 The parameter has to be defined without being interpreted.
<linespacing> Line height: possible values are integer numbers between 1 and 900.
The line height is an absolut value and can be defined independent on the
font's height.
The line height can also be changed using the command .OCL DBL
(see Section 1.70, “.OCL DBL Line Height”).
If the parameter lineSpacing is not set the default line height is
calculated as follows:
(font size + 20% of the font size) : 3 x 25 mgraf
(mgraf = 1/100 mm)
Fn This parameter defines a label (F0 to F9) for the defined font..
Using these labels <F0> to<F9> you can change fonts within a text line.
Without the definition of a label the <F0> is set.
M/TEXT Classic Commands 6.26 33

Commands
Parameter Explanation
You can use <FD> to switch back to the default font defined via .PAR.
For more information see .PAR Defining a New Paragraph.
Example for the usage of .FON
.FON ARIAL,7,ON,182,70,F7
<F7>this is in F7: Arial 7pt
.FON TIMES,11,ON,123,110
this text is still in Arial 7pt
<F0>Only this text is in Times 11pt.
.FON is only used to define a font and assign it to a font number and usually does not
perform a font switch. The only exception is, if a font is redefined, which is currently
active.
.FON ARIAL,7,ON,182,70,F7
<F7>this is in F7: Arial 7pt
.FON TIMES,11,ON,123,110,F7
this text is in Times 11pt, because the font with the font number F7,
which is still active, is redefined to TIMES 11 ist.
Because the F0 font is always active at the beginning of the document, the following
definition also works:
.FON ARIAL,10,ON,0,100[,F0]
this text is in Arial 10pt, if no other font iss et active
.FON TIMES,11,ON,0,110[,F0]
this text is in Times 11pt, because the active F0 font is redefined
1.41 .FOREACH Processing Elements of
Repeat Structures in a Loop
You can use the .FOREACH command to process elements of repeat structures in a loop.
.FOREACH $<data provider> AS $<variable>
…
.END
Parameter Explanation
$<data provider> Path of a node in the data model.
You have to reference this data model beforehand using .USES.
.FOREACH repeats this path over all sub-nodes.
AS $<variable> Name, by which the current node or the current element within the loop is
addressed.
This name is valid only up to the the closing .END command.
M/TEXT Classic Commands 6.26 34

Commands
XML file extract:
<invoice>
<contractdata>
<insurancepolicynumber>123-9871</insurancepolicynumber>
<insurancetype>car insurance</insurancetype>
<numberplate>FR-AU-1666</numberplate>
<typeofuse>social, domestic and pleasure</typeofuse>
<paymentfrequency>annual</paymentfrequency>
<totalamount>296.43</totalamount>
<additionalconditions>
<condition>Maximum anual milage 15000</condition>
<condition>Einzelgarage</condition>
<condition>private use only</condition>
</additionalconditions>
</contractdata>
</invoice>
All the elements after the 'invoice' node have been assigned in a 'invoicemapping'
mapping.
In the model, the elements of this mapping are accessed via the alias IM.
Model:
.USES invoicemapping AS $BR
.DSC loop through individual conditions in additionalconditions:
.FOREACH $BR.invoice.contractdata.additionalconditions.condition AS
$condition
.PAR
$condition
.END
Print output of the model:
Maximum annual mileage 15000
garaged
private use only
Notes
• It is possible to work with identical variable names with nested .FOREACH and .WITH
commands. In such a case, the variable of the outer command is concealed in the
scope of the inner command. For more information see .USES Referencing the Data
Model and .WITH Defining Alias Names for Data Model Nodes and Dataprovider
Functions.
• To create serial letters we recommend to use the .SERIAL instruction within the
document template. For more information see .SERIAL Creating Serial Letters within
the Data Mapping.
• A maximum of 65,000 loop passes are possible within a model. If the number of loops
exceeds this value, the system aborts processing. The passes of nested loops are
multiplied.
M/TEXT Classic Commands 6.26 35

Commands
1.42 .FORM Global Properties for
Interactive PDF Form Elements
In light of support for interactive PDF forms, each form model can reference JavaScript event
handlers using the .FORM command (or the definition in the global properties).
Selecting scripts allows you to, for example, initialize variables or other general settings that
affect the entire form. These settings are called when the situation in question occurs.
.FORM [onLoad=<js file>] [onBeforeSave=<js file>] [onAfterSave=<js file>] [onBeforeClose=<js file>]
[onBeforePrint=<js file>] [onAfterPrint=<js file>]
Java events can be activated in the following situations:
• On loading (onLoad)
• After printing (onAfterPrint)
• After saving (onAfterSave)
• Before printing (onBeforePrint)
• Before closing (onBeforeClose)
• Before saving (onBeforeSave)
1.43 .FORMFIELD Interactive PDF Form
Elements
In addition to graphic form fields, which are implemented using .GRF commands, there is also
the command .FORMFIELD, which is used to support interactive PDF form fields. Interactivity is
realized ...
• by automatically identifying the interactive form field type as a role,
• providing an explicit description and
• assigning JavaScript references to specific situations.
The following interactive field types are available: Edit field (TEXTFIELD), Checkbox, Combobox,
Radio button, Button and Signature.
M/TEXT Classic Commands 6.26 36

Commands
.FORMFIELD START x=<value with unit> y=<value with unit> interactiveInOutputFormat=<true|false>
[AnchorX=Absolute|Relative] [AnchorY=Absolute|Relative|Relative to baseline]
.FORMFIELD TEXTFIELD [<properties>]
.FORMFIELD BUTTON [<properties>]
.FORMFIELD RADIOBUTTON [<properties>]
.FORMFIELD RADIOGROUP [<properties>]
.FORMFIELD CHECKBOX [<properties>]
.FORMFIELD COMBOBOX [<properties>]
.FORMFIELD SIGNATURE [<properties>]
.FORMFIELD END
The relative or absolute formfield positioning is done via the .FORMFIELD START instruction.
Having entered this instruction in the code you can subsequently define the position in the
Properties view.
Graphic element Options
Bottom space <value with unit>
(bottom) Corresponds to the empty space between form and next paragraph.
Break After None|Page|Forced
Enforce that a page break is inserted after the form
• Page: Generates a new page after the form if there is more text.
• Forced: Generates a new page after the form. If no more text follows, an
empty page will be created.
This attribute is not bequeathed.
Break Before None|Page|Forced
• Page: Generates a new page before the form if there is more text.
M/TEXT Classic Commands 6.26 37

Commands
Graphic element Options
• Forced: Generates a new page after the form. If no more text follows, an
empty page will be created.
This attribute is not bequeathed.
Horizontal Anchor Absolute|Relative
(AnchorX) Absolute horizontal positioning of the form on the sheet (default) or
positioning relative to an anchor.
Interactive in Output Per default, interactive form fields are also interactive in the output format
Format (PDF). Use this property to deactivate this function for the entire form (No).
Keep with Next True | False
• True : the form will be kept with the following paragraph and the two will
not be split by a page break.
Keep with Previous True|False
• True: the image will be kept with the preceding paragraph and the two will
not be split by a page break.
From the previous paragraph the number of lines defined by Prevwidows are
also moved to the new page.
This attribute is not bequeathed.
Left position <value with unit>
Defines the position of the left resource border.
Minimum Space on Page <value and unit>
(minSpace) Minimum distance to the end of the page. The paragraph will be printed on a
new page if this minimum distance is exceeded.
This attribute is not bequeathed.
Position in text Through|Between
(wrap) • Through (Default): The form is placed underneath the text.
• Between: The form is placed between two paragraphs as if it was a
paragraph.
Previous Paragraph <nn>
Widows
(prevWidows) Prevwidows is valid only if the attribute KeepwithPrevious=TRUE is
set.
Number of lines of the preceding paragraph that are carried over to the
following page if the form is moved to the following page by an automatic
page break.
This attribute is not bequeathed to the following paragraph.
Space After Resolution combine|overwrite
(SpaceAfterResolution) • combine (default): Interprets the SpaceAfter attribute of form as well as the
SpaceBefore attribute of the following paragraph.
• overwrite: Interprets the SpaceAfter attribute of the form and ignores the
SpaceBefore attribute of the following paragraph.
M/TEXT Classic Commands 6.26 38

Commands
Graphic element Options
For information about the combination of Combine and Overwrite
see under Space Before Resolution.
Space Before Resolution combine|overwrite
(SpaceBeforeResolution) • combine (default): Interprets the SpaceBefore attribute of the form as well as
the SpaceAfter attribute of the previous paragraph.
• overwrite: Interprets the SpaceBefore attribute of the form and ignores the
SpaceAfter attribute of the previous paragraph.
Combinations of Overwrite and Combine
.PAR spaceAfter=1mm Distance = 1mm+2mm=3mm
OVERWRITE
(just like the combination of
.PAR spaceBefore=2mm Combine and Combine)
OVERWRITE
.PAR spaceAfter=1mm Distance = 1mm
OVERWRITE
spaceBefore is ignored.
.PAR spaceBefore=2mm
COMBINE
.PAR spaceAfter=1mm COMBINE Distance = 2mm
.PAR spaceBefore=2mm spaceAfter is ignored.
OVERWRITE
.PAR spaceAfter=1mm COMBINE Distance = 1mm+2mm=3mm
.PAR spaceBefore=2mm
COMBINE
Top position <value with unit>
(top) Defines the position of the top resource border.
This property depends on the AnchorY property: With relative
anchor, the meaning of Top corresponds to spaceBefore which is the
space between the form and the previous paragraph. With absolute
anchor, the meaning of Top – if possible – will move the form to the
Top position by adding enough empty space between the image and
the previous paragraph.
Vertical Anchor absolute |relative|relative to baseline
(AnchorY) Absolute (default): Absolute vertical positioning of the form.
Relative (relative_top): vertical positioning relative to the baseline of the
following paragraph minus the distance to the baseline in the current font.
Relative to baseline (relative): vertical positioning relative to the baseline of
the following paragraph.
Alternatively, you can display the .FORMFIELD START properties in the Syntax tree view.
M/TEXT Classic Commands 6.26 39

Commands
r
The general Definition of interactive form fields takes place using the PROPERTIES view in the
form designer.
M/TEXT Classic Commands 6.26 40

Commands
Example (Edit field):
The following section describes the individual properties of the fields.
The name of the command parameter is listed in brackets behind the property name.
Graphic element Options
Edit field • Background color (backgroundColor): Background color for
the field, can be selected using an color selection dialog (e.g.
(TEXTFIELD) backgroundColor=RGB(255,0,255)).
Default: white
• Border color (borderColor): Border color for the field, can be selected using
an color selection dialog (e.g. borderColor=RGB(255,255,128)).
Default: black
• Color (color): Font color, can be selected using an color selection dialog (e.g.
color=RGB(0,0,255)).
Default: black
• Font (font=): Select font, font size and font style (e.g. font=font('DejaVu
Sans Condensed',12.0,italic)). You can select from all the fonts defined in
mtext.conf.xml as AVAILABLE EDITOR FONTS.
Default: Courier, 12.0
M/TEXT Classic Commands 6.26 41

Commands
Graphic element Options
• Transparent (transparent): Yes: The field will be placed in the form without
a background color, with gray lines (provided they are not set to white) and
with a lighter text color.
This selection allows the field to optically blend in to the customer
application (e.g. in a saved graphic).
• Align (alignment): The text in the edit field is aligned left (=0), center (=1)
or right (=2).
• Comb field (comb): Select Yes (true) to create a comb field divided into
several fields each containing one character. The number of fields is
defined using the field Max. length, this feature supports the property
Transparent.
• Description (alternateName): The description is used when creating barrier
free documents: if you activate the option "Read Out Loud" in Adobe Acrobat
Reader, the description stipulated here will be read aloud. In addition, the
description can be used for information purposes in the user interface (e.g.
in log files or status information).
• Field name (name): Automatically assigned unique field Id (e.g. textfield1).
• Hidden (hidden): Yes (true): The field exists but is not visible. No : The field
exists and is visible.
• Max. length (maxLength): Maximum length of the text in the edit field
(integer).
Default: -1=unlimited
• Multiline (multiline): The field may contain more than one line (Yes).
• Printable: Yes (true): The field is printed during the printing process.
• Read only (readonly): Yes: The user cannot change the field's value. No :
The user can change the field's value.
• Text (text): Standard text, which can be overwritten at runtime. You can
open the editor to adjust the text by clicking once on the properties field.
Special characters can be inserted via the <Annnn>syntax where
nnnn corresponds to the Unicode Hexadecimalcode of the
character. Furthermore, the formatter supports Apostrophs in the
text.
• Editor Interactivity:
Apply changes (applyChanges): After a form field change this property
controls when an update (reexecution of the document source code) will be
done:
• On save: The data model is recalculated only before saving the document
and before showing model dialogs or performing the refresh function.
This is most suitable for values which are only supposed to be printed at
the position where they have been entered and have no other influence
on the document.
• Manual (default): As soon as a form field is changed, the editor shows an
Apply changes button in the status bar. If the button is pressed by the
user, the virtual data model nodes are recalculated and the document is
rebuild from the source and the model code reexecuted. Afterwards the
button vanishes again until the next field is changed.
M/TEXT Classic Commands 6.26 42

Commands
Graphic element Options
• Auto: The refresh will be done automatically when a value has been
changed and the entry field loses focus. This will have performance
impacts and should be used only when necessary (e.g. on a checkbox
which influences whether or not another part of a form should be shown).
Independent from the above options, if there are unapplied form
field changes, virtual data model nodes are always automatically
recalculated when saving or refreshing the document, before
explaining, insertion, deletion or resolving of models.
Variable (editorValue): This property is used to define the data model node
into which the value entered in the editor will be stored. Only fields having
this property will be interactive in the editor, fields without it will behave
exactly as before this change, i.e. will be drawn as a graphic in the editor.
This data model node (Variable, editorValue) will be defined in
addition to the existing property holding the initial value for the
field (Text). When changing the Variable value this new value will
be stored. It will also be used if no Text is defined.
• Events: JavaScript events that are triggered by specific actions (see
Section 1.43.1, “JavaScript Events”)
• Height (height): Height of the field (in cm).
• Left (x): Position on the X axis from the left side of the form.
• Top (y): Position on the Y axis from the top of the form.
• Width (width): Width of the field (in cm).
Checkbox • Printable (printable): Yes (true): The field is printed during the printing
process. No: The field is not printed during the printing process.
• Checked (checked): The check box is active (Yes (true)).
• Description (alternateName): The description is used when creating barrier
free documents: if you activate the option "Read Out Loud" in Adobe Acrobat
Reader, the description stipulated here will be read aloud. In addition, the
description can be used for information purposes in the user interface (e.g.
in log files or status information).
The description is displayed as a tooltip in the user interface when
you hover over it with the mouse.
• Field name (name): Automatically assigned unique field Id (e.g. textfield1).
• Read only (readonly): The user cannot change the field's default value.
• Editor interactivity:
Apply changes (applyChanges): After a form field change this property
controls when an update (reexecution of the document source code) will be
done:
• On save: The data model is recalculated only before saving the document
and before showing model dialogs or performing the refresh function.
This is most suitable for values which are only supposed to be printed at
the position where they have been entered and have no other influence
on the document.
• Manual (default): As soon as a form field is changed, the editor shows an
Apply changes button in the status bar. If the button is pressed by the
user, the virtual data model nodes are recalculated and the document is
M/TEXT Classic Commands 6.26 43

Commands
Graphic element Options
rebuild from the source and the model code reexecuted. Afterwards the
button vanishes again until the next field is changed.
• Auto: The refresh will be done automatically when a value has been
changed and the entry field loses focus. This will have performance
impacts and should be used only when necessary (e.g. on a checkbox
which influences whether or not another part of a form should be shown).
Independent from the above options, if there are unapplied form
field changes, virtual data model nodes are always automatically
recalculated when saving or refreshing the document, before
explaining, insertion, deletion or resolving of models.
Variable (editorValue): This property is used to define the data model node
into which the value entered in the editor will be stored. Only fields having
this property will be interactive in the editor, fields without it will behave
exactly as before this change, i.e. will be drawn as a graphic in the editor.
This data model node (Variable, editorValue) will be defined in
addition to the existing property holding the initial value for the
field (Checked). When changing the Variable value this new value
will be stored. It will also be used if no Checked is defined.
• Hidden (hidden):
Yes (true): The field exists but is not visible.
No (false): The field exists and is visible.
• Color (color): Color of the cross in the check box ((e.g.
color=RGB(255,255,0)).
• Background color (backgroundColor): Background color for
the field, can be selected using a color selection dialog (e.g.
backgroundColor=RGB(255,0,128)).
Default: white
• Border color (borderColor): Border color for the field, can be selected using
a color selection dialog (e.g. borderColor=RGB(0,255,128)).
Default: black
• Events: JavaScript events that are triggered by specific actions (see
Section 1.43.1, “JavaScript Events”)
• Left (x): Position on the X axis from the left side of the form.
• Size (size): Size of the check box (in cm)
• Top (y): Position on the Y axis from the top of the form.
Combobox • Printable (printable):
Yes (true): The field is printed during the printing process.
No (false): The field is not printed during the printing process.
• Description (alternateName): The description is used when creating barrier
free documents: if you activate the option "Read Out Loud" in Adobe Acrobat
Reader, the description stipulated here will be read aloud. In addition, the
description can be used for information purposes in the user interface (e.g.
in log files or status information).
Tip: The description is displayed as a tooltip in the user interface
when you hover over it with the mouse.
M/TEXT Classic Commands 6.26 44

Commands
Graphic element Options
• Editable (editable): Use Yes (true, default) to change the values in the value
list.
• Field name (name): Automatically assigned unique field Id (e.g. textfield1).
• Read only (readonly): The user cannot change the field's default value.
• Default value (defaultValue): Value that is set as the default value for the
field.
• Hidden (hidden):
Yes (true): The field exists but is not visible.
No (false): The field exists and is visible.
• Values (values): List of values (separated by semicolons). The values are set
using an editor. One value is entered per line.
Tip: Special characters can be inserted via the <Annnn>syntax
where nnnn corresponds to the Unicode Hexadecimalcode of the
character. Furthermore, the formatter supports Apostrophs in the
text.
• Editor interactivity:
Apply changes (applyChanges): After a form field change this property
controls when an update (reexecution of the document source code) will be
done:
• On save: The data model is recalculated only before saving the document
and before showing model dialogs or performing the refresh function.
This is most suitable for values which are only supposed to be printed at
the position where they have been entered and have no other influence
on the document.
• Manual (default): As soon as a form field is changed, the editor shows an
Apply changes button in the status bar. If the button is pressed by the
user, the virtual data model nodes are recalculated and the document is
rebuild from the source and the model code reexecuted. Afterwards the
button vanishes again until the next field is changed.
• Auto: The refresh will be done automatically when a value has been
changed and the entry field loses focus. This will have performance
impacts and should be used only when necessary (e.g. on a checkbox
which influences whether or not another part of a form should be shown).
Independent from the above options, if there are unapplied form
field changes, virtual data model nodes are always automatically
recalculated when saving or refreshing the document, before
explaining, insertion, deletion or resolving of models.
Variable (editorValue): This property is used to define the data model node
into which the value entered in the editor will be stored. Only fields having
this property will be interactive in the editor, fields without it will behave
exactly as before this change, i.e. will be drawn as a graphic in the editor.
This data model node (Variable, editorValue) will be defined in
addition to the existing property holding the initial value for
the field (DefaultValue). When changing the Variable value this
new value will be stored. It will also be used if no DefaultValue is
defined.
• Color (color): Font color, can be selected using a color selection dialog (e.g.
color=RGB(0,0,128)).
M/TEXT Classic Commands 6.26 45

Commands
Graphic element Options
Default: black
• Background color (backgroundColor): Background color for
the field, can be selected using a color selection dialog (e.g.
backgroundColor=RGB(255,0,128)).
Default: white
• Border color (borderColor): Border color for the field, can be selected using
a color selection dialog (e.g. borderColor=RGB(255,255,128)).
Default: black
• Font (font): Select font, font size and font style (e.g. font=font('DejaVu
Sans Condensed',12.0,italic)). You can select from all the fonts defined in
mtext.conf.xml as AVAILABLE EDITOR FONTS.
Default: Courier, 12.0
• Events: JavaScript events that are triggered by specific movements of the
mouse (see Section 1.43.1, “JavaScript Events”).
• Height (height): Height of the field (in cm).
• Left (x): Position on the X axis from the left side of the form.
• Top (y): Position on the Y axis from the top of the form.
• Width (width): Width of the field (in cm).
Radio button • Background color (backgroundColor): Background color for
the field, can be selected using a color selection dialog (e.g.
(RADIOBUTTON / backgroundColor=RGB(255,255,128)).
RADIOGROUP)
Default: white
• Border color (borderColor): Border color for the field, can be selected using
a color selection dialog (e.g. borderColor=RGB(255,255,128)).
Default: black
• Checked (checked): As a default, this field is not active (No). Within a group
of radio buttons, only one can be defined as active (Yes, true).
• Color (color): Font color (e.g. color=RGB(0,0,0)).
Default: black
• Description (alternateName): The description is used when creating barrier
free documents: if you activate the option "Read Out Loud" in Adobe Acrobat
Reader, the description stipulated here will be read aloud. In addition, the
description can be used for information purposes in the user interface (e.g.
in log files or status information).
Tip: The description is displayed as a tooltip in the user interface
when you hover over it with the mouse.
• Editor Interactivity:
Apply changes (applyChanges): After a form field change this property
controls when an update (reexecution of the document source code) will be
done:
• On save: The data model is recalculated only before saving the document
and before showing model dialogs or performing the refresh function.
This is most suitable for values which are only supposed to be printed at
M/TEXT Classic Commands 6.26 46

Commands
Graphic element Options
the position where they have been entered and have no other influence
on the document.
• Manual (default): As soon as a form field is changed, the editor shows an
Apply changes button in the status bar. If the button is pressed by the
user, the virtual data model nodes are recalculated and the document is
rebuild from the source and the model code reexecuted. Afterwards the
button vanishes again until the next field is changed.
• Auto: The refresh will be done automatically when a value has been
changed and the entry field loses focus. This will have performance
impacts and should be used only when necessary (e.g. on a checkbox
which influences whether or not another part of a form should be shown).
Independent from the above options, if there are unapplied form
field changes, virtual data model nodes are always automatically
recalculated when saving or refreshing the document, before
explaining, insertion, deletion or resolving of models.
Variable (editorValue): This property is used to define the data model node
into which the value entered in the editor will be stored. Only fields having
this property will be interactive in the editor, fields without it will behave
exactly as before this change, i.e. will be drawn as a graphic in the editor.
This data model node (Variable, editorValue) will be defined in
addition to the existing property holding the initial value for
the field (DefaultValue). When changing the Variable value this
new value will be stored. It will also be used if no DefaultValue is
defined.
• Events: JavaScript events that are triggered by specific movements of the
mouse (see Section 1.43.1, “JavaScript Events”).
• Field name (name): Automatically assigned unique field Id (e.g. textfield1).
• Group (Radiogroup): Enter a uniform name for every element within the
group. If the group is defined already select it from the list . You can also
define and edit a group via .
.FORMFIELD RADIOGROUP name=Responsible
alternateName='Please contact'
Only one radio button can be active within a group.
In an interactive pdf file the alternate name is displayed as a
tooltip when you hover over the group with the mouse.
• Hidden (hidden): Yes (true): The field exists but is not visible. No : The field
exists and is visible.
• Position and Size:
Left (x): Position on the X axis from the left side of the form.
Size (size): Radio button size (in cm).
Top (y): Position on the Y axis from the top of the form.
• Printable (printable): Yes (true): The field is printed during the printing
process. No (false): The field is not printed during the printing process.
• Read only (readonly): The user cannot change the field's default value.
M/TEXT Classic Commands 6.26 47

Commands
Graphic element Options
If a selection button within a group is set to Read only, the entire
group of selection buttons will also be set to Read only in the
resulting PDF.
• interactiveRepresentation: specifies the form in which the radio buttons
of the group should appear in an interactive output format. The property is
used when the document is generated via the PDF renderer (option Form
fields as non-interactive graphics in renderer must not be checked). The
property is ignored for output via the HTML renderer and other renderers,
as well as in the User Editor.
• printRepresentation: Specifies the form in which the radio buttons of the
group should appear in a non-interactive output format.
Button • Editor interactivity:
Apply changes (applyChanges): After a form field change this property
controls when an update (reexecution of the document source code) will be
done:
• On save: The data model is recalculated only before saving the document
and before showing model dialogs or performing the refresh function.
This is most suitable for values which are only supposed to be printed at
the position where they have been entered and have no other influence
on the document.
• Manual (default): As soon as a form field is changed, the editor shows an
Apply changes button in the status bar. If the button is pressed by the
user, the virtual data model nodes are recalculated and the document is
rebuild from the source and the model code reexecuted. Afterwards the
button vanishes again until the next field is changed.
• Auto: The refresh will be done automatically when a value has been
changed and the entry field loses focus. This will have performance
impacts and should be used only when necessary (e.g. on a checkbox
which influences whether or not another part of a form should be shown).
Independent from the above options, if there are unapplied form
field changes, virtual data model nodes are always automatically
recalculated when saving or refreshing the document, before
explaining, insertion, deletion or resolving of models.
Variable (editorValue): This property is used to define the data model node
into which the value entered in the editor will be stored. Only fields having
this property will be interactive in the editor, fields without it will behave
exactly as before this change, i.e. will be drawn as a graphic in the editor.
This data model node (Variable, editorValue) will be defined in
addition to the existing property holding the initial value for the
field (Checked). When changing the Variable value this new value
will be stored. It will also be used if no Checked is defined.
• Printable (printable):
Yes (true): The field is printed during the printing process.
No (false): The field is not printed during the printing process.
• Description (alternateName): The description is used when creating barrier
free documents: if you activate the option "Read Out Loud" in Adobe Acrobat
Reader, the description stipulated here will be read aloud. In addition, the
description can be used for information purposes in the user interface (e.g.
in log-in files or status information).
M/TEXT Classic Commands 6.26 48

Commands
Graphic element Options
Tip: The description is displayed as a tooltip in the user interface
when you hover over it with the mouse.
• Label (value): Button label.
Special characters can be inserted via the <Annnn>syntax where
nnnn corresponds to the Unicode Hexadecimalcode of the
character. Furthermore, the formatter supports Apostrophs in the
text.
• Field name (name): Automatically assigned unique field Id (e.g. textfield1).
• Read only (readonly): The user cannot change the field's default value.
• Hidden (hidden):
Yes (true): The field exists but is not visible.
No (false): The field exists and is visible.
• Color (color): Font color of the label when the cursor is not hovering
over the button. Can be selected using a color selection dialog (z.B.
Color=RGB(255,255,128)).
Default: black
• Active color (activeColor): Font color of the label when the cursor is
hovering over the field. Can be selected using a color selection dialog (e.g.
activeColor=RGB(0,255,128)).
Default: black
• Background color (backgroundColor): Background color of the field when
the cursor is not hovering over the button. Can be selected using a color
selection dialog (e.g. backgroundColor=RGB(255,255,0)).
Default: white
• Active background color (activebackgroundcolor): Background color of the
button when the cursor is hovering over the field. Can be selected using a
color selection dialog (e.g. activebackgroundColor=RGB(0,255,0)).
Default: pink
• Border color (borderColor): Border color of the field if the cursor is not
hovering over the button, can be selected using a color selection dialog (e.g.
borderColor=RGB(0,255,0)).
Default: black
• Active border color (activeBorderColor): Border color if the cursor is
hovering over the button, can be selected using a color selection dialog (e.g.
activeBorderColor=RGB(128,255,0)).
Default: red
• Font (font): Select font, font size and font style (e.g. font=font('DejaVu
Sans Condensed',12.0,italic)). You can select from all the fonts defined in
mtext.conf.xml as AVAILABLE EDITOR FONTS.
Default: Courier, 12.0
• Transparent (transparent): The field exists, but the background and color
are set to transparent.
M/TEXT Classic Commands 6.26 49

Commands
Graphic element Options
This selection allows the field to blend in to the customer
application.
• Events: JavaScript events that are triggered by specific movements of the
mouse (see Section 1.43.1, “JavaScript Events”).
• Height (height): Height of the field (in cm).
• Left (x): Position on the X axis from the left side of the form.
• Top (y): Position on the Y axis from the top of the form.
• Width (width): Width of the field (in cm).
Signature • Printable (printable):
Yes (true): The field is printed during the printing process.
No (false): The field is not printed during the printing process.
• Description (alternateName): The description is used when creating barrier
free documents: if you activate the option "Read Out Loud" in Adobe Acrobat
Reader, the description stipulated here will be read aloud. In addition, the
description can be used for information purposes in the user interface (e.g.
in log-in files or status information).
Tip: The description is displayed as a tooltip in the user interface
when you hover over it with the mouse.
• Field name (name): Automatically assigned unique field Id (e.g. textfield1).
• Read only (readonly): The user cannot change the field's default value.
• Hidden (hidden): Yes (true): The field exists but is not visible.
• Color (color): Font color, can be selected using a color selection dialog.
• Background color (backgroundColor): Background color of the field.
Default: white
• Border color (borderColor): Border color for the field, can be selected using
a color selection dialog.
Default: black
• Transparent (transparent): The field exists, but the background and border
colors are set to transparent (Yes, true).
Default: No
Background and border colors are visible.
This selection allows the field to blend in to the customer
application (e.g. in a saved graphic).
• Events: JavaScript events that are triggered by specific movements of the
mouse (see Section 1.43.1, “JavaScript Events”).
• Height (height): Height of the field (in cm).
• Left (x): Position on the X axis from the left side of the form.
• Top (y): Position on the Y axis from the top of the form.
M/TEXT Classic Commands 6.26 50

Commands
Graphic element Options
• Width (width): Width of the field (in cm).
1.43.1 JavaScript Events
In the Events area, you define which event (e.g. onblur, onclick ...) will trigger a certain action
using JavaScript resources. In order to make this possible, the events are assigned certain event
types and actions.
JavaScript events are ignored when interactive form fields are edited in the editor.
The following events can be selected:
• Send PDF document as an e-mail with input of the e-mail recipient
mailto:<email>
• Send PDF form files (FDF) as an e-mail with input of the e-mail recipient
mailtofdf:<email>
• Transfer PDF document with POST operations to a URL (with input of the URL for the POST
operation)
sendpost:<url>
• Open URL in web browser with input of the URL to be opened.
goto:<url>
• Script with selection of the JavaScript resource via the file system (Default)
mtx:\\<javascriptdatei mit Pfad>
JavaScript events can be triggered by the following events:
Events The action is carried out ...
On blur The field is no longer in focus.
(onBlur)
On click ... the user clicks on the field.
(onClick)
On focus ... the field comes into focus (is activated), because the user clicks on it
or uses the keyboard to navigate to it.
(onFocus)
On Modify ... the value of the field is changed. (In contrast to onValidate, this
option reacts to every keystroke, e.g. it reacts as soon as a letter is
(onModify) entered into an integer field).
On pressing the left mouse key ... the mouse is clicked.
(onMousepressed)
On release of the left mouse key ... the user lets go of the mouse button.
(onMousereseleased)
M/TEXT Classic Commands 6.26 51

Commands
Events The action is carried out ...
On validate ... the value of the field is changed. This option can check if the new
value is valid.
(onValidate)
1.44 .FRAGMENT Context Dependent
Project Resources
The fragment context is defined via the command .FRAGMENT fragment_project during document
formatting in the basic document. This means that all resources available within the assigned
fragment project will be used in the document.
The .FRAGMENT can be used with metadata and data providers - it cannot not be used
with variables.
For more information consult the "Ressource management in Serie M/" manual, chapter
"Fragment Projects".
.FRAGMENT fragment_project
Parameter Explanation
fragment_project Name of the fragment projects whose resources are to be used at
runtime.
.BASE Letters
.FRAGMENT Consulting,ENG
#Models\Paper
1.45 .FWD Forwarding Variables from
resolved Models
The.FWD command works when you resolve a model or when you enter a model that contains
the command .GET. The command affects global variables processed in the model, not local
variables (*01 to max. *89).
.FWD ON
.FWD *variable
Parameter Explanation
ON Any .SET commands, which assign values, are not placed in the document. The
contents of local variables and the names of global variables are placed in the
document.
*variable After the last command for the variable *variable, the command .SET
*variable,value is placed in the document once the model has been resolved.
M/TEXT Classic Commands 6.26 52

Commands
If you enter .FWD ON when a model is being resolved, then no .SET command, which have
the current values, assigned to them are placed in the document. This is particularly useful for
models that are to produce only text lines after they have been resolved (eg models for the active
help function, which generate commands and place them in the document).
After a model has been resolved it is not the contents of the global variables which are in the
document but rather their name *variable. Since no .SET commands are placed in the document
if .FWD ON is used, the contents of these global variables are lost and are no longer available for
PRINT editing or for subsequent models.
To avoid this, enter the command .FWD *variable after the last value assignment for a global
variable *variable in the model which is to be resolved. The following coammnd will now be
placed in the document after the model is resolved.
.SET *variable,<value>
The value of the variables is now available to be used again if need be. value contains the end
results of all previous value assignments which were in the resolved model.
You must enter a .FWD *variable command in the model for every variable which is dealt with in
this way.
1.46 .GET Resolving a Model from Within
The .GET command is used only in models. It is executed immediately after you fill out the model
dialog or after you enter the model call directly into the M/TEXT document.
.GET
Instead of the model line, your document will then contain the corresponding text lines that were
produced by the model. It will also contain all commands affecting text formatting, the contents
of the local variables, maybe also the command .SET with the (final) value assignments, as well as
the names (not contents!) of global variables.
Thus, you can treat the .GET command as a model-driven resolution of a model from within.
A model containing .GET will only be resolved in a document when the explain is executed via a
doubleclick in the document structure or via the EXPLAIN button in the toolbar.
• The .GET command must come before the command .ECK in the model.
• Make sure that the .GET command does not clash with commands that control
branching processes (such as . BSM, .NEW, .HDR etc.). In these cases, .GET will either
not react, or the commands mentioned will be ignored.
You can use the command .GET to generate other commands and put them in the document (as
in the active help function). You determine the type of command and its parameters in the model
logic based on entries in the model dialog.
1.47 .GOT Branching within a Document
With the .GOT command the formatting of a model will be continued immediately after the label
declared with .LAB.
M/TEXT Classic Commands 6.26 53

Commands
.GOT <label>
.LAB <label>
Parameter Explanation
<label> Name of the label that is unique within the document.
A label can only be used once as a branch destination in a model.
You can only use .GOT to branch inside the relevant model. You cannot branch across model
boundaries.
Combining .GOT / .LAB with .WHILE and .IF is generally allowed but it is not always
easy to comprehend the complexity of the behaviour. If such a combination cannot be
avoided, please test carefully whether the desired result can be obtained.
There can be any number of .GOT commands in a model, and these may have the same branch
destination.
Note:
A maximum of 65,000 loop passes are possible within a model. If the number of loops
exceeds this value, the system aborts processing. The passes of nested loops are
multiplied.
For more information see .LAB Specifying the Label for .GOT.
1.48 .GRF M/TEXT Graphic Commands
Use the .GRF command to create and output graphics in M/TEXT.
.GRF par
The .GRF command is also permitted between .STK nn and .STK END.
You can use the Forms Designer in M/Workbench to create graphics.
For more information see The .GRF Command for Forms.
1.49 .HDR Generating and Executing a Head
Command
After the explain of a model with an .HDR command in the M/TEXT editor the procedure
command, given as a parameter, is executed.
.HDR [PF4] <procedure command>
M/TEXT Classic Commands 6.26 54

Commands
Parameter Explanation
<procedure command> Name of the procedure command to be executed in the M/TEXT GUI.
For more information see M/TEXT Procedure Commands.
PF4 You can use the <PF4> parameter for those commands which need a
confirmation, e.g. deleting a document.
.HDR must always be followed by an .EOJ command, even inside a logical query, and .ECK must
follow .HDR. There can only be one .HDR command in a model or model nesting.
If a $xxx data model node is used in the .HDR command, its value is used "as is" (no
character will be escaped) and the escape/do not escape settings are ignored.
1.50 .IF Defining a logical Condition
The .IF command introduces a logical query. It checks whether a variable has been filled and
compares the content of a variable with that of another variable, or with a value that has been
given directly in accordance with the stated relational operator
.IF|AND|OR [not] isEmpty|isNumber|isFloat|isTime|isDate([<format>]*variable)
.IF|AND|OR [numeric|string ](*variable )<comparison><value>
.IF Date([format,]expression) <comparison> Date([format,]expression)
.IF Time([format,]expression) <comparison> Time([format,]expression)
.ELS
.END
The condition introduced by .IF can be expanded by other conditions using AND and/or OR,
whereby AND is a stronger connector than OR. These conditions have to be written one after the
other in one row.
Each condition has to be ended with .END.
Tip: Use brackets to control the logical processing and to keep the condition clear.
.IF conditions support the comparison of dates and times.
If the whole condition is met (= true), processing continues with the line that follows the last
expanding command. Otherwise, processing continues with the alternative following .ELS, or, if
no alternative is available, the line following the .END command that closes the query.
Tip: Use brackets to control the logical processing and to lay out the condition clearly.
.IF conditions can be nested. You can use .WHILE to define loops within .IF conditions and,
conversely, you can use .IF to formulate conditions within a loop.
.NGT (preventing the resolution of models) and .NDL (preventing the deletion of a
model in a document) are not supported within an .IF condition.
M/TEXT Classic Commands 6.26 55

Commands
Parameter Explanation
[not] isEmpty *variable Checks whether or not the variable (*variable) is empty.
The variable has to be placed in brackets.
isNumber(*variable) Checks whether the variable (*variable) is an integer.
The variable has to be placed in brackets.
isFloat(*variable) Checks whether the variable (*variable) is an integer or a floating-point
number.
The variable has to be placed in brackets.
isTime(*variable) Checks whether the variable (*variable) is a valid time in the format HH:mm:ss
or HH:mm.
The variable has to be placed in brackets.
resourceExists(url) Checks if the resource (url) is available.
The URL specified can be a path to a resource managed in M/TEXT or an
external URL (e.g., http://myserver.de/attachment.pdf). For example:
.IF resourceExists(#subfolder\\modelname)
Since a single backslash is interpreted as an escape character within the .IF
query, two backslashes are required in the path specification.
isDate([<format>], Checks whether the variable (*variable) is a valid time in the format given in
<format>.
*variable)
The variable has to be placed in brackets.
The <format> parameter is case-sensitive and has to be placed in
inverted commas if it contains blanks.
isDate('dd.MM.yyyy HH:mm:ss',*A)
For a detailed description of possible patterns see http://download.oracle.com/
javase/6/docs/api/java/text/SimpleDateFormat.html
If the <format> parameter is omitted, the definition of the date format in the
M/TEXT configuration file will be used.
numeric(*variable) Numeric comparison of values for .IF and .WHILE
The following rules apply in M/TEXT Classic:
• A numeric constant value can contain the figures 0 to 9 and a decimal point.
Constants consisting solely of digits and decimal points are considered as
numeric values.
• All other constant values are considered alphanumeric values.
• Variables are always assumed to be alphanumeric values.
• Numeric(*xx) forces a variable to be handled as a numeric value.
• To ensure that a constant is treated as an alphanumeric value, use single or
double quotation marks. For example, the constant '000' is an alphanumeric
value of 000, but without the quotation marks, it would be treated as the
number 0.
Whether or not a comparison is carried out numerically or alphanumerically is
decided based on this rule:
M/TEXT Classic Commands 6.26 56

Commands
Parameter Explanation
• If at least comparison value of the conditions are numeric in accordance with
the conditions listed above, a numerical comparison will be carried out.
• Multiple combined values will always be treated as alphanumeric.
There are cases where a comparison value is interpreted as a number
(e.g. 00.00.00) even though an alphanumeric comparison was
intended. If the conversion to a number fails during the numerical
comparison, the system ignores the error and instead performs an
alphanumeric comparison.
Example:
.IF *A>*B - in this case, an alphanumeric comparison is
always carried out, independent of the value of the
variables.
.IF numeric(*A)>*B - in this case, the comparison will be
numeric.
.IF *A>9 - here, too, the comparison will be numeric
(the right-hand expression is a number)
.IF *A>9*B - in this case, the comparison will be
alphanumeric.
.IF numeric(*A)>9*B - in this case, the comparison will be
numeric (the left-hand expression is a number)
string(*variable) Variable, whose content is compared alphanumerically with the <value>
relational operand. The variable has to be placed in brackets.
*variable
A string comparison will take place by default.
Date([format,]expression) format is set optionally. Default value is the date or time format configured in
the global settings of the mtext.conf.xml.
Time([format,]expression)
If the format is given, it can be any combination of date and time formatting
tokens. The parser recognizes the format part in that it is in apostrophes or
quotes or starts by a non-digit letter (other than $ or *). Variables need to be
put into quotes.
For more information see the "Date and Time Patterns" chapter of
the documenthttp://docs.oracle.com/javase/7/docs/api/
java/text/SimpleDateFormat.html. Please note that upper and
lowercase letters have different meanings (e.g. 'D' is the day in year
while 'd' is the day in month).
expression can be any combination of variables, data model references and
literals. Internally, the Date() and Time() function convert the given string into a
number (number of milliseconds since January 1, 1970, 00:00:00 GMT). The .IF
comparison is done on this numeric value.
The syntax does not insist on the exact number of digits (e.g. the
format HH:mm will accept 9:23 and also 9:23:15, taking just the hours
and minutes from it.)
Examples:
.SET *A,12.
.SET *B,5.
.SET *C,1988
.IF Date('d.M.y',*A*B*C) < Date('d.M.y',1.1.1990)
...
.IF Time(*TIME) > Time(12:00)
<value> <value> contains the relational operand as a variable or as a direct value.
Constants consisting solely of digits and decimal points are considered as
numeric values. If at least one of the comparison values in the condition is
numeric, a numeric comparison is performed.
M/TEXT Classic Commands 6.26 57

Commands
Parameter Explanation
If the direct value contains blanks, it has to be placed within inverted
commas ('this is the value'). If the inverted comma is needed as a
character within the direct value, the inverted comma has to be
preceded by the backslash (\) acting as an escape character, e.g.: 'Willi
\'s Sausage Kiosk'
Besides apostrophe and quotation mark, backslash is needed to
escape <, >, =, *, $, ( and ).
<comparison> Possible relational operators are:
= (equal to) >= (greater than or equal to)> (greater than)< (less than)<= (less
than or equal to)<> (not equal to)
You can also use the .IF command within the .IMG command to construct the model
dialog so that the appearance of dialog elements can be linked to conditions.
Example: Nested .IF
.IF not isEmpty(*01)
.PAR style=normal tabs=(left 4.5cm,right 16cm)
Insurance numberr:;*NUMBER;*DATE
.IF not isEmpty(*02)
.PAR
Insurance type:;*TYPE
.END
.ELS
.IF not isEmpty(*02)
.PAR style=normal tabs=(left 4.5cm,right 16cm)
Insurance type:;*TYPE;*DATE
.ELS
.PAR style=normal tabs=(right 16cm)
;*DATE
.END
.END
Example: .IF with AND and OR combination
.IF (*BNAME=UN_A OR *BNAME=UN_A_SCHUTZ) AND (*M_ID=01 OR *M_ID=06)
I agree ….
.END
M/TEXT Classic Commands 6.26 58

Commands
Example: .IF with date and time comparison
Explanation: The #dates model calls the #testdate model to execute tests.
#dates:
.FON SANS,11,ON,,110
#testdate;31.5.;12.6.;d.M.
#testdate;31.5.1980;12.6.1976
#testdate;16:02:11;16:25:10;HH:mm:ss
#testdate;31.1.14;31.01.2014;d.M.y
#testdate;16:11:33;24:00;H:m
#testdate;16:11:33;16:11:44;H:m
#testdate:
.PAR spaceBefore=0.4cm
*01 - *02 (*03)
.IF isEmpty(*03)
.IF isDate(*01)
.PAR spaceBefore=0.1cm
*01 is date
.END
.IF isDate(*02)
.PAR spaceBefore=0.1cm
*02 is date
.END
.PAR spaceBefore=0.1cm
.IF Date(*01)<Date(*02)
*01 < *02
.END
.IF Date(*01)=Date(*02)
*01 = *02
.END
.IF Date(*01)>Date(*02)
*01 > *02
.END
.ELS
.IF isDate('*03',*01)
.PAR spaceBefore=0.1cm
*01 is date
.END
.IF isDate('*03',*02)
.PAR spaceBefore=0.1cm
*02 is date
.END
.PAR spaceBefore=0.1cm
.IF Date('*03',*01)<Date('*03',*02)
*01 < *02
.END
.IF Date('*03',*01)=Date('*03',*02)
*01 = *02
.END
.IF Date('*03',*01)>Date('*03',*02)
*01 > *02
.END
.END
For more information see .WHILE Defining Condition Loops.
1.51 .IMAGE Inserting an External resource
You can use the .IMAGE command to insert an external resource.
M/TEXT Classic Commands 6.26 59

Commands
.IMAGE <properties>
Available Properties
Property Explanation
Main
Description The text entered here will be output as an alternative to the image if the
document is rendered in PDF/UA or HTML.
The description can be set in multiple languages using the
localization dialog, and will be selected at run time based on the
current document language.
Frame true|false
true frames the resource.
Hidden/Protected true|false
(hidden) • true: The image is displayed in the editor and in all destinations – but only
in the destinations where the option ‚Show hidden/protected elements‘ in
the configuration file is activated.
Hyperlink Jump target of a hyperlink (e.g. https://www.kwsoft.de). Click on the image in
the document to jump to the link address.
(link)
Id Unique symbolic Id.
The Id is transferred to output formats that includes structure information
(e.g. HTML), and can, for example, be used to address elements in "Styling
Languages" (e.g. CSS for HTML-Output).
The Id is also used to name a graphic container in the Graphics Objects
view (e.g. Id='Graphics').
Position in text Through|Between
M/TEXT Classic Commands 6.26 60

Commands
Available Properties
Property Explanation
(wrap) • Through (Default): The image is placed underneath the text.
• Between: The image is placed between two paragraphs as if it was a
paragraph.
Role in output structure Artifact| Figure
(Role) Use the .IMAGE role to select a standard structure type for paragraphs as
defined in the PDF specifications. It contains running text or other elements
of 'normal' paragraphs (as opposed to special layouts such as spreadsheets
or lists). It will then be used when creating output formats containing
structure information.
You can find more information under "Creating Accessible PDF/UA
Documents using M/TEXT" in the manual "M/Workbench for M/TEXT
- Administration and Configuration" (MWorkbench_En.pdf).
• Artifact: Elements that are not output as content (e.g. page numbers,
images used for purely decorative purposes).
• Figure : Element with graphic content.
Rotation <nn>
Turns the resource around a specific angle.
URL URL of the resource (PDF or TIFF)
• Inserting an external resource: Url='file:/<path>/<name of the
graphic>'
• Inserting an M/TEXT resource: Url='<folder>/<name of the
graphic>'
Only a single page of a resource can be included by one .IMAGE command.
To include a multi-page resource you have to enter a corresponding number
of .IMAGE commands in combination with the parameter ?page=nn, which
defines page number of the resource.
Url='file:/d:/Letter.pdf?page=2'
URL entries in general are case sensitiv!
All output formats are supported for the TIFF format. An inculded PDF
resource file is taken over 1:1 for the PDF output format. For all other output
formats it converted.
A barcode can also be referenced via a .IMAGE command.
• Barcode: .IMAGE URL='barcode://Barcode1' Top=2397 Left=2635
Barcodes can be defined using both a set position (.OCL BAR
POSITION=yyy,xxx) or an INLINE command. Both types of barcode
definition can be referenced.
Graphics containing a barcode can be assigned all the properties
in this table. Not only that, the contents of the barcode in these
cases can also be changed via the form designer.
Position and Size
Bottom space <value with unit>
M/TEXT Classic Commands 6.26 61

Commands
Available Properties
Property Explanation
(bottom) Corresponds to the empty space between image and next paragraph.
Height <value with unit>
Defines the height of the resource.
Horizontal Anchor absolute|relative
(AnchorX) Absolute horizontal positioning of the image on the sheet or relative
positioning depending on the anchor.
Left <value with unit>
Defines the position of the left resource border.
Top space <value with unit>
(top) Defines the position of the top resource border.
This property depends on the AnchorY property:With relative
anchor, the meaning of Top corresponds to spaceBefore which is
the space between the image and the previous paragraph. With
absolute anchor, the meaning of Top – if possible – will move the
image to the Top position by adding enough empty space between
the image and the previous paragraph.
Vertical Anchor absolute|relative|relative to baseline
(AnchorY) absolute: Absolute vertical position of the image on the sheet as measured
from the top edge of the sheet.
relative (relative_top): Relative vertical positioning to the baseline of the
following paragraph minus the distance to the baseline in the current font.
relative to baseline: (relative): Relative vertical positioning to the baseline of
the following paragraph.
For compatibility reasons Relative and Relative_top behave in the
same way.
Width <value with unit>
Defines the width of the resource
Wrapping
Break After None|Page|Forced
Enforce that a page break is inserted after the image
• Page: Generates a new page after the image if there is more text.
• Forced: Generates a new page after the image. If no more text follows, an
empty page will be created.
M/TEXT Classic Commands 6.26 62

Commands
Available Properties
Property Explanation
This attribute is not bequeathed.
Break Before None|Page|Forced
• Page: Generates a new page before the image if there is more text.
• Forced: Generates a new page after the image. If no more text follows, an
empty page will be created.
This attribute is not bequeathed.
Keep with Next True | False
• True : the image will be kept with the following paragraph and the two will
not be split by a page break.
Keep with Previous True|False
• True: the image will be kept with the preceding paragraph and the two will
not be split by a page break.
From the previous paragraph the number of lines defined by Prevwidows
are also moved to the new page.
This attribute is not bequeathed.
Minimum Space on Page <value and unit>
(minSpace) Minimum distance to the end of the page. The paragraph will be printed on
a new page if this minimum distance is exceeded.
This attribute is not bequeathed.
Previous Paragraph Widows <nn>
(prevWidows)
Prevwidows is valid only if the attribute KeepwithPrevious=TRUE is
set.
Number of lines of the preceding paragraph that are carried over to the
following page if the image is moved to the following page by an automatic
page break.
This attribute is not bequeathed to the following paragraph.
Space After Resolution combine|overwrite
SpaceAfterResolution • combine (default): Interprets the SpaceAfter attribute of image as well as
the SpaceBefore attribute of the following paragraph.
• overwrite: Interprets the SpaceAfter attribute of the image and ignores
the SpaceBefore attribute of the following paragraph.
For information about the combination of Combine and Overwrite
see under Space Before Resolution.
Space Before Resolution combine|overwrite
SpaceBeforeResolution • combine (default): Interprets the SpaceBefore attribute of the image as
well as the SpaceAfter attribute of the previous paragraph.
M/TEXT Classic Commands 6.26 63

Commands
Available Properties
Property Explanation
• overwrite: Interprets the SpaceBefore attribute of the image and ignores
the SpaceAfter attribute of the previous paragraph.
Combinations of Overwrite and Combine
.PAR spaceAfter=1mm Distance = 1mm+2mm=3mm
OVERWRITE
(just like the combination of
.PAR spaceBefore=2mm Combine and Combine)
OVERWRITE
.PAR spaceAfter=1mm Distance = 1mm
OVERWRITE
spaceBefore is ignored.
.PAR spaceBefore=2mm
COMBINE
.PAR spaceAfter=1mm Distance = 2mm
COMBINE
spaceAfter is ignored.
.PAR spaceBefore=2mm
OVERWRITE
.PAR spaceAfter=1mm Distance = 1mm+2mm=3mm
COMBINE
.PAR spaceBefore=2mm
COMBINE
1.51.1 Inline images in the text
There are use cases, in which images should be produced inside of paragraph text lines.
As .IMAGE only supports images between paragraphs or in the background the <img ...> tag
has been implemented to embed inline images in the text flow.
An inline image is treated as if it were a single character of text. It is placed into the current text
line and the next ordinary character is positioned after it.
Example:
The inline tag is entered in the model code.
Syntax sample:
.PAR
This log <img url="kwlogo.png" heigth=12pt baselineShift=-4pt> is
positioned right in the middle of a paragraph.
The inline tag definition is supported by code completion (<Ctrl + space>).
M/TEXT Classic Commands 6.26 64

Commands
The following parameters are available:
Parameter Explanation
url Name of the image file in the project or a referenced project or the URL of the
resource to be embedded (PDF or TIFF).
• Inserting an external resource: Url='file:/<path>/<name of the
graphic>'
• Inserting an M/TEXT resource: Url='<folder>/<name of the
graphic>'
width Ths parameter is optional.
height If none of the parameters is given, the image size will be adjusted to fit into
the text. If just one dimension is given, the other dimension is computed to
maintain the aspect ratio of the original image. If both are given, the image will
be centered in the given rectangle to maintain its aspect ratio.
baselineShift Without this parameter, the image will be positioned with its bottom border
on the baseline of the current text line. This parameter controls the shifting of
the bottom border from the baseline. A negative value moves the image down,
a positive one moves it up.
The shift has no influence on the image size, but might influence the
line height.
border true|false
If true the parameter draws a simple border around the image.
description Description to associate with the image in accessible PDF and in HTML.
hidden true|false
With true the image is hidden - unless the option Show hidden content is
configured in the destination.
link Jump target of a hyperlink (e.g. https://www.kwsoft.de).
Click on the image in the document to jump to the link address.
role Content role for accessible PDF.
For more information see the parameter Role in output structure in
the Section 1.51, “.IMAGE Inserting an External resource” section.
rotation Rotation of the image.
Only the values 0, 90, 180 and 270 are supported by the renderers. The values
90 and 270 switch the meaning of the width and height parameters.
M/TEXT Classic Commands 6.26 65

Commands
1.52 .IMG Designing a Model Dialog
The model designer in M/Workbench automatically generates the .IMG instruction.
Note:
You can also use the .IF command within the .IMG command to construct the model
dialog so that the appearance of dialog elements can be linked to conditions.
For more information see Overview: The .IMG Command.
1.53 .INC Including one Document in
another during Formatting
The command .INC calls a document into another document and integrates it into that
document as text during formatting.
.INC \<folder>\...\<document> [resolve=true|false]
Parameter Explanation
<document> name of the document being called (Include document)
resolve true|false
Documents and models can be included in document templates.
True: The document or model will be resolved while being opened for the first
time in the Editor.
When formatting a document in which another document has been included via .INC, the .INC
command is interpreted as if the text of the INCLUDE document is located at the position of the
command.
A document called with the command .INC may in turn contain an .INC command; the maximum
number of documents, which can be nested in this way, is ten.
If you wish to incorporate password-protected documents using .INC, you must first execute the
command .PWI with the document's password.
Example: using the .INC function
.DSC Handbuch XYZ
.INC TITELBLATT
.INC VORWORT
.INC INHALTSVERZ
.PWI GEHEIM Next .INC document is password-protected
.INC ABSCHNITT1 Password-protected INCLUDE document
.INC ABSCHNITT2
.INC ABSCHNITT3
.INC ANHANG
.INC INDEX
M/TEXT Classic Commands 6.26 66

Commands
For more information see .PWI Password for an Include Document.
1.54 .IP Defining Insertion Points Within a
Protected Template
The command .IP (Insertion Point) is used in document templates and defines insertion points in
protected documents (.PRO ON). It defines places (insertion points) in the document where the
user is allowed to insert text or models at runtime. The rules file *.mipr (mtext insertion point
rule) specifies exactly which models may be inserted at the given position.
For more information see the "Insertion Points" chapter of the manual "M/TEXT Classic -
Text administration".
.IP START <rules .mipr>
.IP END
Parameter Menaing
START insertion point start
Defines start of an area in document where models, text or both can be
inserted.
END end of an insertion point
<rules.mipr> points to the insertion point rules resource (file extension mipr – mtext
insertion point rule), which specifies what exactly may be inserted at the given
position.
• Allow text insertion: The user is allowed to insert, modify or delete text in
the insertion point and he is allowed to resolve models.
• Allow model insertion: The user is allowed to insert and delete models. If
this option is activated, models can be inserted via the model search dialog.
The Model search dialog displays only the allowed models. If neither allow
models nor allowed models query is specified then the model search dialog
displays all models as usually. The model search dialog restricted by definig a
static list of allowed models or by a dynamic list based on meta data:
M/TEXT Classic Commands 6.26 67

Commands
Parameter Menaing
• Allowed models: list of model names that can be inserted here.
• Allowed models query: metadata query specifying models that can be
inserted.
If both the static list and query is specified then the two lists are merged
together.
Insertion points may not be nested. Starting a new insertion point does automatically
end the previous insertion point.
You cannot use insertion points within .FOREACH loops.
For more information see .PRO Protecting a Document Section.
1.55 .JS Including Functions from JavaScript
Files
The .JS command integrates JavaScript functions from a .js file into a model.
.JS <JavaScript filename> as $<alias>
Within the model, the included functions can be addressed as $<alias>.
Code completion is available for this command.
Javascript functions ...
• can return single values.
• can be used directly in the text or commands (e.g. in a condition as .IF or .FOREACH).
• can be called with different parameters (variables, datamodel nodes, constants).
• can contain data providers of type DataNode and variables of type string that are handled as
valid JavaScript properties.
We recommend to use (calculated) datamodel nodes to provide calculated values rather
than including JavaScript expressions directly in the model source. Like this data and
document content remain properly separated.
Javascript example:
M/TEXT Classic Commands 6.26 68

Commands
Calling selected functions from a model:
Result in the document:
2015-07-29
29.07.2015
Hello Otto
1.56 .KEY Putting Meta Data to the MFD
Document
Use the .KEY command to put neutral metadata in the MFD document.
.KEY [ValidFor=DOCUMENT|PAGE|JOB] <name>,<value>
M/TEXT Classic Commands 6.26 69

Commands
These metadata apply to the whole document by default and are placed at the beginning of the
MFD file. Use the ValidFor=PAGE parameter to place these metadata on individual pages in the
MFD file. If you use the setting ValidFor=JOB, they will be placed for the job only.
When the documents are rendered, these neutral metadata will be converted into output-
specific metadata. Output-specific metadata for AFP are NOP and TLE, for example, and XMP for
PDF. You also have to define a metadata block within the renderer definition of the mtext.conf.xml
configuration file.
If you wish, you can include a customer-specific Java class within the definition of the
separate destinations in the mtext.conf.xml configuration file. This Java class implements
the interface key handler. It receives the information <name>,<value> and can process
this information further.
For more information see the manual "M/TEXT Classic - Text administration".
1.57 .LAB Specifying the Label for .GOT
The command .LAB marks the target (<label>) for a direct jump within a document initiated by
the command .GOT.
.LAB <label>
Any given label can appear in only one .LAB command in a model.
Parameter Explanation
<label> Name of the label, unique within a model
A maximum of 65,000 loop passes are possible within a model. If the number of loops
exceeds this value, the system aborts processing. The passes of nested loops are
multiplied.
For more information see .GOT Branching within a Document.
1.58 .LAYOUT Defining Page Settings
The .LAYOUT command defines the page layout and you can use it to select a layout for specified
section pages. With the .SECTION command you have direct access to the predefined layout
definitions.
.LAYOUT <name>[sectionProperty=xx]
In order to avoid undesirable results, please do not redefine the name for the page
layout in the document.
The .LAYOUT properties can be entered via the PROPERTIES view:
M/TEXT Classic Commands 6.26 70

Commands
The properties in the DESIGN view and the corresponding parameters in the CODE view have the
following meaning:
Parameter Explanation
Main
Endnote separator Defines formatting and position of the endnote separator.
The settings are done in the following dialog:
For more informatioin see Section 1.69, “.NOTE Add Footnote/
Endnote” and Section 1.78, “.SECTION Defining a New Section”.
Footer An existing model for a footer can be entered here.
The model is activated at every page break and formats the footer of the
current page before the next page begins. Per default, the footer does not
appear on the last page (see also the footeronlastpage parameter under
Section 1.78, “.SECTION Defining a New Section”).
• In footers, it is not allowed to use local variables.
• According to the document structure, gobal variables which are
set in a document via model, may contain incorrect values in the
Editor if there are condition evaluations in the footer. The same
M/TEXT Classic Commands 6.26 71

Commands
Parameter Explanation
happens with global variables in logical queries that are set in
footers. These may contain incorrect values in the document. For
this these constellations should be intensely tested before they are
used.
Examples (not reliable)
set variable in header/footer,
-> check variable in document
set variable in document,
-> check variable in header/footer
Examples (reliable)
set variable in document
-> check variable in document
set variable in header/footer
-> check variable in header/footer
set variable in document
-> check variable in document
-> print in header/footer
set variable in header/footer
-> check variable in header/footer
-> print variable in document
You can switch off the footer for the document section using the
value none.
Footnote separator Defines formatting and position of the footnote separator.
The settings are done in the following dialog:
For more informatioin see Section 1.69, “.NOTE Add Footnote/
Endnote” and Section 1.78, “.SECTION Defining a New Section”.
Header An existing model for a header can be entered here.
• In headers, it is not allowed to use local variables.
• According to the document structure, gobal variables which are set
in a document via model, may contain incorrect values in the Editor
if there are condition evaluations in the header. The same happens
with global variables in logical queries that are set in headers.
These may contain incorrect values in the document. For this these
constellations should be intensely tested before they are used.
M/TEXT Classic Commands 6.26 72

Commands
Parameter Explanation
Examples (not reliable)
set variable in header/footer,
-> check variable in document
set variable in document,
-> check variable in header/footer
Examples (reliable)
set variable in document
-> check variable in document
set variable in header/footer
-> check variable in header/footer
set variable in document
-> check variable in document
-> print in header/footer
set variable in header/footer
-> check variable in header/footer
-> print variable in document
You can switch off the header for the document section using the
value none.
Name Name of the layout definition. You can refer to this layout name when you set
the Layout parameter in the .SECTION command.
Parent Layout The parameter layout=<parent_layout_name> defines standard settings that are
bequeathed to all layouts. In this way, only those properties that differ from the
(layout) standard need to be defined in the inheriting layouts.
Page Layout
Bottom Margin <nn><unit>
(marginBottom) Defines the height of the text-free margin: bottom.
Default: 51.52mm
Footer Height <nn> <unit>
Distance of the text-free section to the bottom edge of the sheet.
Header Height <nn> <unit>
Distance of the text-free section to the top edge of the sheet.
Landscape true|false
Switching between portrait and landscape.
for the combined effects of the landscape and paperSize attributes:
.SECTION Landscape=true PaperSize=(10cm,5cm)
produces pages with a width of 5cm and a height of 10cm
.SECTION Landscape=false PaperSize=(10cm,5cm)
produces pages with a width of 10cm and a height of 5cm
.SECTION Landscape=true PaperSize=A5
produces pages with a width of 21cm and a height of 14.8cm
Left Margin <nn> <unit>
marginLeft Defines the width of the text-free margin: left
If no value is defined the standard textoffset value Left of the global settings in
the mtext.conf.xml is used as a default.
M/TEXT Classic Commands 6.26 73

Commands
Parameter Explanation
Page Content Height <nn> <unit>
(contentHeight) Defines the hight of the printable section of the page – different from paperSize
attribut.
This attribute should not be used, it is supported for compatability
reasons.
Use the attributs topMargin, bottomMargin, headerHeight and footerHeight to
define the printable section of the page.
If the contentHeight attribute is defined, the attributs bottomMargin and
footerHeight are ignored.
Paper Size <paper_size_name>|(<nn>,<nn>)
Defines the paper size via the selection of predefined formats or via a user-
defined paper size (<nn>,<nn>).
Default: A4
Right Margin <nn> <unit>
(marginRight) Defines the width of the text-free margin: right.
Top Margin <nn><unit>
marginTop Defines the height of the text-free margin: top
If no value is defined the standard textoffset value Top of the global settings in
the mtext.conf.xml is used as a default.
Printing
Medium Map Name of an AFP medium map for the pages that will be generated with
this .SECTION.
Valid for AFP output only.
Output Tray Logical name of the output tray of the printer that is to be used to output the
document section.
The logical name is mapped on a real value for each destination in the
mtext.conf.xml configuration file.
This parameter is not yet supported for local printing.
Paper Source Logical name of the paper source of the printer (feeder) that is to be used to
output the document section.
The logical name is mapped on a real value for each destination in the
mtext.conf.xml configuration file.
M/TEXT Classic Commands 6.26 74

Commands
Parameter Explanation
This parameter will only be supported for local printing if a number is
set as the symbolic name of a paper source.
Watermark (#watermark,<nn> cm , <nn> cm)|none
Defines the watermark, and the left and top positions of the watermark as well
as the layer.
The default layer is Background, which – in contrast to Behind text – is also
placed behind graphics.
You can switch off the watermark for the document section using the
value none.
1.59 .LEN Determining the Number of
Characters in Variables
The command .LEN determines the actual length of the contents of one or more variables, and
records it in the first operand.
.LEN *variable,*va1*va2…
Parameter Explanation
*variable Variable, which will contain the length as an integer.
*va1*va2… Variables, entered one after another with no spaces, the length of whose
contents is to be determined.
The .LEN command is useful if you wish to test whether a variable meets a minimum length
requirement.
if the local variable *01 in a model dialog is the serial number of a motor vehicle, such
as BMW 750 IL, then the command
.LEN *ANZ,*01
would assign the value 10 to the variable *ANZ.
For more information see .STG Isolating a Sub-String from a Variable.
M/TEXT Classic Commands 6.26 75

Commands
1.60 .LOG Calculating Natural Logarithms
The command .LOG finds the logarithm of a number contained in a variable (a positive whole or
decimal number) on the basis of e (e = 2,71828).
.LOG *variable
Parameter Explanation
*variable variable containing the number before the .LOG command is executed. After
the procedure, *variable contains the logarithm.
The command .LOG calculates logarithms for positive whole numbers with up to 10 places.
Decimal numbers can have up to 20 places in all, with a maximum of 14 places before the
decimal point and 6 after it, or 10 either side of the point. Depending on the initialization of
the number, the natural logarithm can have up to 10 decimal places (the minimum is 4). With
negative logarithms, the minus sign is placed after the logarithm.
1.61 .LOW Converting Upper Case Letters to
Lower Case
The command .LOW converts exclusively uppercase text to lower case with initial capitals.
.LOW *variable
Parameter Explanation
*variable Variable whose upper case content is to be converted to lower case with initial
capitals.
.LOW is useful for addresses and company names that are in upper case when transferred to
M/TEXT but need to be printed in lower case with initial capitals
For more information see .UCT Converting to Upper Case.
1.62 .MAX Limiting Insertions in a Model
Dialog
The command .MAX defines the beginning and the number of insertions in the model dialog and
must come before the .IMG commands.
.MAX *nn
Parameter Explanation
*nn Number of the highest local variable: 1 to 20 in dialogs formatted with .TXT or 1
to 89 in dialogs designed using .IMG.
M/TEXT Classic Commands 6.26 76

Commands
.MAX defines how many local variables a model dialog contains.
Use the command .IMG to relate a dialog text for the model dialog to a local variable.
In the simplest example, a model consists entirely of the command .MAX. This type of model
allows the model dialog to be called and input to be inserted.
1.63 .MODEL Defining Model Properties
The .MODEL command determines whether the model will be a normal model, a form or plain
text; it also allows you to decide whether or not the model is static.
.MODEL type=Form|Normal |Plain|Watermark static=True|False title=<model title>
1.63.1 The Model Type
The parameter type=Form defines a model as a form and is automatically entered into the
model if a form is created using M/Workbench.
The default type is type=Normal, which defines a normal model. It is automatically entered into
the model if a model is created in M/Workbench.
The type=Plain parameter defines a model as plain text. This instruction is automatically
inserted in the model when plain text is created in M/Workbench.
The parameter type=Watermark defines a model as a watermark and is automatically entered
into the model if a watermark is created using M/Workbench.
In general, these models contain – as the name suggests – pure text. They are processed in an
editor comparable to the runtime environment. All the formatting possibilities available in the
editor can be effected, e.g. selection of a particular font or style.
In principle, all the effected formatting is valid only within the plain text. Thus, if a particular
font has been defined, it will apply only up to the end of the plain text. The ensuing text in the
document is in the same font as the text before the plain text.
Plain texts may not contain any logical commands whatsoever. The following instructions are
therefore not permitted within plain texts:
.ALI, .AND, .ANN, .BREAK, .BSM, .CHK, .CON, .CONTINUE, .COM, .DEBUG, .ECK, .ELS, .END,
.EOJ, .ERR, .ETX, .EXPLAINMODE, .FIXME, .FLG, .FNT, .FOREACH, .FRM, .FWD, .GET, .GOT,
.GRF, .HDR, .IF, .IFN, .IMG, .KEY, .LAB, .MAX, .MNT, .MOD, .MSG, .NEW,
.NOT, .OR, .ORN, .PGM, .PRO, .PRT, .PUT, .PWI, .STK, .TODO, .WHILE,
.WITH, .XPL, .YOU, .ZON
If you do enter a logical command in a plain text, you will receive the message that the plain text
will be converted into a normal model (type=normal).
If you open the model in M/Workbench via the OPEN WITH DEFAULT EDITOR option, the
editor that is opened will depend on the .MODEL TYPE=PLAIN|NORMAL command.
M/TEXT Classic Commands 6.26 77

Commands
1.63.2 The Singleton Flag
You have the option of limiting the use of models, so that they appear at most once within a
logical or physical document. At runtime, M/TEXT Editor's model insertion dialog will be adjusted
accordingly.
• None: As a default, the model can be added to the document as often as required.
• Once in the document: The model may only be added once to a physical M/TEXT document.
• Once in the logical document: The model may only be added once to a logical M/TEXT
document (within a physical M/TEXT document, a new logical M/TEXT document is started by
setting the Parameter pageNumberStart to 1 for .SECTION.)
.MODEL type=NORMAL singleton=physicalDocument title='Address data
changed'
1.63.3 Static Models
Every model type can be defined as a static model using the parameter static=true.
Static models significantly increase performance - both during formatting for printing and for the
print preview, and when rendering documents.
When processing a static model, the formatter saves only the first model presentation that is
formatted within a document. It is saved to the server's resource cache (initializer document).
Every additional time the program needs to access the static model, it simply uses the reference
to the formatted presentation within the cache. When creating the print format, the formatter
then uses the saved and already formatted presentation of the static model.
In order to achieve consistent results, please note the following:
• Formatting for a static model takes place within an Initializer Document; settings in the
original document are not taken into account.
.BASE <project_of_the_static_model>
#<static_model_name>
All fonts, styles, and layouts are therefore available in the static model itself or in a standard
model #DOCUMENT_DEFAULTS in the project, or in a referenced project.
The formatter skips the static model's content, meaning that styles and layouts within
the model have no effect on following paragraphs (e.g. .PAR, .SECTION).
• Static models must start on a new page. In order to guarantee this, a page break must be
inserted before the model contents:
.SECTION breakBefore=Page pageNumberStart=n
A static model can include any number of pages, and dynamic content, dependent on the
document data, can be attached to the last content produced by a static model.
• It is also possible to use a connecting form model to optically fill static models with dynamic
values (e.g. .GRF TXL, .TEXTFRAME).
This is, however, only possible if the end of the static model and the beginning of the
following model are on the same print page.
M/TEXT Classic Commands 6.26 78

Commands
You will find more information in the chapter "Static Models" in the manual "M/TEXT
Classic - Text administration".
1.63.4 Model title
The model title can be localized in order to better support multilingual output in the API or in
the user interface. Under the parameter title, enter a character string using the following syntax:
%Label;Default value, in which %Label is the key word for the value in the *.translation file.
%Label0003=TRANSLATION: Model title
If the parameter title has been set, then the program will display the title in the section of the
user interface where the model name is also displayed.
You will find more information in the chapter "Model Properties" in the M/TEXT Classic -
Text administration manual.
1.64 .MSG Issuing Model Dialog Messages
Use the command .MSG to issue user-designed error messages or a message to tell you to make
an insertion in a local variable in a model dialog.
.MSG *nn,<text>
Once checks have been successfully carried out and the user is in the model dialog, the cursor
will be at the beginning of the input field *nn specified in .MSG. The <text> specified in .MSG is in
the message line. If no value is entered for * nn, the cursor will be in the first entry field.
Parameter Explanation
*nn Field in local variable nn to which the message relates.
<text> Message text designed by user
In addition to the formal checks executed by .CHK, you can use .MSG to issue your own error
messages and information for each insertion. You can carry out more extensive checks on the
insertions according to special criteria and react with individual messages according to the
results of the checks
The command .MSG works differently in explain mode and during formatting:
• In explain mode the user makes entries in the model dialog and presses <Enter>. M/TEXT
checks the entries and, if necessary, outputs an error message. M/TEXT checks the entries
and, if necessary, outputs an error message. Even for the .IF check of interactive formfields a
message is thrown and the concerned fields get a red border. Model lines, which are entered
directly, are also checked. If there is an error then checking in the model will be interrupted.
Otherwise M/TEXT behaves as it does with the command .CHK.
• Formatting: If an error occurs during formatting, the error message will be displayed. The
document will not be printed unless another error-handling routine has been activated using
the .ERR command (see .ERR Calling the Error-handling Model ).
M/TEXT Classic Commands 6.26 79

Commands
Localizing the message text
It is possible to localize the message text based on the document language.
Example:
.IF isEmpty(*01)
.SWITCH $Metadata.DocumentLanguage
.CASE GER
.MSG *01 "Eingabe bitte"
.CASE ENG
.MSG *01 "Please enter a value"
.CASE FRA
.MSG *01 "Entrez une valeur"
.END
.END
Example: using the .MSG function
.IF isEmpty(*01)
.MSG *01,Enter your signature, please
.END
.MSG and interactive form fields
Example: using .MSG for interactive form fields with data model node
.IF $a.b=1
.MSG $a.b never enter 1 in this field
.END
If .MSG directly follows a data model node, a red border is shown around the interactive
form field when entering a wrong value. Otherwise the error message is shown in the
document structure of the model/form and the field has a blue border.
Notes:
• For purposes of security, do not use any slashes ("/") in your messages. They could be
incorrectly interpreted.
• In the context of .EOJ please note, that the messages created via .MSG are not
emitted during the first formatting runs. It is only after the last and final formatting
run that the active .MSG messages are emitted. If the .MSG commands are active
depends on the defined conditions (eg. empty variable).
For more information see .CHK Checking the Contents of a Variable , .IF Defining a
Logical Condition , etc.
1.65 .MUL Multiplication
The command .MUL multiplies the content of a variable by a number. Specify this number
directly or in a variable.
.MUL *variable,<number>
M/TEXT Classic Commands 6.26 80

Commands
Parameter Explanation
*variable Variable whose content (multiplicand) is multiplied by the actual value or
content of the variable (multiplicator). *variable contains the product after
multiplication
<number> The multiplicator <number> can be an actual value or a variable.
The command .MUL multiplies whole numbers and decimal numbers. Whole numbers may
count up to 15 places, decimal numbers are also permitted up to 15 places all in all, on the left
and the right of the decimal point. Thousands comma and decimal points as well as leading
zeros are not counted. The product contains the thousands comma and, for decimal numbers,
the decimal point.
The number of decimal places in the product is the same as the number in the multiplicand
before the calculation. If necessary, use the command .SET to initialise the multiplicand variable
with the appropriate number of decimal places before the calculation.
1.66 .NDL Preventing the Deletion of a
Model in the Document
A model containing the .NDL command cannot be deleted from the document it is located in.
.NDL
The .NDL command includes the .NGT command. This means, that the context menu
options 'Resolve Model' and 'Resolve Model inclusive internal Models' are inactive.
.NDL is not supported within an .IF condition.
You can also use the .NDL command in plain text models.
1.67 .NEW Calling a Model from within a
Model
From within one model the command .NEW passes control to another model
.NEW <#model> ((Notation 1))
.NEW <#model>,CLR ((Notation 2))
.NEW <#model>,OUT((Notation 3))
.NEW <#model>,CLR, OUT ((Notation 4))
You can use .NEW to build menu controls and other similar chain processes. Nesting may be as
deep as desired.
M/TEXT Classic Commands 6.26 81

Commands
Parameter Explanation
<#model> Name of the model to which control is passed at this point; it can be the same
as the calling model. This parameter (unlike the rest) can be transmitted in a
variable.
CLR CLR deletes the contents of the local variables (*01 - *89) and they are not
passed to the next model. If you omit the parameter CLR, the local variables are
not deleted; they are entered in the dialog of the next model.
OUT The model doing the calling is transferred into the document and a blank line
is prepared in the document for the model being called. The next model must
have a dialog. If you omit the parameter OUT, the model doing the calling is
deleted from the document and replaced by the next model.
.NEW works like .ECK in the model doing the calling. Commands, which follow .NEW, are ignored
in EXPLAIN and edit mode. They are, however, processed during formatting, and .NEW is ignored.
In general, you will use the aforementioned notations of the command .NEW for the following
applications:
Notation 1: The called model takes ...
• the variables of the calling model, if the calling and the called model are identical. The variables
can then be modified if necessary.
• the variables in the most recent model line of the document if it contains insertions, and if it is
the same as the called model but different from the calling model. If, for example, model #A
calls model #B, the insertions in #A are transferred in their entirety to #B, and #B replaces #A
in the document. Thus you can use this notation form for exchanging models when editing
Notation 2: Deleting the insertions in the called model
• The calling and the called model are the same: You can completely delete an incorrectly filled
out model dialog (eg depending on a logical query). In another application, you can call a blank
model dialog for menus, where you can select one of several options
• Calling and called model are different: You can, for example, branch to a blank model dialog
for menus within a sequence of model dialogs.
Notation 3:
This notation calls a model, generally the same model, and passes the insertions of the calling
model to it. After you modify the insertions and press <Enter>, M/TEXT places an additional
model line with the modified insertions in the document. In this way you can easily record
address data or other larger-scale data of which certain parts can be re-used.
Notation 4:
Use this notation to call a model (generally a different model) with a blank model dialog). Fill in
the fields of the called model, press <Enter>, and M/TEXT places the appropriate model line in
the document. This notation allows you to handle different types of data in a single process, such
as address data with the model #ADR, then invoice header data with #INVHEAD, and finally the
items on the invoice with #ITEM.
The next two examples illustrate applications of notation 2 and 4:
Example 1
The menu #ONE provides various possibilities for the user. The user can choose to
branch either to model #TWO-A or #TWO-B without any lines being inserted in the
M/TEXT Classic Commands 6.26 82

Commands
document. In #TWO-A the user makes a selection which calls the model #HEADER to
format an address..
Example 1: Models
#ONE (1. menu) #TWO-A (2. menu)
.MAX *02 .MAX *02
.IMG CHECKBOX *01 06 21 'Letter' TRUE=X .IMG CHECKBOX *01 06 21 'Letter' TRUE=X
FALSE= FALSE=
.IMG CHECKBOX *02 07 21 'Invoice' TRUE=X .IMG CHECKBOX *02 07 21 'Invoice' TRUE=X
FALSE= FALSE=
.ETX .ETX
.IF *01,EQ,X .IF *01,EQ,X
.NEW #TWO-A,CLR .NEW #HEADER,CLR
.END .END
.IF *02,EQ,X
.NEW #TWO-B,CLR
.END
Example 2
After the user enters the address data in #INVHEAD and keys in 'Y', the system
branches to the model #ITEM, which contains data for an invoice item. #ITEM itself can
call any number of further invoice items (#ITEM) until the invoice, with all its items, is
finished. The last model is #RESUM, which calculates total, discount, and sales tax.
Example 2: Models
#REPOS (Rechnungsposition) #REKOPF (Rechnungskopf)
.MAX *06 .MAX *12
.IMG 03 20 S7 'Description' .IMG 03 20 S7 'Customer No'
.IMG 04 20 S7 'Item price' .IMG 04 20 S7 'Company'
….. …..
.IMG CHECKBOX *06 07 20 Other items?' .IMG CHECKBOX *12 07 20 'Enter Items?'
TRUE=J FALSE=N TRUE=J FALSE=N
.ETX .ETX
.IF (*06 = J) .IF (*12 = J)
.NEW #REPOS,CLR,OUT .NEW #REPOS,CLR,OUT
.END .END
.IF (*06 = N)
.NEW #RESUM,CLR,OUT
.END
If you enter the head command EXPLAIN in display mode, M/TEXT will only display the dialog of
the calling model.
For more information see .BSM Calling the Editor and a further Model.
M/TEXT Classic Commands 6.26 83

Commands
1.67.1 .NEW in the Web Interface
.NEW is supported only with the parameter OUT in the M/TEXT web interface, that is, when the
calling module is not replaced but rather the called module is inserted after the calling module or
at the end of the document.
In general, multiple insertions of a .NEW module are prevented in the following way:
.IF isEmpty(*40)
.SET *40,X
.SET *hv_IND,1
.NEW #modules\protocol_*hv_VERSART(*hv_IND) CLR OUT
.END
This variant can also be used in the web interface; however, you have to observe the order of the
instructions:
.SET *hv_IND,1
.IF isEmpty(*40)
.SET *40,X
.DSC .SET *hv_IND,1
.NEW #modules\protocol_*hv_VERSART(*hv_IND) CLR OUT
.END
The local variable *40 prevents the model #Model\Protocol from being added to the
document more than once. Once the variable has been set, the .IF command will no
longer run. The global variable *hv_IND must be set before the conditions so that the set
value is available after the current model call.
1.68 .NGT Preventing the Resolution of
Models
The command .NGT prevents a model from being resolved.
.NGT
Models containing an .NGT command must be used in their original form. Thus you can, for
example, use .NGT to protect legally binding language in a model or text with a fixed layout.
.NGT should generally come before the first text line produced by the model. If .NGT is in the
middle of the model, the model can be resolved up to the .NGT command.
The .NGT command can be used in plain text models.
.NGT is not supported within an .IF condition.
For more information see .GET Resolving a Model from Within.
M/TEXT Classic Commands 6.26 84

Commands
1.69 .NOTE Add Footnote/Endnote
You can use the command .NOTE to define foot and end notes. These are referenced within the
document using the tag <note>. The tags can be set both in ordinary text as well as in tables or
columns.
Foot and end notes are defined in a .NOTE START/END block. Each block has a unique ID or a
unique symbolic name in inverted commas.
Please ensure that the block in which the end/footnote is defined is placed in the
document above the reference to the end/footnote definition. Otherwise the necessary
ID cannot be found. If this is the case, you will receive an error message.
Tip: In order to ensure that the necessary endnote and footnote IDs are available,
you could, for example, define a #footnotes model in the project that contains
all foot/endnote definitions for the project and is called from the project's
#DOCUMENT_DEFAULTS model.
You can add text, graphics with relative positioning etc to end or footnotes. However, tables are
only supported in footnotes. The variable value within an end/footnote corresponds to the value
that is valid at the referencing position in the document.
The following applies to the output document:
• A footnote will be output at the end of the page it is referenced on. It is located above the
footer and can be separated from the main text using a configurable separator.
• Footnotes are considered part of the paragraphs they belong to. This means that the space
required by the footnote is taken into account when implementing defined widows and
orphans.
• Endnotes are output at the end of the section they are referenced in. They are placed before
any attachments.
• All endnotes compiled after the latest .SECTION parameter produceEndnotes=true are output
at the same time. At that point, endnotes are compiled again until the next joint output within
the document.
• The referencing element is noted in superscript using the font for the current paragraph.
• The distance to the edge of the page is defined using the .SECTION parameters marginRight
and marginLeft.
• The distance to the end of the page is defined using the .SECTION parameters footerheight
and MarginBottom.
• The distance between the foot-/endnote marker and the footnote/endnote text can be defined
via a tab.
.NOTE START type=FootNote id=1
.PAR Tabs=(L 0.5cm)
Here the text of the footnote follows.
.NOTE END
• Bookmarks are not supported within end/footnotes.
• In the Editor and in the M/TEXT user interface, end and footnotes are read only, that is, they
cannot be edited.
M/TEXT Classic Commands 6.26 85

Commands
.NOTE START type=EndNote|FootNote number=auto id=<id>
.NOTE END
.NOTE START type=footnote number=auto id=id1
.PAR
This is the explaining footnote Text.
.PAR
It can consist of multiple paragraphs and can contain (relatively
positioned) images, tables, variables etc.
.NOTE END
.
.
.
.PAR
This text requires an explanation in a footnote <note id1>. The footnote
is printed at the end of this page.
The decision to output defined end notes or not is made using the command .SECTION.
The additional definition of separators between end/footnotes is made via .SECTION
or indirectly via .LAYOUT. You will find more information under Section 1.78, “.SECTION
Defining a New Section” and Section 1.58, “.LAYOUT Defining Page Settings”.
Endnote and footnote properties can be defined via the PROPERTIES view of the .NOTE
command:
Properties found in the DESIGN view, or the parameters within the CODE view, are as follows:
Parameter Explanation
Main
ID Foot and endnotes receive a unique ID, although this ID may be any value. The
ID will be added to the relevant position in the section referenced by the foot/
(id) endnote using the tag <note>.
The reference to an endnote with the id=idA is <note idA>, for
example.
A <note> tag may contain multiple footnote and endnote references
(e.g. <note id1, id2, id3>). They will be output as a comma
separated list.
Numeration auto
(number) As a standard, end and footnotes are listed in increasing numerical order
(auto). As an alternative, you can set a static numeration character (e.g. *).
The ability to select a unique numeration sequence is in planning for
the next release.
Type footnote|endnote
(type) A footnote is placed at the bottom of the page the note is referenced on,
an endnote is placed at the end of the section in which the parameter
ProduceEndnotes is set to true within the command .SECTION.
M/TEXT Classic Commands 6.26 86

Commands
Parameter Explanation
For more information see Section 1.78, “.SECTION Defining a New
Section” and Section 1.58, “.LAYOUT Defining Page Settings”.
1.70 .OCL DBL Line Height
The command .OCL DBL defines the line height for lines whose font is activated using .FON.
As an alternative, the line height can be set using the command .FON or via the
attribute Font= in the .PAR command (.PAR Font=font(SANS,10.0,100)).
.OCL DBL<nnn>
As a standard, M/TEXT texts are printed with a single space form feed. An n-line form feed has to
be set using .DBL, as necessary.
If, for example, you use this command to set a double-spaced form feed, then empty lines added
by M/TEXT will be considered 'print lines'. M/TEXT also calculates empty lines as 'print lines' for all
other form feed values, and thus changes sheets after fewer printed lines during printing.
1.71 .OCL OVL|IPS Incorporating Overlays
and Page Segments in Documents
Use the .OCL command to incorporate AFP overlays and page segments available in the AFP
library.
.OCL OVL <ovl-name> <yyyy xxxx>
.OCL IPS <ips-name> <yyyy xxxx>
Parameter Explanation
<ovl-name> The <ovl-name> and <ips-name> parameters stand for the names of the
overlays and page segments to be incorporated, respectively.
<ips-name>
<yyyy xxxx> The yyyy and xxxx parameters denote the y and x positions, respectively. The
default unit is 1/10 mm.
Examples
.OCL OVL s1samp1 0675 1100
.OCL OVL s2samp2 5cm 7cm
If the value FFFF is defined for yyyy or xxxx, current printer position is presumed. With
xxxx set to FFFF, printing starts on current line and in the column defined by yyyy.
M/TEXT Classic Commands 6.26 87

Commands
1.72 .PAR Defining a New Paragraph
The .PAR command defines a new paragraph and its attributes. You can also access previously
defined paragraph templates using the Style attribute.
.PAR [<properties>]
.PAR style= <'paragraph template name'> [<properties>]
Parameter Explanation
without parameter Defines a new paragraph whereby the properties of the previous paragraph
remain active.
The following .PAR attributes are not bequeathed:
BulletValue, KeepWithPrevious, MinSpace, PrevWidows, TopDistance,
reducemultipleblanks, BreakAfter, BreakBefore, NextCaseCorrection
If two .PAR commands without parameters are set directly after one
another, with no text in the middle, the alignment is returned to
the default. As a standard, this is left justified, but the default can be
changed via .STYLE.
<properties> Attributes that are assigned to the paragraph (see following table).
If attributes have been defined for a paragraph and no paragraph template
(style) has been assigned, the attributes of the previous paragraph that are not
overwritten by new values will remain active.
Properties of the previous paragraph that were defined via 'old,
obsolete' commands, such as .SPC or .STF, will also be bequeathed.
The keywords and parameters are not case-sensitive if they are
written out fully. The code completion in M/Workbench thus
automatically completes the keywords in lower case. However, you
can also state most of the keywords and parameters in abbreviated
form by entering the capital letters used in the attributes, e.g. a
instead of Align or sa instead of SpaceAfter.
Style The style attribute assigns a predefined paragraph template to the paragraph.
That means that the paragraph receives precisely those attributes that have
been defined in the paragraph template.
If single attributes are not set in the template, default values will be
used. Attributes of the preceding paragraph will not be taken over.
The font and color attributes are exceptions to this rule. If these
attributes are not defined in the paragraph template assigned by PAR
style, the font and font color of the previous paragraph will remain
active.
If other attributes (<properties>) have been defined for the paragraph in
addition to the paragraph template, these will also be assigned to the
paragraph in another step and, if necessary, will overwrite the values set via the
paragraph template.
For more information see .STYLE Defining Paragraph Templates.
<'paragraph template Name of the paragraph template that can be assigned to the paragraph.
name'>
The name of the template has to be placed within inverted commas if
it contains blanks.
M/TEXT Classic Commands 6.26 88

Commands
All the attributes of a paragraph always have to be defined internally. This is done
within the system via a parent template called Default, in which default values for all
the attributes of a paragraph are defined. This base template can be customised by
creating an own Default paragraph template for the customer. This Default paragraph
template may occur only once in the document. We therefore recommend that you
lodge this template in the #DOCUMENT_DEFAULTS model.
Your applications will be clearer if you observe the following recommendations:
• Create templates for the common paragraph format types with .STYLE. Attributes that
are not set will derive their values from the base Defaults template. When defining a
paragraph using .PAR style=, access the relevant paragraph template.
• Do not mix up the .PAR command with commands that are 'old' and 'obsolete'.
.STYLE Default Left=1cm Right=2cm
.STYLE Standard Left=3cm
.PAR
First paragraph has the default style because it has nothing else
specified. The default style has been altered.
.PAR
Next paragraph has the default style because it was copied from
the previous paragraph.
.PAR Left=2cm
Third paragraph has the default style copied from previous, but
its left indent is explicitely set to a different value.
.PAR
Fourth paragraph has everything copied from previous, including
the default style setting.
.PAR Style=Standard
Next one has the style standard explicitely set. Parent of
standard is the redefined default.
M/TEXT Classic Commands 6.26 89

Commands
1.72.1 Defining the parameters
The attributes for the paragraph can be defined in the PROPERTIES view:
M/TEXT Classic Commands 6.26 90

Commands
Available Properties
Keyword Explanation
Main
Color <color>
Defines the text color of the paragraph.
The color can be defined:
• Via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
.PAR Color=RGB(0,0,255)
.PAR Color=red
.PAR Color=CMYK(0.0,0.3613,0.0588,0.2017)
.PAR Color=CMYK(0.34,20%,0.782,50%)
In order to change colors within colors a paragraph you have to define paragraph
templates (.STYLE). In the text theese paragraph templates can then be accessed via
an inline style (<style paragraph template name>).
For more information see Inline Styles to Change the Font Color within a
Paragraph.
Font The font= attribute defines a default font for the paragraph.
M/TEXT Classic Commands 6.26 91

Commands
Available Properties
Keyword Explanation
Syntax:
[font ](<font name>,<point size>[,<line hight>][,< attributes>…]
The parameters <font name>, <point size> and <line hight> have the same meanings as
with the .FON command.
For more information see .FON Activating Fonts.
The parameter <attributes> can have all values mentionned under Effects.
For more information about the inline formatting see Section 1.87.2, “Inline
Styles to Change the Character Format within a Paragraph”
In the text, you can use the typographic attribute <FD> to switch from the
current font to the default font defined by font= .
Example:
.FON TIMES,12,ON,F0
.PAR align=left Font=font(ARIAL,12,bold)
Arial bold <F0> Text in Times <FD> Arial bold again
Highlight Color The highlighting of variable text is supported. Highlighting means marking of text with
a colored background. Use the dialog to select the color
(textBgColor)
There is a separate Highlight color parameter for bullets and numbering.
Hyperlink style This parameter determines how hyperlinks are displayed in the text.
(Link) If a document is printed, the real link (e.g. www.google.de) is printed in the
format of the previous .PAR command. (without blue text and underlining)
ID Unique, symbolic Id.
M/TEXT Classic Commands 6.26 92

Commands
Available Properties
Keyword Explanation
The Id is transferred to output formats that include structure information (e.g. HTML),
and can, for example, be used to address elements in "Styling Languages" (e.g. CSS for
HTML-Output).
Role in output Artifact|H|H1-H6|P
structure
Use the .PAR role to select a standard structure type for paragraphs as defined in the
(Role) PDF specifications. It contains running text or other elements of 'normal' paragraphs
(as opposed to special layouts such as spreadsheets or lists). It will then be used when
creating output formats containing structure information.
You can find more information under "Creating Accessible PDF/UA
Documents using M/TEXT" in the manual "M/Workbench for M/TEXT -
Administration and Configuration" (MWorkbench_En.pdf).
• Artifact: Elements that are not output as content (e.g. page numbers, images used
for purely decorative purposes).
• H (Heading): Heading as an element for dividing document content. It should be
placed at the beginning of the section.
In complex documents, we recommend only using this type of heading
with numeration.
• H1-H6 (Heading): Headings with different levels for applications that do not possess
the capability to organize their sections in a hierarchy.
• P (Paragraph): Section of text on a low document level.
Style The Style attribute assigns a predefined paragraph template to the paragraph. That
means that the paragraph receives precisely those attributes that have been defined
in the paragraph template.
If single attributes are not set in the template, default values will be used.
Attributes of the preceding paragraph will not be taken over. The Font
and Color attributes are exceptions to this rule. If these attributes are not
defined in the paragraph template assigned by PAR Style, the font and font
color of the previous paragraph will remain active.
If other attributes (<properties>) have been defined for the paragraph in addition to
the paragraph template, these will also be assigned to the paragraph in another step
and, if necessary, will overwrite the values set via the paragraph template.
For more information see .STYLE Defining Paragraph Templates.
Alignment
Alignment Left|Right|Justify|Center|None
(Align) Alignment of the paragraph
If two .PAR commands without parameters are set directly after one
another, with no text in the middle, the alignment is returned to the default.
As a standard, this is left justified, but the default can be changed via .STYLE.
First Line Indent <nn><unit>
(First) First line indent
If this parameter has not been set, default is the value that was defined using Left=.
Left Indent <nn><unit>
(Left) Left ident
M/TEXT Classic Commands 6.26 93

Commands
Available Properties
Keyword Explanation
The indicated value is added to the global value Left (<default-text-offset left>) in the
mtext.conf.xml and to the pagePosLeft value of .SECTION. All three together result in
the distance between paper margin and margin of the printed section.
Right Indent <nn><unit>
(Right) Right ident
Tab Stops (<type> <nn><unit><underline>, < type> <nn><unit><underline>…)
(Tabs) Tab definitions are separated by a comma and placed in brackets. The <nn><unit>
parameter, which is separated from the tabulator type by a blank, indicates the
position.
In the properties view the tabs are defined in the following dialog:
Possible values for the tab stop type are: left, centered, right and decimal.
The units digit of decimal-justified text ends at the position <nn><unit>. The
advantage of orienting around the units digit (and not around the decimal
point) is that digits of right-justified values can be combined perfectly
with decimal-justified values. For example, with a decimal tab and a right-
justified tab on the same position, the '0' of the values 10,99 and 10 are
aligned perfectly.
Possible values for the formatting of the tab stops are: none, line, double line, dots.
• Left-justified tabs are set at inches by default.
• In models, the semicolon is used as the tab symbol for separating the
individual column contents. The semicolon character is printed if no
M/TEXT Classic Commands 6.26 94

Commands
Available Properties
Keyword Explanation
tabs have been set for the paragraph, if there are more semicolons than
defined tabs or if you enter the Unicode character <A003b>.
• You can also define a kind of underline via the underlineInTabs=true
parameter that underlines through tabs between underlined text. The
underlines set via the Tabs parameter have the priority.
• Tab leaders (underlining defined in a tabstop) are also printed if the
corresponding tab is not preceded by text.
Stars left/right
Filling tab spaces with asterisks is used, for example, when filling in checks,
so that numbers on the check cannot be manipulated (******1234.56€).
You can define whether the asterisks fill in the tab space from the left or
from the right. Please note that if the tab space is to be filled in from left to
right, you may find that there is a small space remaining between the last
asterisk and the value. This will not be the case if the space is filled from
right to left.
Underline through true|false
tabs
If tabs have been set within a paragraph and the text has to be underlined at the
(underlineInTabs) tab positions, you can use this attribute to define of whether the blank spaces
in between should be underlined or not. The text is not underlined by default
(underlineInTabs=false).
Underline through tabs are only underlined if there is text on the right hand
and on the left hand side of the tab.
Bullet
Character <character>
(BulletChar) Itemisation character that should be used if Bullet=bullet has been set.
Color <color>
(BulletColor) Defines the color of the graphic or non-graphic type bullet as well as for numberings.
The color can be defined:
• Via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
.PAR BulletColor=RGB(0,0,255)
.PAR BulletColor=red
.PAR BulletColor=CMYK(0.0,0.3613,0.0588,0.2017)
.PAR BulletColor=CMYK(0.34,20%,0.782,50%)
Font <F n>[<F>|<K>|<R>|<U>]… …[font](<'font name'>,<point size>[,<line hight>]
[,<attributs>])
M/TEXT Classic Commands 6.26 95

Commands
Available Properties
Keyword Explanation
(BulletFont) Font that should be used for the bullet. The font can be defined
• via the default M/TEXT font definition and their attributes, e.g. <F1> , <F> or
• by specifying the font directly (font).
The parameters for font are:
• <' font name'>: M/TEXT font
• <point size>: Size of the font (as for .FON, but non-integer values can be used, e.g.
12.6)
• <line height>: Space between the lines in DeciPoint (as for .FON)
• <attributs>: Font attributes can be given a) via the attribute names; the attributes
are separated by a comma (bold, italic, hyperlink, subscript, superscript, strikeout,
reverse, underline).b) via the M/TEXT font attribute without <>brackets , e.g. FU
stands for bold and underline.
Examples
BulletFont=[font](ARIAL,11,110,FU)
BulletFont=[font](TIMES,12.5,125,bold,italic,reverse)
Graphic circle|box|boxshadesmall|boxshadelarge|diamond|triangle
(BulletGraphic) Defines a graphic bullet type, if Bullet=graphics has been set.
Highlight Color The highlighting of bullets is supported. Highlighting means marking of bullets with a
colored background. Use the dialog to select the color.
(BulletBgColor)
There is a separate Highlight color parameter for variable text.
Level 1|2|3|4|5|6
(BulletLevel) Itemisation level, if Bullet=multilevel has been set or an itemisation format consists
of more than one level.
Period in First true|false
Level Bullet
This attribute controls whether a dot is output after the first level digit
(firstlevelbulletdot) (bullet=multilevel and bulletlevel=1). False is the default within the .PAR command.
Prefix <text>
(BulletPrefix) Text that will prefix the itemisation character.
Switch off the prefix output by entering two inverted commas as the value:
BulletPrefix=''.
Size <size>
(BulletSize) Defines the size of the graphic type bullet in points (pt).
In general, the size (in points) will be the same as that used for BulletFont=.
Suffix <text>
(BulletSuffix) Text that will suffix the itemisation character.
Switch off the suffix output by entering two inverted commas as the value:
BulletSuffix=''.
Type none|graphics|bullet|number|letter|roman|romanlow|multilevel
M/TEXT Classic Commands 6.26 96

Commands
Available Properties
Keyword Explanation
(Bullet) Numbering or itemisation symbol that should be used for the paragraph. Default is
none.
• graphics: generates itemisation with a graphic symbol that has to be defined via the
bulletgraphic attribute.
A graphic bullet is defined completely via the bulletgraphic (symbol),
bulletcolor (color) and bulletsize (size) attributes. If one of these attributes
is not set, the default values will be used. No bequest takes place within
these attributes.
• bullet: generates itemisation with an arbitrary symbol (see bulletchar)
The asterisk (*) is used by default as the itemisation symbol. Use the
bulletchar attribute to define any symbol you wish as the itemisation
symbol.
•
number: generates itemisation with digits
Use the bulletvalue attribute to define the digit with which itemisation
should begin.
•
letter: generates itemisation with letters
Use the bulletvalue attribute to define the letter with which itemisation
should begin.
•
roman: generates itemisation with roman numerals
Use the bulletvalue attribute to define the numeral with which itemisation
should begin.
• romanlow: generates itemisation with lower-case roman numerals
Use the bulletvalue attribute to define the numeral with which itemisation
should begin
• multilevel: generates itemisation whereby the itemisation levels are determined
by the bulletlevel attribute. You can use the firstlevelbulletdot=true attribute
to determine whether a dot should be printed after the first level number.
M/TEXT Classic Commands 6.26 97

Commands
Available Properties
Keyword Explanation
A basic formatting type is defined by default for each type of itemisation (justification,
left and right margins, indentation of first line …). These formatting types can of
course be overwritten using the relevant attributes (Left, Right, First…).
Value <nn>
(BulletValue) Number or position of the letter in the alphabet (e.g. 3=c), with which numbering
begins.
If this attribute has not been set, the numbering format of the previous paragraph will
be continued.
This attribute is not bequeathed to the following paragraph.
Frame
Background color Paragraphs can be highlighted by a background color.
(frameBackgroundCoUloser) the dialog to define the color.
Syntax examples:
frameBackgroundColor=RGB(128,128,128)
frameBackgroundColor=yellow
If frames are also set, the background color fills the whole area determined by the
insets of the frame. If they are not set, the background color fills the same area as if
there was a frame with zero insets: it starts at the left indent plus spaceBefore and
ends at the right indent plus spaceAfter.
This property is not automatically inherited between paragraphs:
.PAR frameBackgroundColor=lightGray
Paragraph with a background
.PAR
Paragraph without any background
Include space If under Textflow Space Before or Space After is set to a value Include space before/after
before/after defines if the background color includes these spaces (Yes) or not (No).
Bottom, left, Right, Use these parameters to set paragraph and textframe borders. Each frame is defined
Top separately in the following dialog:
(FrameLeft,
FrameTop,
FrameRight,
FrameBottom)
M/TEXT Classic Commands 6.26 98

Commands
Available Properties
Keyword Explanation
The line width (1 to 6) corresponds to the following absolute values in cm:
• 1=0,015cm
• 2=0,03cm
• 3=0,045cm
• 4=0,06cm
• 5=0,075cm
• 6=0,09cm
Paragraph Protection
Always on one True|False
page
True: this paragraph is protected and will never be split by a page break
(Keep)
Keep with Next True|False
(KeepwithNext) True : the paragraph will be kept with the following paragraph and the two will not be
split by a page break.
Some lines of the paragraph (the number is defined by the Orphans attribute) are
still printed on the current page while the other lines of the paragraph are printed
together with the following paragraph on the next page.
Keep with Previous True|False
(KeepwithPrevious) True : the paragraph will be kept with the preceding paragraph and the two will not be
split by a page break.
From the previous paragraph the number of lines defined by Widows or explicitly by
Prevwidows are also moved to the new page.
This attribute is not bequeathed to the following paragraph.
Orphans <number of lines>
M/TEXT Classic Commands 6.26 99

Commands
Available Properties
Keyword Explanation
Number of lines that still have to be printed on the current page, if this paragraph is
split up by an automatic page break.
Default: 2
Previous <number of lines>
Paragraph Widows
Prevwidows is valid only if the attribute KeepwithPrevious=TRUE is set.
(Prevwidows)
Number of lines of the preceding paragraph that are carried over to the following
page if this paragraph is moved to the following page by an automatic page break.
If the value of Prevwidows = nn is greater than that of Widows=nn of the previous
paragraph, this attribute overwrites the Widows= nn setting of the previous
paragraph.
This attribute is not bequeathed to the following paragraph.
Widows <number of lines>
Number of lines that are moved to the next page if this paragraph is split up by an
automatic page break.
Default: 2
Textflow
Break After None|Page|Forced
Page: Generates a new page after the paragraph if there is more text.
Forced (also on empty page): Generates a new page after the paragraph. If no more
text follows, an empty page will be created.
This attribute is not bequeathed.
Break Before None|Page|Forced
Page: Generates a new page before the paragraph if there is more text.
Forced (also on empty page): Generates a new page before the paragraph. If no text
before the paragraph, an empty page will be created.
This attribute is not bequeathed.
Distance from <nn><unit>
page start
Distance from page start
(TopDistance)
You can define the upper edge of the sheet using the .SECTION command or via the
definitions in the M/TEXT configuration file.
If the TopDistance and SpaceBefore attributes have been set, the SpaceBefore
attribute will be ignored.
If the value of the TopDistance attribute is too ‚small‘ (i.e. the text of the
paragraph would overwrite text of the previous paragraph), TopDistance will
be ignored and the text will start on the next line.
This attribute is not bequeathed to the following paragraph.
M/TEXT Classic Commands 6.26 100

Commands
Available Properties
Keyword Explanation
The indicated value is added to the global value Top (<default-text-offset top>)
in the mtext.conf.xml and to the pagePosTop value of the .LAYOUT or .SECTION
(pagePosTop). All three together result in the distance between paper margin and
margin of the printed section.
Hyphenation On|Off
Automatic hyphenation and spell checking are turned on/off.
Hyphenation <language>
Language
Language upon which the hyphenation and spelling rules are based.
(Language)
Possible values for <language> are:
CZE (Czech), DAN (Danish), DUT (Dutch), ENG (English), FRA (French), GER (German),
ITA (Italian), NOR (Norwegian), POR (Portuguese), SPA (Spanish), SWE (Swedish), POL
(Polish) und FLA (Flemish), OFF.
Notes on hyphenation
Use the underline (_) to indicate exceptions to automatic hyphenation:
• scheduled break: If a word has to be split at a precise point, enter
an underline character just before the desired point (for example text
pre_paration). If, therefore, a split is necessary when a line break occurs,
the split will occur directly after this character.
• illegal break: An underline character at the beginning of a word indicates
that the word may not be split (for example _Goethe). If an illegal break
has been defined for a word, other underline characters contained in the
word will be printed.
With attribute language=OFF spell checking is performed in the document
default language (set in mtext.conf.xml). Hyphenation is switched off.
Line spacing <nn><unit>
Distance between lines. The parameter supports fix values (eg. 1 cm) as well as
percentages (eg. 150%) of the highest font size on the line.
An integer is automatically completed by the default 'cm'.
If the parameter lineSpacing is not set the default line height is calculated as
follows:
(font size + 20% of the font size) : 3 x 25 mgraf
(mgraf = 1/100 mm)
Minimum Space on <nn><unit>
Page
Minimum distance to the end of the page. The paragraph will be printed on a new
(Minspace) page if this minimum distance is exceeded.
This attribute is not bequeathed to the following paragraph.
Next Paragraph NONE | LOWER | UPPER
Case Correction
This attribute defines that the first letter of the following paragraph will be corrected
to lower (LOWER) / upper (UPPER) case. This switching is only performed for the first
following paragraph which contains text and will noct be performed again in further
paragraphs.
M/TEXT Classic Commands 6.26 101

Commands
Available Properties
Keyword Explanation
Example for the attributs UPPER
.PAR nextcasecorrection=UPPER
Hello Fred!
.PAR
here the first letter will be written in upper case…
To be able to control that a paragraph explicitly must not be switched, you can use the
tag <ncc > (no case correction) in front of the first word of the paragraph.
.PAR nextcasecorrection=LOWER
Hello Fred,
.PAR
<ncc>Nouns may never be written with a lower case letter.
This attribute is not bequeathed to the following paragraph.
Reduce Multiple true|false
Blanks
This attribute deletes unneccessary blanks between the words.
PAR reducemultipleblanks=true
Delete all unneccessary blanks!
Result:
Delete all unneccessary blanks!
This attribute is not bequeathed to the following paragraph.
Remove Yes|No
blanks infront
Punctuation This attribute removes superfluent blanks in front of punctuation marks.
marks)
In detail this possible for the following characters: dot ( . ),komma ( , ), semicolon ( ; ),
question mark ( ? ), excalamation mark ( ! ), colon ( : ).
.PAR RemoveBlanksInfrontPunctuation=true
Remove all blanks in front of punctuation marks !
Print output:
Remove all blanks in front of punctuation marks!
This attribute is not bequeathed to the following paragraph.
Space After <nn><unit>
Space after the paragraph
If .PAR instructions which do not have any content but for whiche a
spaceAfter is defined are positioned at the end of a document an unwanted
page break might occur.
Space After combine | overwrite
Resolution
• Combine: Interprets the SpaceAfter attribute of the current paragraph as well as the
SpaceBefore attribute of the following paragraph (default).
• Overwrite: Interprets the SpaceAfter attribute of the current paragraph and ignores
the SpaceBefore attribute of the following paragraph.
M/TEXT Classic Commands 6.26 102

Commands
Available Properties
Keyword Explanation
For information about the combination of Combine and Overwrite see
under Space Before Resolution.
Space Before <nn><unit>
Space before the paragraph
If positioned immediately after a page break SpaceBefore is ignored.
Notes on how to treat spaces in multiple columns
With text prepared in multiple columns, the number of lines in each
column will be calculated automatically and the page break will also be
set automatically. To ensure that all the columns begin at the same height,
spaces (SpaceBefore=<nn><unit>) at the beginning of an automatically
generated continuation column will be ignored. In contrast, spaces defined
immediately after the .SECTION command will be considered and determine
the vertical starting position of the continuation column.
If .PAR instructions which do not have any content but for whiche a
spaceBefore is defined are positioned at the end of a document an
unwanted page break might occur.
Space Before combine | overwrite
Resolution
• Combine: Interprets the SpaceBefore attribute of the current paragraph as well as
the SpaceAfter attribute of the previous paragraph (default).
• Overwrite: Interprets the SpaceBefore attribute of the current paragraph and
ignores the SpaceAfter attribute of the previous paragraph.
Combinations of Overwrite and Combine
.PAR spaceAfter=1mm OVERWRITE Distance = 1mm+2mm=3mm
.PAR spaceBefore=2mm OVERWRITE (just like the combination of
Combine and Combine)
.PAR spaceAfter=1mm OVERWRITE Distance = 1mm
.PAR spaceBefore=2mm COMBINE spaceBefore is ignored.
.PAR spaceAfter=1mm COMBINE Distance = 2mm
.PAR spaceBefore=2mm OVERWRITE spaceAfter is ignored.
.PAR spaceAfter=1mm COMBINE Distance = 1mm+2mm=3mm
.PAR spaceBefore=2mm COMBINE
Spellcheck On|Off
Automatic spell check is turned on or off.
The hyphenation language is announced under the parameter Language or
using language=off in the default language for mtext.conf.xml.
Sample model with .PAR
.IF not isEmpty(*03)
.PAR style=normal spacebefore=0.25cm
M/TEXT Classic Commands 6.26 103

Commands
Sample model with .PAR
*SUBJECT(1) *SUBJECT(2) *SUBJECT(3)
.END
.PAR style=standard
Unfortunately, we were unable to make the requested changes to your comprehensive insurance. We are
therefore unable to accept your application.
.PAR
Any confirmation of cover according to our general terms and conditions for car insurance (GTP) is
automatically terminated with two weeks notice. In the event that you have already made a claim, we will
use your claim information to determine whether you were insured on the day of the accident.
.PAR
Your contract will continue as normal.
If a paragraph contains more than 80,000 characters (which corresponds to about 17
DIN A4 pages in Arial 12!), the formatter will treat it as an error.
For more information see .STYLE Defining Paragraph Templates.
1.73 .PLAINTEXT Embedding Plain Text in
Models
You can use the .PLAINTEXT command to embed plain text in 'normal' M/TEXT models.
This function expands the plain texts introduced in M/TEXT 6.1. Plain texts are models which do
not contain logic but pure text and the format data, and whose contents can be modified by the
user in an own editor.
As of M/TEXT 6.2, the model code bracketed by the .PLAINTEXT [START] and .PLAINTEXT END
commands will be defined as inline plain text within a 'normal' model.
.PLAINTEXT [START]
…
.PLAINTEXT END
The content of this model section can be processed by the user in an own editor (context menu
EDIT MODEL TEXT).
The format of the plain text can only be changed if a new paragraph is defined after
.PLAINTEXT [START] via .PAR. Otherwise, the format of the paragraph before the plain
text will be used.
M/TEXT Classic Commands 6.26 104

Commands
For more information see .MODEL Defining Model Properties.
1.74 .PGM Calling a User-Created Program
The.PGM command calls an external program.
.PGM JAVA <class name> [<parameter>]
When editing, the parameters of this command will not be implemented in upper-case.
Parameter Explanation
JAVA <class name> Calling a Java class.
[<parameter>]
The called Java class has to implement the Interface IDocumentScript.
The called Java class can access the document (e.g. the variables), and can
change its contents.
.PGM Java supports the executeExplain and executeFormatting functions.
As of Release 6.1, it will be possible to access objects embedded in the
document from Java classes called via .PGM Java. The embedded object data
can be read, modified and added to.
You can include as many arguments as you wish. These have to be separated by
a blank.
For more information see the Administrator and Design anual
"M/Workbench for M/TEXT" (MWorkbench_En.pdf).
From within M/TEXT, .PGM gives you access to application programs and data stores. You can
call programs and have them read data from files, pre-process it, and then pass the results to
M/TEXT to be integrated in documents.
You can, for example, enter a customer number in a model dialog and get the correct address
from the customer database. With the appropriate user program you can also transfer
information to the customer database. In another application you could carry out calculations
that are difficult or impossible within the M/TEXT framework.
With the command .IMG PGM, one or more programs can be called, data obtained and inserted
in the dialog even before the dialog is opened.
1.75 .PRO Protecting a Document Section
The .PRO command allows you to protect whole documents and parts of documents from any
alteration. With the command .PRO ON set at the beginning of a document, not even blank lines
at the beginning of the document may be inserted.
M/TEXT Classic Commands 6.26 105

Commands
.PRO ON [ALLOW=EXPLAIN|ATTACHMENTS]|OFF
Parameter Explanation
ON Beginning of the document section that is to be protected.
ALLOW=Explain| With this optional parameter the protection of document parts can be defined.
Attachments
• Explain: Model dialogs within the protected document sections may be
explained and modified.
• Attachments: Document attachments may be added and edited.
Explain and Attachments can be combined. In this case they are separated by
a comma..
OFF Cancels ON. Document lines following OFF are no longer protected.
PRO ON|OFF has to be entered in the document (e.g. in a template or in a document), which is
then transferred to M/TEXT via an interface.
You can use the .IP command to define insertion points in a template which has been
protexted via the .PRO ON command. An insertion point defines the rules for the
insertion of free text or models or both at a specific place in a template by referring to a
separate resource file .mipr (mtext insertion point rule).
For more information see .IP Defining Insertion Points Within a Protected Template.
1.76 .PUT Buffer Output
The .PUT command outputs a buffer (stack) which was filled by means of the .STK command.
.PUT <nn> [NOCL]
Parameter Explanation
<nn> Number of the buffer. After output the buffer is deleted.
NOCL Contents of buffer are retained after output.
Enter .PUT<nn> at the point in the document where you want the buffer to be printed. The
buffer is then deleted, unless the NOCL parameter has also been entered.
With .PUT <nn> NOCL, the contents of a buffer can therefore be printed more than once, or
other data can be entered into the buffer with the .STK command. Any subsequent .PUT<nn>
with no NOCL parameter deletes the buffer <nn>.
The buffer can contain formatting commands. After output these commands are valid
also for the following text.
The commands .STK and .PUT may not be nested.
M/TEXT Classic Commands 6.26 106

Commands
1.77 .PWI Password for an Include
Document
The .PWI command confirms the document password for a document which is called with .INC.
.PWI <password>
Parameter Explanation
<password> Password of the document called by the subsequent .INC command.
Thus the .PWI command must always be entered if a password-protected document is called
within another document with the .INC command. This then lifts the password restrictions and
allows you to format the protected document.
For more information see .INC Including one Document in another during Formatting.
1.78 .SECTION Defining a New Section
A document section is an area within a document whose properties (e.g. page margins, header
and footer layout or control over the print output) are defined via the .SECTION instruction.
The properties are set via parameters in the instruction. If you do not explicitly allocate values
to these parameters, they will assume the default settings of the system or – provided that they
have been set – inherit the defined values of the previous section. Settings, which can lead to
undesirable results, such as the definition of a page-break before a section, are not inherited
explicitly.
You can make general settings for frequently used layout definitions using .LAYOUT and call
them up using the layout parameter of the .SECTION instruction. When you do this, all the
settings that were made for the previous sections will be reset and the definitions for the current
given layout will apply to the following section. If you wish, you can add to these definitions using
other parameters in the .SECTION instruction or overwrite them.
If there is a sequence of several .SECTION instructions uninterrupted by print output,
the parameters of the individual .SECTION instructions will be lumped together and
taken as a single .SECTION instruction.
Please note that in these cases the parameter layout= does not reset the settings of
preceeding .SECTION instructions. It will only be included in the compiled .SECTION
instruction:
.SECTION duplexMode=DuplexLongEdge marginLeft=2.0cm pageSide=Front
.SET *Product,M/TEXT
.SECTION marginLeft=4cm layout=(Default DefaultLayout)
.PAR Style=Text
With *Produkt you produce high quality documents for the whole company.
Use the following parameters to prepare the document section:
.SECTION duplexMode=DuplexLongEdge marginLeft=4.0cm pageSide=Front
layout=(Default DefaultLayout)
.SECTION instructions with the following parameters will not be included in the compilation of
sequential section definitions described above:
M/TEXT Classic Commands 6.26 107

Commands
• header/footer= (see Section 1.78.1, “.SECTION: Header and Footer Examples with page or
section break”).
• breakBefore/breakAfter=Forced (the page-break in between will occur)
A .SECTION instruction set within a header ends with the end of the header. It has no
effect on the page layout or the output control options.
The .SECTION command supersedes the following commands:
• .OCL PAGE_CONTROL: Parameter outputTray, duplexMode, copies, collate, paperSource,
pageSide, paperSize, landscape
• .TOP: Parameter header
• .BOT: Parameter footer
• .PSZ: Parameter paperSize
• .CLM, außer .CLM BREAK: Parameter columnCount, columnMarginsRight….
• .OCL IMM: Parameter mediumMap
• .ARC: Parameter description
.SECTION [<properties>]
The attributes for the section can be defined in the PROPERTIES view:
M/TEXT Classic Commands 6.26 108

Commands
A number of attributes of a section are illustrated in the following graphic:
M/TEXT Classic Commands 6.26 109

Commands
M/TEXT Classic Commands 6.26 110

Commands
Available Properties
Property Explanation
Main
Break After Page|Forced (also on empty page)
(breakAfter) • Page: Generates a new page after the section if there is more text.
• Forced (also on empty page): Generates a new page after the section. If no
more text follows, an empty page will be created.
This attribute is not bequeathed.
Tip: If you insert an annex via .SECTION use the parameter
breakAfter=none to avoid that an empty page is created.
Break Before Page|Forced (also on empty page)
(breakBefore) • Page: Generates a new page before the section, if there is text before the
section.
• Forced (also on empty page): Generates a new page before the section. If
there is no text before the section, an empty page will be created.
This attribute is not bequeathed.
Default Paragraph Style sets the style for paragraphs in the current section
(parStyle) If an own style is explicitly defined within the SECTION for a paragraph (.PAR
style=paragraph style), parameters from a style set with parStyle may also come
into effect if these parameters were defined neither in the paragraph style nor
in the style default.
Description Commentary of any length.
(description) This meta information is stored in the MFD file. If necessary, it will be evaluated
in following releases.
This description can be read out via the API and taken over in the
print output.
Endnote separator Defines formatting and position of an endnote separator.
(endnoteSeparator) The settings are done in the following dialog (which shows the defaults):
To produce an identical appearance of the endnote and footnote
separators you can create an according .LAYOUT separator definition.
Example:
M/TEXT Classic Commands 6.26 111

Commands
Available Properties
Property Explanation
.LAYOUT Footnote footerHeight=3.0cm
endnoteSeparator=(-1.0cm,8.0cm,0.2cm,0.2cm,
Lines,2,Color(255,0,0))
footnoteSeparator=(0.0cm,10.0cm,0.5cm,0.5cm,
Double,6,Color(0,128,0))
For more information see Section 1.69, “.NOTE Add Footnote/
Endnote” and Section 1.58, “.LAYOUT Defining Page Settings”.
Endnotes production Endnotes and footnotes are defined via <note id> and .NOTE START ... END.
(produceEndnotes) To output endnotes it is also necessary to set this parameter to Yes!
For more information see Section 1.69, “.NOTE Add Footnote/
Endnote”.
Footer An existing model for a footer can be entered here.
(footer) The model is activated at every page break and formats the footer of the
current page before the next page begins. The footer does not appear on the
last page.
• In footers, it is not allowed to use local variables.
• According to the document structure, gobal variables which are
set in a document via model, may contain incorrect values in the
Editor if there are condition evaluations in the footer. The same
happens with global variables in logical queries that are set in
footers. These may contain incorrect values in the document. For
this these constellations should be intensely tested before they are
used.
set variable in header/footer,
-> check variable in document
set variable in document,
-> check variable in header/footer
set variable in document
-> check variable in document
set variable in header/footer
-> check variable in header/footer
set variable in document
-> check variable in document
-> print in header/footer
set variable in header/footer
-> check variable in header/footer
-> print variable in document
You can switch off the footer for the document section using the
value none.
Footnote number start Sets the next automatic start number for footnotes that will be used beginning
on the next page.
(footnoteNumberStart)
Footnote Separator Defines the formatting and positioning of footnote separators.
(footnoteSeparator) The settings are done in the following dialog (which shows the defaults):
M/TEXT Classic Commands 6.26 112

Commands
Available Properties
Property Explanation
To produce an identical appearance of the endnote and footnote
separators you can create an according .LAYOUT separator definition.
Example:
.LAYOUT Footnote footerHeight=3.0cm
endnoteSeparator=(-1.0cm,8.0cm,0.2cm,0.2cm,
Lines,2,Color(255,0,0))
footnoteSeparator=(0.0cm,10.0cm,0.5cm,0.5cm,
Double,6,Color(0,128,0))
For more information see Section 1.69, “.NOTE Add Footnote/
Endnote” and Section 1.58, “.LAYOUT Defining Page Settings”.
Header An existing model for a header can be entered here.
(header) The model is activated at every page break and formats the header of the next
page. The header does not appear on the first page.
• In headers, it is not allowed to use local variables.
• According to the document structure, gobal variables which are set
in a document via model, may contain incorrect values in the Editor
if there are condition evaluations in the header. The same happens
with global variables in logical queries that are set in headers.
These may contain incorrect values in the document. For this these
constellations should be intensely tested before they are used.
Examples (not reliable):
set variable in header/footer,
-> check variable in document
set variable in document,
-> check variable in header/footer
Examples (reliable):
set variable in document
-> check variable in document
set variable in header/footer
-> check variable in header/footer
set variable in document
-> check variable in document
-> print in header/footer
set variable in header/footer
-> check variable in header/footer
-> print variable in document
You can switch off the header for the document section using the
value none.
M/TEXT Classic Commands 6.26 113

Commands
Available Properties
Property Explanation
ID Unique symbolic Id.
(id) The Id is transferred to output formats that include structure information
(e.g. HTML), and can, for example, be used to address elements in "Styling
Languages" (e.g. CSS for HTML-Output).
Layout <layout name>
(layout) With this parameter you can assign page settings that have been defined
with .LAYOUT to the following pages.
Single of these .LAYOUT settings can be overwritten with .SECTION
parameters.
• First page: The layout is used on the first document page.
• All pages except first one: The layout is used from page 2 off.
• Default: The layout is used for all pages to which no explicite layout has been
assigned.
• Odd pages: The layout is used for all pages where the system pagecounter
(*MT-PAGENUM) is an odd number.
• Even pages: The layout is used for all pages where the system pagecounter
(*MT-PAGENUM) is an odd number.
It makes sense to only use the definitions for odd/even pages if a document is
printed in duplex mode. Odd pages (1, 3, 5 etc.) are the front pages, even pages
(2, 4, 6 etc.) are the back pages of a document.
Please be aware of this when you also use the pageSide parameter. Switching
to Front or Back does not automatically change the page number to an even/
odd number. Via the pageNumberStart parameter make sure that the page
number corresponds to the desired page layout (front page=odd page number,
back page=even page number).
Layout empty back pages This parameter enables the specification of layouts for empty back pages,
which are produced in duplex printing. Whenever the formatter produces an
(emptyBackPageLayout) empty backpage in duplex printing, the corresponding specified empty back
page layout will be used and its content is produced on the empty backpage.
The settings for the are done in the following dialog:
In this context please consider that the .SECTION parameter
duplexMode now supports a semiDuplex value, which forces the
content only on front pages, and leaves back pages empty or with
static content from an empty back page layout.
M/TEXT Classic Commands 6.26 114

Commands
Available Properties
Property Explanation
• Because the empty back page has its own layout, it can have its
own header and footer definitions.
• The page before the last empty back page of a section is still
handled as the last section page. The production of a footer on
this page can be controled by the .SECTION footerOnLastPage
parameter.
• The last empty back page of a section is produced only after the
#sgnend model is processed. If for example a split target is closed
in #sgnend, then the last empty back page is not part of the split
target.
• All empty back pages will be considered in page counting.
Example: If one has two sections in a document, where the first
section is duplex and produces 3 pages plus an empty back page
and the second section declares to start on a front page (otherwise
the empty backpage won't be triggered) and produces one page,
the page numbering would be: 1, 2, 3, 4 (empty back page), 5
(frontpage of new section).
• In the editor and in preview the empty back pages also will be
displayed. In the editor it will not be possible to write to the empty
back page.
Optional Yes|No
(optional) A section can be declared optional within the context of whitespace
management. This allows you to define several sections; one of them will be
output at runtime based on the context. The optional sections are collected in a
group using an Id. The appropriate section is then selected from this group.
We recommend ending optional sections in the same model that they
were started in. Otherwise it may be the case that optional sections
can be edited by the end user, for example if the user writes text at
the end of the model that called the optional section.
Optional Group ID Using an optional group Id allows only one of several sections (marked as
optional) to be output based on the runtime context. As soon as the first
(optionalGroupId) optional section in a group is output, the others will not be used. The most
important use case is the placing of advertising blocks either on a page or in the
document (whitespace management).
If you wish to place an advertising image on the lower edge of the
sheet, this option allows you to place the largest possible advertising
image for a document.
.section optional=true optionalGroupId=xyz
.image <big sized image>
.section optional= true optionalGroupId=xyz
.image <medium sized image>
.section optional= true optionalGroupId=xyz
.image <small sized image>
Another use case would be if a graphic needed to be placed in the
document, but the actual position did not matter; it would be placed
where there was space for it within the document.
If copies are created using .EOJ 4, the optional section will not be
included in the copy. This allows you to select whether you want to
use a special group Id to place an optional section in every copy.
Page Number Start <nn>
(pageNumberStart) This attribute sets the page number to a specific value.
M/TEXT Classic Commands 6.26 115

Commands
Available Properties
Property Explanation
This attribute is not bequeathed to the following paragraph.
It can be used e.g. to restart the page numbering in a document by setting the
page number to '1' for a new logical document in one physical document.
When resetting the page number to a specific value,
• the system variables *MT-PAGENUM (current page number) and *MT-
PAGECOUNT (total number of pages) will be initialized: *MT-PAGENUM
will have the number defined by the pageNumberStart attribute and *MT-
PAGECOUNT is evaluated as number of pages in one 'numbering' section.
• When resetting the page number to '1', the behaviour of the general header
and footer formatting is activated: a header defined for a section with
"pageNumberStart=1" will not produce the header for the first page of that
section and a footer defined for the previous section will not produce a
footer on the last page of that section. Apart from that the header and footer
models defined by the attributs header and footer in the previous section are
still valid if not set to new models or to none (footer/header=none).
.PAR Page *MT-PAGENUM of *MT-PAGECOUNT
.PAR breakBefore=Page
Page *MT-PAGENUM of *MT-PAGECOUNT
.SECTION breakBefore=Page pageNumberStart=10
Page *MT-PAGENUM of *MT-PAGECOUNT
.PAR breakBefore=true
Page *MT-PAGENUM of *MT-PAGECOUNT
Result:
Role in Output Structure Art|Div|Sect
(Role) Use the .SECTION role to select a standard structure type for paragraphs
as defined in the PDF specifications. Its main function is to group elements
whose content is connected. It will then be used when creating output formats
containing structure information.
You can find more information under "Creating Accessible PDF/UA
Documents using M/TEXT" in the manual "M/Workbench for M/TEXT -
Administration and Configuration" (MWorkbench_En.pdf).
• Art (Article): Relative independent section of text.
• Div (Division): Generic block level element or group of elements that can
contain inline elements, text, data and additional block level elements.
• Sect (Section): A container that summarizes the contents of a group (e.g. a
heading, introductory paragraph and additional paragraphs).
Attachment
Height Height and Width of the attachment in cm. These values define the attachment
size.
(attachmentHeight)
If an image is inserted as attachment attachmentLeft, attachmentTop,
Width attachmentWidth and attachmentHeight define a rectangle. The image
M/TEXT Classic Commands 6.26 116

Commands
Available Properties
Property Explanation
(attachmentWidth) itself is keeping the width/height ratio and is centered within the
rectangle.
Left position Left and top start position of the attachment in cm. These values define the
attachment's position.
(attachmentLeft)
If an image is inserted as attachment attachmentLeft, attachmentTop,
Top position attachmentWidth and attachmentHeight define a rectangle. The image
itself is keeping the width/height ratio and is centered within the
(attachmentTop)
rectangle.
Pages to use (n,m-n,...) You can use this parameter to select the pages to be shown of the attachment
at the end of the document.
(attachmentPageRange)
Examples
AttachmentPageRange=(1)
AttachmentPageRange=(*)
AttachmentPageRange=(6-10)
AttachmentPageRange=(1,5,7-10)
Retain page format You can choose whether the format of the attachment in the document is
retained.
(useattachmentPageSizes)
URL Attachments can be attached to documents in the M/TEXT editor.
(attachmentURL) The URL of such an attachment is lodged under attachmentURL. The selected
file (or the range specified in attachmentPageRange) will be attached to the
document.
• Attaching an external resource:
Url='file:/<pfad>/<resource name>'
• Attaching an M/TEXT resource:
Url='<directory>/<resource name>'
Examples
.SECTION AttachmentURL=~\images\InstallationsCheckupEng.pdf
.SECTION AttachmentURL=\embedded\images
\InstallationsCheckupEng.pdf
.SECTION AttachmentURL=~\images\SerieMIni_6Eng.pdf
In order to ensure that a PDF document is transferred to the split-
document, there must be a .SECTION command before the .OCL
MSPLIT OFF in the #SGNEND model.
#Model 1
.OCL MSPLIT PRINT ORIG 01 P01 ON
.PAR
Text 1
.SECTION attachmentUrl=OrderHandling.pdf
.PAR
Text 2
#SGNEND
.SECTON
.OCL MSPLIT OFF
Columns
M/TEXT Classic Commands 6.26 117

Commands
Available Properties
Property Explanation
Column attributes are not bequeathed.
Count <nn>
(columnCount) Defines the number of columns within the section.
The text is distributed equally over the columns unless the left starting
positions of the columns are defined via columnLefts.
Default: 1
Gap Between <nn><unit>
(columnGap) Defines the distance between the columns
The entry is only interpreted if there are at least 2 columns
(columnCount > 1).
Left Offsets (<nn><unit>,<nn><unit>)
(columnLefts) Defines the position of the left edge of the column in relation to the left edge of
the sheet (leftMargin).
The entry is only interpreted if there are at least 2 columns
(columnCount > 1).
Margin After Last <nn><unit>
(columnsMarginRight) Distance to the right edge of the sheet as defined via MarginRight.
Page Layout
Always on One Page True|False
(keep) • True: With this setting the whole paragraph is output on one page, it is not
separated by a pagebreak. The setting is not bequeathed to the following
paragraph.
This attribute is not bequeathed.
Bottom Margin <nn><unit>
(marginBottom) Defines the height of the text-free margin: bottom.
Default: 51.52mm
Default Tab Stop <nn><unit>
(defaulttabstop) Defines the interval of default tab stops.
M/TEXT Classic Commands 6.26 118

Commands
Available Properties
Property Explanation
Footer Height <nn><unit>
(footerHeight) Distance of the text-free section to the bottom edge of the sheet.
Footer on last page True|False
(Footeronlast page) Defines whether the page footer is output on the last page of the document.
Header Height <nn><unit>
(headerHeight) Distance of the text-free section to the top edge of the sheet.
Landscape True|False
(landscape) Switching between portrait and landscape.
The combined effects of the landscape and
paperSize attributes:
.SECTION Landscape=true PaperSize=(10cm,5cm)
produces pages with a width of 5cm and a height of 10cm
.SECTION Landscape=false PaperSize=(10cm,5cm)
produces pages with a width of 10cm and a height of 5cm
.SECTION Landscape=true PaperSize=A5
produces pages with a width of 21cm and a height of 14.8cm
Left Margin <nn><unit>
(marginLeft) Defines the width of the text-free margin: left
The default is taken from the mtext.conf.xml configuration file.
Left Page Offset <nn><unit>
(pagePosLeft) Allows the entire content of the page to be shifted sideways.
This setting is only implemented once a page of the document section has been
completely formatted. It does not influence line breaks or page breaks.
The indicated value is added to the global value Left (<default-text-offset
left>) in the mtext.conf.xml. Both together result in the distance between paper
margin and margin of the printed section.
Minimum Space on Page <nn><unit>
(minSpace) Minimum distance to the end of the page. The paragraph will be printed on a
new page if this minimum distance is exceeded.
This attribute is not bequeathed to the following paragraph.
Output Control Validity Current Page|Next Page
(OutputControlValidity) • Current Page: via the outputControlValidity attribute it can be defined for all
printing attributes (outputTray, duplexMode, Copies, Collate, mediumMap,
paperSource, pageSide and watermark) that they are applied to the current
page.
M/TEXT Classic Commands 6.26 119

Commands
Available Properties
Property Explanation
• Next Page (default): The output attributes are only valid from the
next .SECTION created page on.
This attribute is not bequeathed to the following paragraph.
Page Content Height <nn><unit>
(contentHeight) Defines the hight of the printable section of the page – different from paperSize
attribute.
This attribute should not be used, it is supported for compatability
reasons.
Use the attributes topMargin, bottomMargin, headerHeight and footerHeight to
define the printable section of the page.
If the contentHeight attribute is defined, the attributes bottomMargin and
footerHeight are ignored.
Paper Size <paper_size_name>|(<nn>,<nn>)
(paperSize) Defines the paper size via the selection of predefined formats or via a user-
defined paper size (<nn>,<nn>).
Default: A4
Right Margin <nn><unit>
(marginRight) Defines the width of the text-free margin: right.
Top Margin <nn><unit>
(marginTop) Defines the height of the text-free margin: top
The default is taken from the mtext.conf.xml configuration file.
Top Page Offset <nn><unit>
(pagePosTop) Allows the entire content of the page to be shifted upwards/downwards.
This setting is only implemented once a page of the document section has been
completely formatted. It does not influence line breaks or page breaks.
The indicated value is added to the global value Top (<default-text-offset top>)
in the mtext.conf.xml. Both together result in the distance between paper
margin and margin of the printed section.
Printing
Collate Copies True|False
(collate) Determines whether the generated copies should be sorted
Copies <nn>
(copies) Number of copies of the first page of the document section.
The .SECTION copies=n command should not be used with M/OMS or
printing via M/OMS. This is, because copies=n adds control characters
to the data stream (eg. in PCL) to create copies. Like this M/OMS
M/TEXT Classic Commands 6.26 120

Commands
Available Properties
Property Explanation
does not get to know about the copy pages and the page count is not
correct any more.
Duplex Mode In Duplex mode all front and back pages are filled with document contents.
With the Semi-Duplex value the document content will only be output on the
(duplexMode) front pages and you can use the Layout empty back pages parameter to define
static layouts for the backpage.
Selecting a duplex mode the turning the sheets may be turned over the short or
the long edge.
The following options are available:
Default: Simplex
This setting can be changed in the M/TEXT Editor's print dialog if all
pages and sections of the document have the same duplex settings.
Medium Map <medium_map>
(mediumMap) Name of an AFP medium map for the pages that will be generated with
this .SECTION.
Valid for AFP output only.
Output Tray output_tray
(outputTray) Logical name of the output tray of the printer that is to be used to output the
document section.
The logical name is mapped on a real value for each destination in the
mtext.conf.xml configuration file.
This parameter is not yet supported for local printing. Output trays
can only be used in central print, i.e. if the print file is produced on
the server via a destination.
Page Side Front|Back|Next
(pageSide) Output of the first page of th document section is on the side of the sheet
stated here. Front or Back is only relevant for the DuplexLongEdge duplex
mode.
Default: Next
This attribute is not bequeathed.
Paper Source <paper_source>
(PaperSource) Logical name of the paper source of the printer (feeder) that is to be used to
output the document section.
The logical name is mapped on a real value for each destination in the
mtext.conf.xml configuration file.
M/TEXT Classic Commands 6.26 121

Commands
Available Properties
Property Explanation
This parameter will only be supported for local printing if a number is
set as the symbolic name of a paper source.
Watermark (#watermark,<nn> cm , <nn> cm )| none
(watermark) Defines the watermark, and the left and top positions of the watermark as well
as the layer.
The default layer is Background, which – in contrast to Behind text –
is also placed behind graphics.
You can switch off the watermark for the document section using the
value none.
Several document sections can be defined on a page. In this case, the attributes that were
defined in the document section that generated this page will apply to the page: this is always
the first .SECTION command on the first page of a document, on the following pages it is
the .SECTION command that produced the page break. A section starts a page when:
• the attribute break before is defined in the current .SECTION command
• in the preceding .SECTION command the attribute break after is defined
• the content extent produces an automatic page break.
Exceptions: marginLeft and marginRight
Most attributes are bequeathed, i.e. they are valid until they are overwritten explicitly (see
following graphic).
Exceptions:
• all column attributes: columnsMarginRight, columnCount, columnLeft and columnGap
• pagebreaks bevor and after a section change: breakBefore and breakAfter
• the attribute PageSide
M/TEXT Classic Commands 6.26 122

Commands
.SECTION Output Restrictions
| Command | PDF TIF | PostScript | PCL AFP | Local print, |
| ------- | ------- | ---------- | ------- | ------------ |
Editor, Preview
| .SECTION copies      | no no | yes | yes yes | no  |
| -------------------- | ----- | --- | ------- | --- |
| .SECTION collate     | no no | yes | yes yes | no  |
| .SECTION duplexMode  | no no | yes | yes yes | yes |
| .SECTION outputTray  | no no | yes | yes yes | no  |
| .SECTION paperSource | no no | yes | yes yes | yes |
| .SECTION pageSide    | no no | yes | yes yes | no  |
M/TEXT Classic Commands 6.26 123

Commands
1.78.1 .SECTION: Header and Footer Examples with
page or section break
1.78.1.1 Changing headers and footers without resetting the
page numbering
M/TEXT Classic Commands 6.26 124

Commands
M/TEXT Classic Commands 6.26 125

Commands
1.78.1.2 Changing headers and footers and resetting the page
numbering
*)
#Footer1 or definition for section1 with the parameter footerOnLastPage=true
.SECTION breakBefore=Page footer=#Footer2 header=#Header2 pageNumberStart=1
#Header2
M/TEXT Classic Commands 6.26 126

Commands
*)
#Footer1 or definition for section1 with the parameter footerOnLastPage=true
.SECTION breakBefore=Page footer=#Footer2 header=#Header2 pageNumberStart=1
*)
.SECTION breakBefore=Page footer=#Footer2 header=#Header2 pageNumberStart=1
#Header2
M/TEXT Classic Commands 6.26 127

Commands
*)
.SECTION breakBefore=Page footer=#Footer2 header=#Header2 pageNumberStart=1
*)
#Footer1 or definition of section1 with parameter footerOnLastPage=true
.SECTION breakBefore=Page footer=none header=none pageNumberStart=1
M/TEXT Classic Commands 6.26 128

Commands
*)
.SECTION breakBefore=Page footer=none header=none pageNumberStart=1
1.79 .SERIAL Creating Serial Letters within
the Data Mapping
An XML data source can contain data for several documents, e.g. multiple address data, when a
letter has to be sent to different addresses.
If the XML data source contains such a repetitive structure with data for a document, you can
use the .SERIAL command. .SERIAL defines a data model node as the trigger for the serial letter
function. The formatter generates a new document for each appearance of an instance of this
node.
.SERIAL <$dataprovider> [AS <$datavar>]
Parameter Explanation
<$dataprovider> Name of the data model node that represents the document data limit.
The formatter produces a new document for each data instance.
<$datavar> Alias, by which the data instance is addressed.
If this parameter is not set, $current will be used.
If a document based on this dynamic document template is produced, then one M/TEXT
document is produced that contains the data for all documents.
• When this document is prepared for printing, an output document will be produced for each
document data block (i.e. more than one document is also produced in M/OMS).
• If such a document is loaded in the editor, only the first state of the document will be shown
for performance reasons. Within M/Workbench it is possible to scroll through all document
instances in the test document.
M/TEXT Classic Commands 6.26 129

Commands
Only one .SERIAL command may be given in a document template.
1.80 .SET Assigning a Value to a Variable
Use the .SET command to give a variable a fixed value (number, character sequence) and/or to
provide it with the contents of another variable.
.SET *variable,<value>
.SET *MT-Metadata.<xxx>,<value>
Parameter Explanation
*variable Local or global variable; its value is the data (and/or variable) to the right of the
comma.
*MT-Metadata.<xxx> Metadata, for which the value is set.
Setting of Meta Data from out of a model only is possible during
explain. In a model with .ECK, the setting has to happen bevor
the .ECK command.
<value> an alphanumeric direct value (character string made up of numbers, letters
and special characters) or a variable Variable whose content is transferred to
*variable.
By embedding .SET in logical queries, values can be assigned to variables based on certain
prerequisites
For arithmetic operations, you can use .SET to initialise the result variable with the desired
number of decimal places after the comma (maximum 10).
M/TEXT rounds when calculating using the following common method: It decides which
is the last digit to keep and increases it by 1 if the next digit is 5 or more (this is called
rounding up) or leaves it the same if the next digit is 4 or less (this is called rounding
down).
In a model, the local variables get their values from dialog entries or direct entries in model
lines. You must assign values to global variables when these values are needed in the document
beyond the limits of the model, or in other models.
Here, the system variable *MT-PAGECOUNT is just a placeholder, which only has a value
after formatting the document. An attempt to use the system variable in an assignment
(.SET) is reported as an error in M/Workbench.
For more information see .STG Isolating a Sub-String from a Variable and .ZON Creating
a Numerically Zoned Field.
1.81 .SETCONTENT Filling Variables with
Text Excerpts
You can use the command .SETCONTENT to transfer selected text or output from a document to
a M/TEXT Variable.
M/TEXT Classic Commands 6.26 130

Commands
This function could be used, for example, to transfer free text to a M/OMS document
and then process it in a M/OMS stack.
The command .SETCONTENT START *variable and .SETCONTENT END frame the text selected
from the document; that is, the text to be placed in the variable. Only pure text will be
transferred to the variable. No structure information (e.g. table commands) will be transferred.
Typographic commands (such as bold or underlined) will not be transferred.
However, 'whitespace' characters, such as Tab (09) remain in place, and the paragraph mark for a
new paragraph (10) will be implemented.
.SETCONTENT START *variable
.SETCONTENT END>
Parameter Explanation
*variable Name of the variable that is filled with selected text excerpts from the
document.
.SETCONTENT is not interpreted in Explain mode. Accordingly the content of the
variables can not be transferred to metadata.
1.82 .SIN Calculating a Sine
The .SIN command calculates the sine of an angle (0 to 360°) from its radian. This radian is given
in a variable
.SIN *variable
Parameter Explanation
*variable Variable that initially contains the radian of the angle. After .SIN has been
executed, it contains the sine of the angle.
The sine has a minimum of 4 decimal places but can have up to 10, depending on the
initialisation of the variable that contains the sine. In a negative sine, the minus sign (-) comes
after the last digit.
Example: The sine function
.SET *SIN,0,000000 Initialise
.ADD *SIN,35,5 Add the degrees
.DIV *SIN,180 Divide by 180
.SIN *SIN Calculate the sine
For more information see .COS Calculating a Cosine.
M/TEXT Classic Commands 6.26 131

Commands
1.83 .SPLIT Parsing a String
The .SPLIT command allows to split content of a string by a defined character into substrings. It
stores the number of substrings in a defined target variable and the content of the substrings
into automatically generated indexed variables.
.SPLIT *target,<splitOn>,<expression>
Parameter Explanation
*target *target is the target variable. After this command, *target will contain the
number of substrings found, *target(1) will contain the first string, *target(2)
will contain the second string, and so on.
<splitOn> Defines the character(s) on which to split the following string.
The parameter has to be given in apostrophes if there are blank and/or comma
among the splitOn characters.
The splitting is done on every defined splitOn character.
It is not possible to define a string as splitOn character.
<expression> string you want to split.
It can be a combination of constant strings, variables or data provider
expressions.
.SET *A,alfa,beta,gamma
.SPLIT *S,',',*A
.PAR
count = *S
.PAR
S1: *S(1)
.PAR
S2: *S(2)
.PAR
S3: *S(3)
Printed is:
count = 3
S1: alfa
S2: beta
S3: gamma
1.84 .SQR Calculating a Square Root
The .SQR command extracts the root of a variable (positive decimal number or whole number)
with the root exponent 2.
.SQR *variable
Parameter Explanation
*variable Variable that contains the radicand. After the execution of .SQR it contains the
root itself.
M/TEXT Classic Commands 6.26 132

Commands
The .SQR command calculates the square root of positive whole numbers and decimal numbers,
each with up to 10 places. The square root of a whole number always has 4 decimal places; the
square root of a decimal number has a minimum of 4 and a maximum of 10 decimal places,
depending on how the radicand is initialised.
1.85 .STG Isolating a Sub-String from a
Variable
The .STG command assigns extracts (sub-strings) from one variable to another variable. You can
also transfer part of a character string from one (source) variable to another (target) variable.
.STG *variable1, <from>,<length>,*variable2
Parameter Explanation
*variable1 Target variable to which sub-strings from the contents of the variable *variable2
are assigned.
*variable2 Source variable from which the sub-string is taken.
<from> The extract starts in character position <from>.
<length> The sub-string is <length> characters long.
For more information see .DSC STG Supplying a Substring to Local Variable , .LEN
Determining the Number of Characters in Variables and .ZON Creating a Numerically
Zoned Field.
1.86 .STK Storing Lines in a Stack
The.STK command begins the storage of document lines in a stack (buffer). Use the command
.PUT to specify where the stored lines are printed out. After the lines are printed, the stack is
empty
.STK <nn>
.STK CLR
.STK {END|0}
Parameter Explanation
<nn> Specify the number of the stack (1 to 99) and place the subsequent document
lines in that stack.
{0|END} End storage; storage can be in different stacks. A single instruction .STK 0/.STK
END after the last stored line or before the first line to be printed ends all the
stack entries.
CLR The entire stack is emptied
The command .STK <nn> causes subsequent document lines, up to the command .STK 0/.STK
END, to be formatted according to the commands in the text. They are not printed, but placed in
the indicated buffer. You can use the .PUT <nn> command to output the lines later on.
M/TEXT Classic Commands 6.26 133

Commands
The commands .OCL GRF and .GRF can also be used in the buffer.
Variables in stored text have the values assigned to them after .STK.
The commands .STK and .PUT may not be nested.
For more information see .PUT Buffer Output.
1.87 .STYLE Defining Paragraph Templates
Use the .STYLE command to define paragraph templates that can be accessed using the .PAR
style instruction. .
.STYLE < 'new paragraph template name'> [style=< 'paragraph template name'>] <properties>
All defined styles are all based on a default style called Default, so they are always extended by
the parameters set in Style Default, which are not included in the style definition. If no STYLE
Default is defined, the system default style is used with the parameters
Align=left Color=Black textBgColor=None
is used.
We recommend defining your own default style at the beginning of the
#DOCUMENT_DEFAULTS and setting the defaults for subsequent style definitions
or paragraphs in it. Please note that the style default may only be defined once per
document and avoid redefining styles within a document.
The attributes for the paragraph template can be defined in the PROPERTIES view
(for detailed information about the parameters see Section 1.72.1, “Defining the
parameters”):
M/TEXT Classic Commands 6.26 134

Commands
Parameter Explanation
<'new paragraph template Name of the paragraph template
name'>
If the name contains blanks, it has to be placed within inverted
commas
Tip: Choose a meaningful name. All paragraph templates defined for
a document are offered to users in a combo-box in the editor and can
be assigned to individual paragraphs.
STYLE=<'paragraph When defining a template, the properties of another paragraph template will be
template name'> bequeathed.
M/TEXT Classic Commands 6.26 135

Commands
Parameter Explanation
<properties> The properties correspond to those described under the .PAR command (see
.PAR Defining a New Paragraph ).
If the .STYLE command is given within a paragraph, it generates a new paragraph for
the following text. There is one exception: the command .STYLE 'AutomaticStyle< nn> ',
which is automatically generated within plaintext models when changing font or color
within the paragraph, does not generate a new paragraph (see Section 1.87.2, “Inline
Styles to Change the Character Format within a Paragraph”).
Sample model #DOCUMENT_DEFAULTS with .STYLE
.STYLE Default font=Font(SANS,10) align=left left=0cm right=3cm spaceBefore=0pt spaceAfter=0pt
orphans=2 widows=2
.STYLE Normal spaceAfter=6pt
.STYLE Pending style=Normal left=1.25cm first=0
.STYLE Enumeration Style=Pending bullet=graphics bulletgraphic=boxshadesmall bulletcolor=red
For more information see .PAR Defining a New Paragraph.
1.87.1 Define individual styles of lists and
enumerations
Each enumeration and numbering function can be implicitly assigned a style with a specific
name. The assignment of an individual style is done by defining a style (.STYLE) with the
corresponding name in a template or model.
The assignment applies to the functions in the toolbar and the corresponding functions in the
"Format" menu.
Function Style name
Bullet mt-ui-bullet-n
Numbering with letters mt-ui-numbering-letter-n
Numbering with Arabic numbers mt-ui-numbering-number-n
Numbering with Roman numbers mt-ui-numbering-roman-n
Outline mt-ui-numbering-outline-n
The "-n" suffix in the style name is used to assign styles for the different enumeration or
numbering levels. "-1" refers to the first level, "-2" to the second level, etc.
In the following example, styles are defined that are assigned to the enumeration
functions of the first and second levels:
.STYLE mt-ui-bullet-1 bulletlevel=1 left=1cm first=0cm bullet=Graphics \
bulletgraphic=Circle
.STYLE mt-ui-bullet-2 bulletlevel=2 left=2cm first=1cm bullet=Graphics \
bulletgraphic=Triangle
M/TEXT Classic Commands 6.26 136

Commands
1.87.2 Inline Styles to Change the Character Format
within a Paragraph
So-called inline styles change the character format within a paragraph. You can only use inline
styles if paragraph templates have been defined. The format defined in the paragraph template
can then be accessed in the text via < style paragraph template name>. This format is valid until
the <style> end marker.
.STYLE red Color=red
.PAR Style=default
This text is black (Default).
.PAR Style=red
This text is red.
.PAR Style=default
This text is black with one <style red>red<style> word.
If a paragraph template, which was not defined beforehand using .STYLE, is accessed
using <style paragraph template name>, a formatting error will result
1.88 .SUB Subtraction
The.SUB command subtracts a number or the content of a variable from the content of another
variable. The difference is placed in the first operand (*variable)
.SUB *variable,<number>
Parameter Explanation
*variable Variable from which the direct value number or the content of another variable
is subtracted.
<number> Variable or direct value to be subtracted.
The .SUB command subtracts whole numbers and decimal numbers. Whole numbers may count
up to 15 places, decimal numbers are also permitted up to 15 places all in all, on the left and the
right of the decimal point. Thousands comma and decimal points as well as leading zeros are not
counted.
The number of decimal positions in the result is the same as in the first operand before the
subtraction. For example, if you wish to have up to four decimal places in the result, you must
use the .SET command before the subtraction operation to initialise the variable with 4 decimal
places (.SET *VAX 0,0000).
M/TEXT Classic Commands 6.26 137

Commands
1.89 .SWITCH Defining a Simple Condition
The .SWITCH command is a simplified variant of the .IF instruction. It outputs a condition which
opens up more than one possibility that are shown in .CASE statements. .SWITCH compares its
own values with the strings or numeric values in the .CASE instructions and a definitive selection
is made.
.SWITCH <expression>
.CASE <constant>
...
.CASE <constant>
...
.CASE_DEFAULT
...
.END
Only .CASE, .CASE_DEFAULT, .DSC or .END is permitted after a .SWITCH command. All
other instructions will produce an error message in M/Workbench.
Parameter Explanation
<expression> <expression> stands for any combination of variables, constants and data
providers.
Individual parameters have to placed in inverted commas if they contain
commas or blanks.
<numeric> The (optional) numeric comparison is triggered by the numeric() keyword, e.g.
.SWITCH numeric(*ABC).
An empty value is treated as 0 and leading zeros are ignored (e.g. 01 and 1 are
considered to be the same value).
See Section 1.50, “.IF Defining a logical Condition”.
*variable .SWITCH *variable leads to the selection of the valid .CASE statement via
comparison with the value of the variable.
$dataprovider .SWITCH $dataprovider leads to the selection of the valid .CASE statement via
comparison with the value of the data provider.
.SWITCH $data.language
.CASE German
.PAR language= ...
Der Absatztext in Deutsch ...
.CASE Italian
...
.CASE French
...
For more information see .CASE Simple Alternatives for Conditions.
M/TEXT Classic Commands 6.26 138

Commands
1.90 .TABLE Defining a Table
The .TABLE command produces a table. Rows and cells can be defined within the table (i.e.
between the .TABLE <attributes> and .TABLE END commands) using the .ROW and .CELL
instructions respectively.
This syntax makes it possible for the definition of a table to be distributed over several models.
For example, one could create a model that opens the table, a model that produces the rows and
a model that closes the table.
.TABLE cols= number of columns> [rows=<number of lines>] [left=<nn><unit>] [widths=(<nn><unit>,
…)] [spaceafter=<nn><unit>] [spacebefore=<nn><unit>] [style=<table border>] [parStyle= <paragraph
template>] [bgcolor=<color>] [columncolors=<color>] [columnParStyles= <paragraph template>]
[keepWithNext=true|false] [keepWithPrevious=true|false] [vAlign=top|center|bottom]
.TABLE END
• Tables that are opened in a model have to be closed again in a (further) model. Thus,
if a table is just opened in a model (.TABLE without .TABLE END) or just closed in a
model (.TABLE END without .TABLE), a .NGT instruction has to prevent the model
resolution.
• Table commands may not be nested with border commands (.BOX) (see Section 8.2.5,
“.BOX Drawing a Box around Text”).
• Local variables may not be used in headers.
The attributes for the table can be defined in the PROPERTIES view:
The distance between cell borders and content can be defined via the TABLE dialog of
the editor. For more information please consult the M/TEXT User Interface manual.
M/TEXT Classic Commands 6.26 139

Commands
Parameter Explanation
Main
Always on One page Yes|No
(keep) Yes: The complete table is output on one single page. If necessary this option
inserts a pagebreak automatically. The table is also kept together if orphans are
defined.
Background Color <color>
(BgColor) Defines the background color of the table.
The color can be defined:
• via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
.PAR BgColor=RGB(0,0,255)
.PAR BgColor=red
.PAR BgColor=CMYK(0.0,0.3613,0.0588,0.2017)
.PAR BgColor=CMYK(0.34,20%,0.782,50%)
Default can also be given as a color value (bgcolor=default); that
would be the same as not setting this parameter.
You can define the bgcolor=color parameter at the table level
(.TABLE), at the row level (.ROW) and at the cell level (.CELL).
Moreover, you can define the background color for the individual
table columns at the table level via the columncolors=<color>
parameter. When you define the background colors, the following
priority levels exist (in descending order): Cell, column, row, table
If, for example, you define a table of which the second column has
to be blue and the third column red, the cell at the position 3,2 will
be blue because the color definition of the column takes precedence
over that for the row.
Border Style The style for the table border is defined in the following dialog:
(Style)
style=stylename[(lineWidth,color,lineType,
horizontalPadding,verticalPadding)
• stylename is simple for all border lines, horizontal for just horizontal
lines, vertical for just vertical lines, box for a line around the table or row
and empty for no lines at all.
M/TEXT Classic Commands 6.26 140

Commands
Parameter Explanation
• lineWidth is a non-negative integer. The value is multiplied by 0.15mm in
renderers to get the line width.
• color is either a color name (red, blue, black, etc.) or an exact color specified
as RGB or CMYK.
• lineType is none, simple, lines, dots or double.
• horizontalPadding is used for left and right distance between cell content
and cell borders. It is a value with unit (e.g. 1cm or 3pt). The default unit is
mgraf (0.1mm).
• verticalPadding is used for top and bottom distance between cell content
and cell borders. It is a value with unit. The default unit is mgraf (0.1mm).
Examples:
style=simple(,,,,1cm)
This instruction denotes the default table border with all lines with
the default line width (1), default color (black), default line style (line),
default horizontal padding (0.1 inch) and vertical padding being 1 cm.
style=simple(1,black,simple,1mm)
This example defines just a horizontal padding, keeping the default
value for vertical.
style=simple(1,black,simple)
The previous versions syntax still works the same as it did and uses
the default horizontal padding 0.1 inch and default vertical padding
0.05 inch.
For more information see Tables, Rows and Cell Borders in Practice.
Default Paragraph Style sets the style for paragraphs in the table
(parStyle) If an individual style is explicitly defined within the table for a paragraph (.PAR
style=paragraph style), parameters from a style set with parStyle may also come
into play if these parameters were defined neither in the paragraph style nor in
the style default.
If no paragraph style sheet is defined for the paragraphs within a
table, the paragraph attributes defined for the paragraph before the
table are used in the table.
ID Unique, symbolic Id.
(id) The Id is transferred to output formats that include structure information
(e.g. HTML), and can, for example, be used to address elements in "Styling
Languages" (e.g. CSS for HTML-Output).
Keep with Next Protects the table line from being seperated from the following table line by a
page break.
(keepWithNext)
Keep with Previous Protects the table line from being seperated from the previous table line by a
page break.
(keepWithPrevious)
Minimum space on page This parameter indicates how much space has to be available on the page at
least to start the table on the current pagei. If less is available a pagebreak is
(minSpace) inserted.
Orphans <number of lines>
(orphans)
M/TEXT Classic Commands 6.26 141

Commands
Parameter Explanation
Number of lines that has to be printed on the current page if the paragraph
is split up by an automatic page break. The orphans only refer to the table
content - not to the header.
If orphans is set to 2 and the table header covers one line at least
three lines are printed on the current page (header=1 and table
content=2).
Default: 2
With orphans= 0 and widows= 0 the whole table will be output on a
page where it fits.
Role in output structure Table
(Role) Use the .TABLE role to select a standard structure type for paragraphs as
defined in the PDF specifications. It contains running text or other elements
of 'normal' paragraphs (as opposed to special layouts such as spreadsheets or
lists). It will then be used when creating output formats containing structure
information.
You can find more information under "Creating Accessible PDF/UA
Documents using M/TEXT" in the manual "M/Workbench for M/TEXT -
Administration and Configuration" (MWorkbench_En.pdf).
Row Count <number of lines>
(Rows) Defines the number of rows in the table.
If this parameter has been set, the table will be created with the number of
rows defined here. If this parameter has been omitted, the table will be created
with one row and then expanded according to other commands (.ROW).
Vertical Alignment Top|Center|Bottom
(vAlign) Vertical alignment of the text in the table cells. If there is no other definition for
the cells and rows this value is used for the table.
Default: Top
Widows <number of lines>
Number of lines that are moved to the next page if the table is split up by an
automatic page break. The widows only refer to the table content - not to the
footer.
If widows is set to 2 and the table footer covers one line at least three
lines are printed on the current page (table content=2 and table
footer=1).
Default: 2
With orphans= 0 and widows= 0 the whole table will be output on a
page where it fits.
Columns
Column Colors <color>
(ColumnColors) Defines the background color of the columns of the table.
The color can be defined:
• via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
M/TEXT Classic Commands 6.26 142

Commands
Parameter Explanation
Should the columns of the table remain 'colorless', you can ‘bleach’
the column position or you can enter the default value.
Examples:
columncolors=(,red,blue,red)
columncolors=(default,RGB(125,125,125),
,RGB(125,125,125))
Use the bgcolor=<color> parameter to define the background color
for other elements of the table (the whole table, individual rows or
cells).
Count <number of columns>
(Cols) Defines the number of columns in the table. The parameter has to be defined
and it marks the beginning of a table.
Paragraph Styles sets the style for the paragraphs in a table column
(columnParStyles)
Widths (<nn><unit>, <nn><unit>,…)
(Widths) Widths of the columns
The values of the individual columns are separated by a comma and enclosed
in brackets.
w=(5cm,2cm,4cm)
By default, the columns have the same width and the table fills the entire page
width.
A column "disappears" when the column width is set at 0.
Indents
Left <nn><unit>
(Left) Distance of the table from the left edge of the sheet
Space After <nn><unit>
(spaceafter) Space after the table.
Space Before <nn><unit>
(spacebevore) Space before the table
END Ends the table
You can create a manual page break within the table using .PAG. This page break is
inserted before the next row (.ROW).
1.90.1 .TABLEFOOTER Repeating a Table Footer
Table rows surrounded by the .TABLEFOOTER and .TABLEFOOTER END commands are used
as table footer on following pages. You can use the parameter footerOnLastPage to determine
M/TEXT Classic Commands 6.26 143

Commands
whether or not the footer should also be shown on the last output page of the table. The default
setting is true.
.TABLEFOOTER
.ROW
…
.ROW [END]
.TABLEFOOTER END
Table calculations:
To output calculation results in the footer (e.g. subtotals from rows or additions to
totals) the TABLEFOOTER has to be defined in the beginning of the table right before
the first .ROW instruction.
Furthermore the calculations have to be executed within a single row.
Example:
.TABLE
.ROW
...
.ROW END
.ROW
.CELL
...
.CELL END
.ADD *A,*B
.ROW END
.ROW
...
.ROW END
.TABLE END
• Since Version 6.5 the contents of the table footer are dynamic, thus the variable
values are adjusted at the end of each page.
• In table footers, it is not allowed to use local variables.
1.90.2 .TABLEHEADER Repeating a Table Header
Table rows surrounded by the .TABLEHEADER and .TABLEHEADER END commands are used as
table header on following pages. You can use the parameter headerOnFirstPage to determine
whether or not the header should also be shown on the first output page of the table. The
default setting is true.
.TABLEHEADER
.ROW
...
.ROW [END]
.TABLEHEADER END
M/TEXT Classic Commands 6.26 144

Commands
Table calculations:
To output calculation results in the header (e.g. subtotals from rows or additions to
totals) the TABLEHEADER has to be defined in the beginning of the table right before
the first .ROW instruction.
Furthermore the calculations have to be executed within a single row.
Example:
.TABLE
.ROW
...
.ROW END
.ROW
.CELL
...
.CELL END
.ADD *A,*B
.ROW END
.ROW
...
.ROW END
.TABLE END
• Since Version 6.5 the contents of the table header are dynamic, thus the variable
values are adjusted at the beginning of each page.
• In table headers, it is not allowed to use local variables.
1.90.3 .ROW Defining a Table Row
The .ROW command defines a new table row.
.ROW [properties]
The attributes for the table rows can be defined in the PROPERTIES view:
You can also state most of the keywords and parameters in abbreviated form by
entering the capital letters used in the attributes e.g. c=5 instead of cols=5.
Parameter Explanation
Main
Background Color <color>
(BgColor) Defines the background color of the row.
M/TEXT Classic Commands 6.26 145

Commands
Parameter Explanation
The color can be defined:
• via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
Examples:
bgcolor=red
bgcolor=RGB(125,125,125)
bgcolor=CMYK(0.0,0.3613,0.0588,0.2017)
Default can also be given as a color value (bgcolor=default); that
would be the same as not setting this parameter.
You can define the bgcolor=color parameter at the table level
(.TABLE), at the row level (.ROW) and at the cell level (.CELL).
Moreover, you can define the background color for the individual
table columns at the table level via the columncolors=<color>
parameter. When you define the background colors, the following
priority levels exist (in descending order): Cell, column, row, table
If, for example, you define a table of which the second column has
to be blue and the third column red, the cell at the position 3,2 will
be blue because the color definition of the column takes precedence
over that for the row.
Border Style The style for the row border is defined in the following dialog:
(Style)
You will find more detailed information about the border style
definition under Section 1.90, “.TABLE Defining a Table” as well as
under Section 1.90.5, “Tables, Rows and Cell Borders in Practice”.
Column Count <number of columns>
(Cols) Defines a number of columns for this table row that deviates from the entire
table.
Default Paragraph Style sets the style for the paragraphs in a table row
(parStyle)
ID Unique symbolic Id.
(id)
M/TEXT Classic Commands 6.26 146

Commands
Parameter Explanation
The Id is transferred to output formats that include structure information
(e.g. HTML), and can, for example, be used to address elements in "Styling
Languages" (e.g. CSS for HTML-Output).
Keep with Next Protects the table line from being seperated from the following table line by a
page break.
(keepWithNext)
If all the lines within a table are protected in this manner, the whole
table will remain together on one page. However, the user must then
ensure that there is enough space for the table on one page.
Keep with Previous Protects the table line from being seperated from the previous table line by a
page break.
(keepWithPrevious)
If all the lines within a table are protected in this manner, the whole
table will remain together on one page. However, the user must then
ensure that there is enough space for the table on one page.
Vertical Alignment Top|Center|Bottom
(vAlign) Vertical alignment of the text in the row. If this value is not specified the .TABLE
value for vertical alignment is used for the row.
Default: Top
END End of the row.
Optional command. A table row is ended automatically by the definition of a
new table row or by the end of the table.
1.90.4 .CELL Defining a Table Cell
The .CELL command defines a new table cell.
.CELL <properties>
The attributes for the table cells can be defined in the PROPERTIES view:
You can also state most of the keywords and parameters in abbreviated form by
entering the capital letters used in the attributes e.g. l instead of left.
Parameter Explanation
Main
M/TEXT Classic Commands 6.26 147

Commands
Parameter Explanation
Background Color <color>
(BgColor) Defines the background color of the cell.
The color can be defined:
• via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
bgcolor=red
bgcolor=RGB(125,125,125)
bgcolor=CMYK(0.0,0.3613,0.0588,0.2017)
Default can also be given as a color value (bgcolor=default); that
would be the same as not setting this parameter.
You can define the bgcolor=color parameter at the table level
(.TABLE), at the row level (.ROW) and at the cell level (.CELL).
Moreover, you can define the background color for the individual
table columns at the table level via the columncolors=<color>
parameter. When you define the background colors, the following
priority levels exist (in descending order):
Cell, column, row, table
If, for example, you define a table of which the second column has to be blue
and the third column red, the cell at the position 3,2 will be blue because the
color definition of the column takes precedence over that for the row.
Default Paragraph Style sets the style for the paragraphs in the cell
(parStyle)
ID Unique symbolic Id.
(id) The Id is transferred to output formats that include structure information
(e.g. HTML), and can, for example, be used to address elements in "Styling
Languages" (e.g. CSS for HTML-Output).
Role in Output Structure TD|THB|THC|THR
(Role) Use the .CELL role to select a standard structure type for cells within a table,
as defined in the PDF specifications. It contains simple data (TH) or table data
(TD). It will then be used when creating print formats containing structure
information.
You can find more information under "Creating Accessible PDF/UA
Documents using M/TEXT" in the manual "M/Workbench for M/TEXT -
Administration and Configuration" (MWorkbench_En.pdf).
• TD (Table data cell): Table cell with table content data
• THB (Table header both): Heading for table columns and rows, usually placed
at the top left of the table.
• THC (Table header cell): Table column header.
• THR (Table header row): Table row header.
Span columns <nn>
(span) This number of cells in a row will be combined to one.
M/TEXT Classic Commands 6.26 148

Commands
Parameter Explanation
Vertical Alignment Top|Center|Bottom
(vAlign) Vertical alignment of the text in the cell. If this value is not specified the .ROW
value for vertical alignment is used. If this one does not exist either the .TABLE
value for vertical alignment is used for the cell.
Default: Top
Width <nn><unit>
(Width) Defines a cell width that deviates from the cell width defined via .TABLE for the
entire table.
Frame
Bottom <border>
(Bottom) Bottom edge of the cell including type, width and color of the line (see the
following table "Parameters of the <border> attribute".)
If you do not define the width and color of the line via the left, right,
top or bottom attributes, the values of the level directly above will be
bequeathed.
Left <border>
(Left) Left edge of the cell including type, width and color of the line (see the following
table "Parameters of the <border> attribute".)
If you do not define the width and color of the line via the left, right,
top or bottom attributes, the values of the level directly above will be
bequeathed.
Right <border>
(Right) Right edge of the cell including type, width and color of the line (see the
following table "Parameters of the <border> attribute".)
If you do not define the width and color of the line via the left, right,
top or bottom attributes, the values of the level directly above will be
bequeathed.
Style The style for the cell border is defined in the following dialog:
(Style)
You will find more detailed information about the border style
definition under Section 1.90, “.TABLE Defining a Table” as well as
under Section 1.90.5, “Tables, Rows and Cell Borders in Practice”.
Top <border>
(Top) Top edge of the cell including type, width and color of the line (see the following
table "Parameters of the <border> attribute".)
M/TEXT Classic Commands 6.26 149

Commands
Parameter Explanation
If you do not define the width and color of the line via the left, right,
top or bottom attributes, the values of the level directly above will be
bequeathed.
END End of the cell.
Optional command. A table cell is ended automatically by the definition of a
new table cell, a new table row or by the table end.
Syntax of the <border> attribute value:
(<inset>,<border type>,<line width>,<color>)
Use the following dialog to define the border values:
Parameters of the <border> Attribute
Parameter Explanation
<inset> <nn><unit>
Distance between text and cell line.
<border type> none|simple|lines|dots|dotline
Type of line bordering the cell.
If you wish, you can also define the line type using the digits 0 to 4, whereby
none=0,…,dotline=4.
<line width> <nn>
The unit corresponds to 0.15 mm.
Width of the line bordering the cell.
<color> Color of the line bordering the cell.
The color can be defined:
• via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
You can use all M/TEXT commands (e.g. .PAR, .FON…) to design the cell content. A page
break within a cell is not possible.
M/TEXT Classic Commands 6.26 150

Commands
1.90.5 Tables, Rows and Cell Borders in Practice
There is a dialog that you can use to define the table, row and cell borders.
These settings can be assigned to the three levels in exactly this order:
• of the table definition (.TABLE),
• of the row definition (.ROW) and
• of the cell definition (.CELL).
If no style has been stated, the .TABLE style=simple will be used, i.e. a simple black line will be
drawn around each cell.
If the box style has been assigned to a table at the table level, the table will be enclosed
by a box. If the second column of this table is assigned the horizontal style, this row
receives an additional horizontal line.
For it is possible to define a border style for the table, for rows and for cells there have to be
rules to organize which style has priority when two different definitions exist for one border line.
As a general rule …
• thicker lines have the priority over thinner ones.
• Dots have the priority over lines and these have the priority over simple lines.
.TABLE
.ROW
.CELL Width=7.0cm Bottom=(0,Simple,1,Red)
.PAR style=Default
[1,1]
.CELL END
.ROW END
.ROW
.CELL Width=2.0cm Top=(100,Lines,1,Color(0,0,0))
.PAR style=default
[2.1]
.CELL END
.CELL Width=3.0cm Top=(100,Simple,1,Color(0,0,0))
.PAR
M/TEXT Classic Commands 6.26 151

Commands
[2,2]
.CELL END
.ROW END
.TABLE END
The resulting table has the following appearance:
Syntax of the <'table border template'> attribute:
<borderType>[(<lineWidth>[,<color>])]
Parameter of the <'table border template'> attribute
Parameter Explanation
Width Width of the line bordering the cell.
(lineWidth) The unit corresponds to 0.15 mm.
If this parameter is not set with .CELL, the value from the .ROW
level directly above will be used. If it is not set with .ROW, values
from .TABLE will only be taken over if the style parameter has been
omitted completely. Otherwise the default (1) will be set.
Color Color of the line bordering the cell.
(color) The color can be defined:
•
via selection in the standard dialog ,
• via color name: red, green, blue, white, black, lightgrey, grey, lightyellow, yellow,
darkgrey, pink, orange, magenta, cyan or
• via RGB values: [RGB](r,g,b) or
• via CMYK values: [CMYK](0.0-1.0,0.0-1.0,0.0-1.0,0.0-1.0)
You can define the color value default. This means that the color of
the parent element will be used (see the following example).
Style Style of the border:
(style)
You can select from no border (none), a simple line (simple), dotted lines
(lines), dots (dots) or a double line (double).
M/TEXT Classic Commands 6.26 152

Commands
Parameter of the <'table border template'> attribute
Parameter Explanation
Border type
(borderType)
• empty: The table has no border.
• box: An outer frame will be drawn around the table or row.
• horizontal: Horizontal lines will be drawn.
• simple: Each cell is bordered by a black line. (This is the default at the .TABLE
level)
• vertical: Vertical lines will be drawn.
Example on how to use the default color
.TABLE Cols=2 Widths=(8.0cm,8.0cm) Style=box(1,red)
Style=box(1,red)
Draws a red line around the whole table with line
.ROW width 1
.CELL The inner lines are invisible, they have width 0, but
still black color.
Row 1 Cell 1
.CELL
Row 1 Cell 2
.ROW
.CELL
Row 2 Cell 1
.CELL
Row 2 Cell 2
.ROW Style=box(3,default) Style=box(3,default)
M/TEXT Classic Commands 6.26 153

Commands
Draws a line in width 3 around the third row. Color
remains the same as set by .TABLE - black for inner
lines, red on the table edge.
.CELL r=(,dots,6,default) l=(,dots,6,default) r=(,dots,6,default) l=(,dots,6,default)
Row 3 Cell 1 right edge is dots, width 6, black color bequeathed
from .TABLE. Left also inherits color from .TABLE, it is
.CELL red as it is on the table edge.
Row 3 Cell 2
.ROW
.CELL
Row 4 Cell 1
.CELL
Row 4 Cell 2
.TABLE END
If, with the style=<'table border template'> attribute, you compile the <'table border
template'> parameter using several variables, you have to insert a dot (.) after the first
variable so that it is not interpreted as an indexed variable (see Section 7.2.2.3, “Indexed
Variables”).
Example:
style=*stylename.(*linewidth,*color)
1.91 .TEXTFRAME Defining a Textframe
The .TEXTFRAME command defines textframes on a page.
The .TEXTFRAME command is generated automatically when a text frame is created in the form
designer in M/Workbench. The content of the text frame and the format data are entered in an
own editor within the form designer. This editor is comparable to that for plain texts.
If logical commands are to be used within the text frame, this is only possible in the
code view of the model.
The attributes for the textframe can be defined in the PROPERTIES view:
M/TEXT Classic Commands 6.26 154

Commands
Parameter Explanation
Main
Default Paragraph Style sets the style for paragraphs in the text field.
(parStyle) If an own style is explicitly defined within the text field for a paragraph (.PAR
style=paragraph style), parameters from a style set with parStyle may also come
into effect if these parameters were defined neither in the paragraph style nor
in the style default.
ID Unique symbolic Id.
The Id is transferred to output formats that includes structure information
(e.g. HTML), and can, for example, be used to address elements in "Styling
Languages" (e.g. CSS for HTML-Output).
Overflow horizontal Ignore |Truncate|Error
(horizontalOverflow)
determines how to deal with content that does not fit within a text frame, e.g. if
the text is larger than the defined size.
• Ignore: the paragraph text will be divided into lines in such a way that the
individual lines fit into the horizontal text frame.
• Cut: the paragraph text will not be interrupted (created in one line) and will
be cut off at the defined width.
• Error: creates a formatting error if the single-line paragraph text exceeds the
borders of the horizontal text frame.
Overflow vertical Ignore |Truncate|Error
(verticalOverflow)
• Ignore: text will exceed the text frame borders on the vertical.
• Cut: the text will be cut off.
• Error: a formatting error will be created
Role in Output Structure Artifact| Figure
(role) Use the .IMAGE role to select a standard structure type for paragraphs as
defined in the PDF specifications. It contains running text or other elements
of 'normal' paragraphs (as opposed to special layouts such as spreadsheets or
M/TEXT Classic Commands 6.26 155

Commands
Parameter Explanation
lists). It will then be used when creating output formats containing structure
information.
You can find more information under "Creating Accessible PDF/UA
Documents using M/TEXT" in the manual "M/Workbench for M/TEXT -
Administration and Configuration" (MWorkbench_En.pdf).
• Artifact: Elements that are not output as content (e.g. page numbers, images
used for purely decorative purposes).
• Paragraph : Element with document content.
Frame
Background color Textframes can be highlighted by a background color.
(frameBackgroundColor) Use the dialog to define the color.
Syntax examples:
frameBackgroundColor=RGB(128,128,128)
frameBackgroundColor=yellow
If frames are also set, the background color fills the whole area determined by
the insets of the frame. If they are not set, the background color fills the area
which is defined by position and size of the textframe.
Bottom, Left, Right, Top Use these parameters to set textframe borders. Each frame is defined
separately in the dialog.
(FrameLeft, FrameTop,
FrameRight, The line width (1 to 6) corresponds to the following absolute values in cm:
FrameBottom)
• 1=0,015cm
• 2=0,03cm
• 3=0,045cm
• 4=0,06cm
• 5=0,075cm
• 6=0,09cm
Position and Size
Height <value with unit>
(height) Absolute textframe height.
This parameter is needed for the vertical alignment of text in a
textframe.
Horizontal Anchor Defines the horizontal anchor point.
(AnchorX) • absolute: The left margin is the anchor point for the positioning.
• relative: The left margin of the preceding paragraph is the anchor point for
the positioning.
Left The Left and Top parameters state the left, top corner of a text frame.
Top
Vertical Alignment top|center|bottom
(vAlign) Vertical alignment of the text in the textframe.
M/TEXT Classic Commands 6.26 156

Commands
Parameter Explanation
With the value vAlign=center the text content will be formatted first
and then be shifted to the bottom according to the formula:
(<height> - <computed text height >) / 2
This parameter will be ignored if no height value is given, if it is equal
zero or negative.
Vertical Anchor Defines the vertical anchor point.
(AnchorY) • absolute: The upper margin is the anchor point for the positioning.
• absolute_baseline: The upper margin is the anchor point for the positioning.
However, whereas .MOV A y assumes a baseline at the lower edge of the text,
.TEXTFRAME uses the upper edge of the text as the baseline. You can use this
parameter to switch – for compatibility reasons – to the baseline as in .MOV.
• relative: The lower edge of the preceding paragraph is the anchor point for
the positioning.
Width <value with unit>
Defines the width of the text frame.
Also supported:
• auto: the width of the text frame is set in such a way that the right edge of
the frame is in alignment with the right edge of the preceding paragraph.
• <size>: defines an explicit width for the text field.
The numbers for <size> can be given in the units stated under Left and Top,
e.g. width=50mm.
• parent: for compatibility reasons, the width is set as with the outdated .MOV
command.
END Ends the text field and thus also the active format settings within the text field.
The format settings are only valid within the text field. That means, for example, that the font has
to be set again for each text field, even if the same font is used in all the text fields.
The .TEXTFRAME command replaces the .MOV command.
1.92 .TODO Setting the ToDo Flag
You can enter the .TODO command in models to set a flag for tasks that have to be done
(<message>).
These tasks can be displayed in a view (menu WINDOW/SHOW VIEW/TASKS).
.TODO <message>
A warning will be issued if a model containing the .TODO instruction is activated.
For more information see .FIXME Setting the FixMe Flag.
M/TEXT Classic Commands 6.26 157

Commands
1.93 .UCT Converting to Upper Case
The.UCT command converts text in a local variable from a mixture of upper and lower case to
upper case.
.UCT *variable
Parameter Explanation
*variable Local or global variable whose text content (in both upper and lower case) is
to be converted to upper case letters. Note that in the German language, the
letter 'ß' is not converted.
You can use .UCT for text which is entered in a mixture of upper and lower case letters, but
which must all be upper case at the point at which it is tested against a fixed value, such as
question prompts which must be entered with Y/y or N/n, or with header data which is gathered
in the model dialog as a mixture of upper and lower case, but must be printed in upper case.
For more information see .LOW Converting Upper Case Letters to Lower Case.
1.94 .USES Referencing the Data Model
The .USES command references a data model and defines the name by which the model should
be addressed. The command can be used in a dynamic document template or in a model.
.USES <datamodel> [AS $<dataprovider>] [instance=required|optional] [with=$<dataprovider.subnode> AS
$<dataprovider>
Parameter Explanation
<datamodel> Name of the data model to be used. Please note the following syntax:
[<directory\]<datamodel name>[:<node>.<sub node>]
Examples:
.USES invoice AS $BR
.USES Model\personaldata AS $PERSON
.USES invoicedata:invoice.contractdata AS $IC
If you use a colon to address sub nodes within a model only one
instance is available for Multiple nodes. On the other hand, within
document templates it is possible to apply e.g. .FOREACH to include
all values of the sub node.
The available data models can be accessed via the code completion.
AS $<dataprovider> Alias for the associated mapping
When editing the model in M/Workbench, you can state $<dataprovider> to
access the elements of the specified data models.
M/TEXT Classic Commands 6.26 158

Commands
Parameter Explanation
If you do not specify a $<dataprovider>, the elements of the data model will be
available via the default $current.
If you set the .USES command several times, you have to define a
$<dataprovider>.
.USES is ignored during runtime. During runtime, you have to ensure
that the data model variables in the model are available under the
name $<dataprovider>. You can achieve this either by using the
same names with the mapping in the data binding or by the relevant
allocations in the dynamic document template.
instance required|optional
required: When using the model, an instance of the data model has to be
included by a mapping.
optional: When using the model, an instance of the data model is created.
with You can use the with attribute to address sub nodes of the datamodel
referenced by the .USES command under a new name. The alias simplifies the
way the names are written.
For more information see .WITH Defining Alias Names for Data Model
Nodes
For more information see .WITH Defining Alias Names for Data Model Nodes and
.FOREACH Processing Elements of Repeat Structures in a Loop.
1.95 .WATERMARK Outputting Watermarks
Use the .WATERMARK command to output a watermark in an M/TEXT document.
.WATERMARK <# watermark> Top=<nn>cm Left=<nn>cm [Layer=Background|BehindText|AboveText]
.WATERMARK NONE
M/TEXT Classic Commands 6.26 159

Commands
The watermark specified by <# watermark> will be output on all the ensuing pages of the
document at the position defined by top and left.
Parameter Explanation
<#watermark> You have to create the watermark file as a resource in M/Workbench. The file is
a form with graphic commands.
A watermark file may not contain variables nor logical instructions.
Top / Left When a watermark file is switched on for a document, the print starting point
(in cm) for the watermark will be transferred via the top and left parameters.
The positions given in the form are relative to this print starting point.
Layer Background|BehindText|AboveText
You can define the layer of the watermark (s. also the corresponding option for
.SECTION).
NONE Ends output of the watermark.
In the destination configuration or in the M/OMS stack definition, you can set the
.SECTION command to output watermarks for a document section in addition to calling
a watermark in a model.
For more information see .SECTION Defining a New Section and the Configuring and
Administrating of M/OMS manual (MOMS_Administration_En.pdf) and the manual "M/
Workbench for M/TEXT - Administration and Configuration" (MWorkbench_En.pdf).
1.96 .WHILE Defining Condition Loops
The .WHILE command defines a condition loop. All the steps defined between .WHILE and the
associated .END will be executed as often as is necessary until the condition defined by .WHILE is
fulfilled.
You can exit the loop using the .BREAK command and jump to the beginning of the loop
using the .CONTINUE command.
For more information see .BREAK Exiting the Condition Loop and .CONTINUE Jumping to
the Beginning of the Condition Loop.
.WHILE|AND|OR [not] isEmpty|isNumber|isFloat|isTime|isDate([<format>]*variable)
.WHILE|AND|OR [numeric|string ](*variable)<comparison><value>
.END
The condition introduced by .WHILE can be expanded by other conditions using AND and/or OR,
whereby AND is a stronger connector than OR. These conditions have to be written one after the
other in one row. The condition has to be ended with .END.
.WHILE loops can be nested. You can use .IF to formulate conditions within a loop and, you can
use .WHILE to define loops within .IF conditions.
Parameter Explanation
[not] isEmpty *variable Checks whether or not the variable (*variable) is empty.
M/TEXT Classic Commands 6.26 160

Commands
Parameter Explanation
The variable has to be placed in brackets.
isNumber(*variable) Checks whether or not the variable (*variable) is an integer.
The variable has to be placed in brackets.
isFloat(*variable) Checks whether the variable (*variable) is an integer or a float.
The variable has to be placed in brackets.
isTime(*variable) Checks whether the variable (*variable) is a valid time in the format
HH:mm:ss or HH:mm.
The variable has to be placed in brackets.
isDate([<format>],*variable) Checks whether the variable (*variable) is a valid time in the format
given in <format>.
The variable has to be placed in brackets.
The <format> parameter is case-sensitive and has to be
placed in inverted commas if it contains blanks.
isDate('dd.MM.yyyy HH:mm:ss',*A)
For a detailed description of possible patterns see
http://download.oracle.com/javase/6/docs/api/java/text/
SimpleDateFormat.html
If the <format> parameter is omitted, the definition of the date format
in the M/TEXT configuration file will be used.
numeric(*variable) Numeric value comparison
The following rules apply in M/TEXT:
• a numeric constant value can contain the figures 0 to 9 and a
decimal point
• all other constant values are considered alphanumeric values
• Variables are always assumed to be alphanumeric values
• numeric(*xx) forces a variable to be handled as a numeric value.
Whether or not a comparison is carried out numerically or
alphanumerically is decided based on this rule:
• if at least part of the conditions are numeric in accordance with the
conditions listed above, a numerical comparison will be carried out.
• Multiple combined values will always be treated as alphanumeric.
Example:
.IF *A>*B
in this case, an alphanumeric comparison is always carried \
out,
independent of the value of the variables.
.IF numeric(*A)>*B
in this case, the comparison will be numeric
.IF *A>9
here, too, the comparison will be numeric
(the right-hand expression is a number)
.IF *A>9*B
in this case, the comparison will be alphanumeric.
M/TEXT Classic Commands 6.26 161

Commands
Parameter Explanation
.IF numeric(*A)>9*B
in this case, the comparison will be numeric
(the left-hand expression is a number)
string(*variable) string(*xx) forces an alphanumeric comparison, regardless of the
variable values.
*variable
The rules for deciding how the comparison is carried out are described
in the description of the numeric(*variable) parameter.
<value> <value> contains the relational operand as a variable or as a direct
value.
If the direct value contains blanks, it has to be placed within
inverted commas ('this is the value'). If the inverted comma
is needed as a character within the direct value, the inverted
comma has to be preceded by the backslash (\) acting as an
escape character, e.g.:'Willi\'s Sausage Kiosk'
<comparison> Possible relational operators are:
= (equal to)
>= (greater than or equal to)
> (greater than)
< (less than)
<= (less than or equal to)
<> (not equal to)
Sample Model with .WHILE
.SET *HV_ZAEHLER,1
.WHILE not isEmpty(*ANLAGE(*HV_ZAEHLER))
.IF (*HV_ZAEHLER = 1)
.PAR spacebefore=0.85cm spaceafter=0.21cm keepwithprevious=true
Attachments
.END
.PAR style=normal keepwithprevious=true
*ANLAGE(*hv_Zaehler)
.ADD *HV_ZAEHLER,1
.END
A maximum of 65,000 loop passes are possible within a model. If the number of loops
exceeds this value, the system aborts processing. The passes of nested loops are
multiplied.
For more information see .IF Defining a Logical Condition.
M/TEXT Classic Commands 6.26 162

Commands
1.96.1 .BREAK Exiting the Condition Loop
You can use the .BREAK command within a .WHILE loop to end processing the loop.
If the .IF condition is fulfilled in the following example, the loop will be exited after action 1,
actions 2 and 3 will not be executed.
.SET…
.WHILE <condition>
.IF <condition>
action 1
.BREAK
.END
action 2
action 3
.END
action 4
For more information see .WHILE Defining Condition Loops and .CONTINUE Jumping to
the Beginning of the Condition Loop.
1.96.2 .CONTINUE Jumping to the Beginning of the
Condition Loop
You can use the .CONTINUE command within a .WHILE loop to jump to the beginning of
processing the loop.
If the .IF condition is fulfilled in the following example, actions 1 and 2 will be re-executed before
actions 3 and 4 are executed.
.SET…
.WHILE <condition>
action 1
action 2
.IF <condition>
.CONTINUE
.END
action 3
action 4
.END
M/TEXT Classic Commands 6.26 163

Commands
action 5
For more information see .BREAK Exiting the Condition Loop and .WHILE Defining
Condition Loops .
1.97 .WITH Defining Alias Names for Data
Model Nodes
You can use the .WITH command to address nodes of a data model under other names. The
alias simplifies the way the names are written.
You can use the with attribute of the .USES command as an alternative to the .WITH
command.
.WITH $<dataprovider> AS $<variable>
…
.END
Parameter Explanation
$<dataprovider> Path of a node in the data model.
You have to reference this data model beforehand using .USES.
AS $<variable> Name, under which this node can be addressed within the .WITH block.
This name is valid only up to the closing .END command.
XML file extract:
<invoice>
<insured party>
<title>Mr.</title>
<given name>Willi</given name>
<surname>Wunder</surname>
<street>Sonnenallee 13</street>
<postal code>79235</postal code>
<city>Vogtsburg</city>
<bank details>
<payment method>Bank transfer</payment method>
<bic>20690500</bic>
<account number>123123123</account number>
</bank details>
</insured party>
</invoice>
All the elements after the 'invoice' node have been assigned in a 'premium statemant'
mapping.
In the model, the elements of this mapping are accessed via the alias BR.
M/TEXT Classic Commands 6.26 164

Commands
Model:
.USES Premium statement AS $BR
.DSC Define simplified alias for a node of the model:
.WITH $BR.invoice.insured party AS $VN
.DSC Access via the alias
.PAR
$VN .given name $VN .name
.PAR
$VN .postal code $VN .city
.END
The model prints the following:
Willi Wunder
79235 Vogtsburg
It is possible to work with identical variable names with nested .FOREACH and .WITH
commands. In such a case, the variable of the outer command is concealed in the scope
of the inner command.
For more information see .USES Referencing the Data Model and .FOREACH Processing
Elements of Repeat Structures in a Loop and Dataprovider Functions.
1.98 .ZON Creating a Numerically Zoned
Field
The .ZON command transfers a number to a numerically zoned format, ie it adds leading zeros
to the number. The decimal point or comma is deleted, means that decimal places are not
treated as decimal places.
.ZON *variable,*variable2,<length>
Parameter Explanation
*variable Local or global variable that will contain the numerically zoned field
(receiver field).
*variable2 Local or global variable that contains the number in its normal
representation (transmitter field); it can contain up to 15 digits.
In negative numbers, the minus sign (-) must follow the last digit.
<length> Length of the numerically zoned field. Can be up to 15 digits long.
The transmitter and receiver fields can be identical.
A minus sign in negative numbers is coded in the last position. It is vonverted to a letter
(J for 1, K for 2, L for 3, M for 4, and so on to S for 0). All other digits in the initial number
remain unchanged.
.SET *send,123,45-
.ZON *receive,*send,15
*receive=00000000001234N
For more information see .LEN Determining the Number of Characters in Variables and
.STG Isolating a Sub-String from a Variable.
M/TEXT Classic Commands 6.26 165

2. M/TEXT Procedure Commands
2.1 Introduction Procedure Commands
Procedures are M/TEXT documents with the extension .proc that contain a sequence of
procedure commands; one procedure command for each document line. Procedures are
processed by the editor.
This procedure command sequence is automatically generated by M/TEXT, as soon as the
procedure has been started by the procedure command EXEC.
Templates can be used for documents. These templates can replace one of the primary
applications of procedures, namely, to generate a document and then copy a model
document into this document.
In this chapter, some of the procedure commands are labelled as 'deprecated'. They
are still supported for compatibility reasons; however, we intend to replace these
instructions with new functions in successive releases.
You will find more information about procedures in the manual M/TEXT Classic - Text
administration.
2.1.1 Procedure Commands Syntax
In this documenatation, the procedure commands are represented according to the followin
scheme:
FIELD1 FIELD2 par1 ... parn
FIELD1 contains the name of the procedure command, FIELD2 the form in which it is entered.
Then the parameter(s) par follow(s), if applicable.
To enter a procedure command you must use the FIELD2 entry format and the parameters. If
there are several of them, you can separate them with a comma or a blank.
g #\\Common\Models\LockDocument
Localizing command procedures
The following command procedures support localization via the *.translation file; the
localization area is preceded by %Label in each case.
set cua <label> t='%Label;Default text'
set cua <label> t='<icon>,%Label;Default text'
message '%Label;Default text'
set tm '%Label;Default text''
set pm '%Label;Default text''
The name of the translation resource is, as usual, created from the name of
the procedure, the language and country code and the suffix .translation, e.g.
autoexec.editor.proc_en_GB.translation.
M/TEXT Classic Commands 6.26 166

M/TEXT Procedure Commands
Supporting system variables
In procedures, only a few system variables are supported, namely *92, *93, *97,
*98, *MT-SDATE, *MT-TIME, *MT-TIMEX, *MT-DOCUMENT, *MT-FOLDER and *MT-
LOGINNAME.
2.2 CREATE Creating a New Document
Use the procedure command CREATE to create a new document and open it.
You can also use this method to create documents using a document template or databinding
which is executed during document creation, so that metadata and technology based on
metadata can be used (e.g. done models).
CREATE C [folder] {docname|docname*|docname**|docname***}
[template=<templatename>] [datasources=<datasources>]
[parameters=<parameters>] [h]
Parameter Meaning
folder Name of the folder where the document should be created. The
parameter [folder] accepts full or relative document path:
• full: \folder\subfolder\...docname
• relative (to current folder): subfolder\...docname
Blanks in folder names are allowed, you have to use quotes
then.
docname Name of the new document.
Blanks in the document names are allowed, you have to use
quotes then.
docname* Name of the new document, to which a four-figure number will be
added. Each time you create a new document named docname* with
CREATE, the number is increased by 1.
docname** Name of the new document, to which a two-figure number is added.
docname*** Name of the new document, to which a three-figure number is added.
templatename Name of the template to be used. If the name ends with .dataBinding,
the template will be executed as a databinding, otherwise the contents
will simply be read and added to the new document.
You can also enter a path (e.g. \library\Brief\brief.dataBinding) so that
the template remains in the project selected, even if this is not the
project associated with the calling procedure.
datasources ([<datasourcename>=<filename>,[...]])
The pair, consisting of data source name and file name, are separated
by a comma and enclosed with rounded brackets. The file name may
also be enclosed with apostrophes or quotation marks.
(ds1="my file.xml",ds2="the other file.xml")
M/TEXT Classic Commands 6.26 167

M/TEXT Procedure Commands
Parameter Meaning
Notes on the file name
You can also enter a URL as the file name (e.g. (ds=ftp://
www.kwsoft.de/data.xml)).
File names with CSV extensions are treated as CSV data
sources, all other files are treated as XML data sources.
parameters ([<key>=<value>,[...]])
Key value pairs that are separated by a comma and enclosed in
rounded brackets. The value may also be enclosed with apostrophes or
quotation marks.
h The optional parameter h stands for history flag. A history flag can be
used to create documents from versions in the version control system.
2.3 DELETE Deleting a Document
Use the procedure command DELETE to delete a document physically from database.
DELETE Pf4 D [folder] docname
PF4 D *
Parameter Meaning
folder Name of the folder where the document is stored. The parameter
[folder] accepts full or relative document path:
• full: \folder\subfolder\...docname
• relative (to current folder): subfolder\...docname
Blanks in folder names are allowed, you have to use quotes
then.
docname Name of the document to be deleted.
* Deletes the document currently displayed.
PF4 To execute this command, give <F4> instead of <Enter>. If you do give
<Enter>, M/TEXT will ask you to confirm by pressing <F4>
You must enter the correct password to delete password-protected documents (see
PASSWORD Confirming a Document Password ).
2.4 DISPLAY Displaying a Document
The procedure command DISPLAY brings a document up on the screen in read-only mode.
DISPLAY Y [folder] docname
M/TEXT Classic Commands 6.26 168

M/TEXT Procedure Commands
Parameter Meaning
folder Name of the folder where the document is stored. The parameter
[folder] accepts full or relative document path:
• full: \folder\subfolder\...docname
• relative (to current folder): subfolder\...docname
Blanks in folder names are allowed, you have to use quotes
then.
docname Name of the document to be displayed
2.5 EDIT Editing a Document
The procedure command EDIT displays a document in edit mode, means you can modify the
document.
EDIT E
E [folder] docname
E *
Parameter Meaning
without parameter EDIT switches from the preview mode back to edit mode.
folder Name of the folder where the document is stored. The parameter
[folder] accepts full or relative document path:
• full: \folder\subfolder\...docname
• relative (to current folder): subfolder\...docname
Blanks in folder names are allowed, you have to use quotes
then.
docname Name of the document you want to edit.
* Switching form display mode to edit mode
Attempting to edit a document not contained within the current folder will result in an
error message.
2.6 EXEC Executing a Procedure
Use the procedure command EXEC to execute a procedure..
EXEC EXEC proc
EXEC proc p1 p2 …
Parameter Meaning
proc name of the procedure to be executed (=document name).
M/TEXT Classic Commands 6.26 169

M/TEXT Procedure Commands
Parameter Meaning
Procedures can be called with or without extension. Nevertheless, if
you use the localCacheMode=memoryUpdateAutomatically the
extension of the calling procedure has to be indicated.
p1 – pn Transferred parameters p1, pn ... are available within the procedures via the
variables * 01 to *nn.
In procedures the following system variables are available: variables
*91 - *99 and *MT-SDATE, *MT-TIME, *MT-TIMEX, *MT-DOCUMENT,
*MT-FOLDER, *MT-LOGINNAME.
If a parameter pn is * (asterisk), then it will be replaced in the procedure by the name of the
currently displayed document; this is similar to the use of d * to delete the current document.
Functions requiring explicit confirmation with the <F4> key, such as deleting or overwriting
documents can get this function if the command line contains the character string pf4.
2.7 EXPLAIN Displaying Model Dialogs
The procedure command EXPLAIN opens all the model dialogs in the current document, one
after the other.
EXPLAIN E
In edit mode you can modify the model insertions or check and maybe alter the old insertions. If
you are in display mode you can only view the model insertions, not change them.
With <Enter> you save changes you have made in the model dialog, you leave the dialog and
open the next dialog. If you want to end sequential scrolling through the model dialogs, press
<F4> key instead. Be aware that the changes you have done in the last model dialog are not
saves.
Tip: The <PageUp> key can be used for sequential backward scrolling through the
model dialogs.
The procedure command EXPLAIN can be ended via the .EOJ XPL command in a
model. Subsequent model dialogs will then not be opened (see: .EOJ Ending Processing
).
2.8 EXPORT Exporting a Document
The procedure command EXPORT copies the displayed as a text file to the file system.
The file is stored in the code page, which is defined by the MTextEncoding entry in the
[MTextClient|LocalMText] section of the M/TEXT configuration file.
EXPORT X d:[\path\]file.ext [pages=<page selector>]
Parameter Meaning
d:[\path\]file.ext Directory where the file is stored and file name. The document is
stored as a text file.
M/TEXT Classic Commands 6.26 170

M/TEXT Procedure Commands
Parameter Meaning
Without the \path entry the document is stored as a text file in
the directory which is defined by the Work entry of the M/TEXT
configuration file.
open true|false
Opens the exported file with the destination used for the export, e.g. to
display the print output directly on the screen or to call the procedure
in a "Done" model
destination <destination name>
Possibility to use several differently configured PDF export destinations
like e.g. PDF, PDF UA
[pages=<page selector>] You can use the optional parameter pages= to export only selected
document pages.
The string value is a comma separated list of page ranges or individual
page numbers. An asterisk at the end of a page range stands for 'all
following pages'.
Using 2,4-6,8-* exports page 2, pages 4, 5 and 6 as well as
page 8 and any following pages.
For more information see IMPORT Importing a Document.
2.9 FIND Finding/Displaying a Character
String
The procedure command FIND looks for a specific character string as a search criterion in a
document and marks the result.
FIND F
F <search criterion>
F <I>'bookmark name'<L>
Parameter Meaning
Without parameter Search for the next occurrence of the previously defined character
string.
Search criterion Character string to be found and displayed.
<I>'bookmark name'<L> A bookmark is searched for.
2.10 GET Copying an existing Document into
another One
The procedure command GET copies a document, which has to be activated, or a model from the
referenced project into another document.
M/TEXT Classic Commands 6.26 171

M/TEXT Procedure Commands
GET G [project]docname
Parameter Meaning
project Name of the project Name des project, from which models or activated
documents are to be retrieved. The name of the project can be given in
the following way:
\library\project
\\project
With the GET command it is possible to get resources – but
not the content of document instances.
• Blanks in project names are allowed, you have to use
quotes then.
• This parameter can alternatively be defined by the
procedure command FROM .
docname Name of the document to be copied in its entirety into the current
document.
All documents contain a reference to the project on which they are based. This
reference is not visible and is stored in the first line of the document by the .BASE
projectname command. When you copy a document into the opened document, the
reference to the project, on which the getted document is based, will be set.
For more information see .BASE Referring to a Project.
2.11 IMPORT Importing a Document
Use the procedure command IMPORT to import a text file as a document.
IMPORT I docname[*] [d:\path\]file.ext
IMPORT cannot be executed if a document already exists under the same name. You can
overwrite it by pressing <F4> instead of <Enter>.
Parameter Meaning
docname Name of the document after being imported.
docname* Name of the document with a serial number nnnn assigned by the
system.
[d:\path\]file.ext Directory where the file, which should be imported, is stored and file
name.
Without the \path entry the document is searched in the directory
which is defined by the Work entry of the M/TEXT configuration file.
For more information see EXPORT Exporting a Document.
M/TEXT Classic Commands 6.26 172

M/TEXT Procedure Commands
2.12 JUMP Changing to Folder
Use the procedure command JUMP to change to another folder.
| JUMP      | J folder                            |     |
| --------- | ----------------------------------- | --- |
| Parameter | Meaning                             |     |
| folder    | folder to which you wish to change: |     |
\folder\subfolder\....
Blanks in folder names and paths are allowed, you have
to use double or single quotes then (e.g. \'Folder
A'\'Subfolder', \"Folder"\"Subfolder A", "\Folder
A\Subfolder").
If the department does not yet exist, M/TEXT branches off to that folder, but does not actually set
it up until you create a document there.
When you change to a different folder, any previous FROM and TO commands are
cancelled. If you need the head commands again you have to repeat them
If no explicit document name is given with the JUMP command the Save as dialog
is opened in the editor and the JUMP command within the procedure is ignored or
rather executed afterwards. As a consequence in the folder list the subfolder folder is
activated/selected from the root folder and not from the current folder, for example.
2.13 LIB Displaying Directories
Use the head command LIB to display a directory of folders or documents.
| LIB | L   |     |
| --- | --- | --- |
L DIR folder
You can use context menus to print, delete etc. documents from a directory.
| Parameter | Meaning |     |
| --------- | ------- | --- |
without parameter Displays the directory of all documents in the current folder.
| DIR | Displays all folders. |     |
| --- | --------------------- | --- |
You can jump to any department for which you are at least authorized
to read.
DIR folder Name of the folder where the alphabetical directory of folders will
begin.
Blanks in folder names are allowed, you have to use quotes
then.
| M/TEXT Classic Commands 6.26 |     | 173 |
| ---------------------------- | --- | --- |

M/TEXT Procedure Commands
2.14 MESSAGE Generating a Message in a
Procedure
Use the procedure commando MESSAGE to generate a message at the end of a procedure. For
example, the user can be informed that the procedure has come to an end.
MESSAGE MESSAGE text
Parameter Meaning
text Content of the message to be generated
2.15 OFF Ending an M/TEXT Session (Signing
Off)
Enter the procedure command OFF to exit M/TEXT. You can enter OFF at any time and in doing
so you completely leave the M/TEXT system.
OFF O
OFF should be the last command that you enter. OFF works like QUIT.
2.16 PASSWORD Confirming a Document
Password
M/TEXT's flexible data protection system allows you to protect individual documents. To protect a
document, use the command PASSWORD in that document to assign it a password.
Use the procedure command PASSWORD to enter the document password which was set in the
user interface (FILE/PROPERTIES).
PASSWORD W mpassw
Parameter Meaning
mpassw Document password which is to be confirmed.
2.17 PGM JAVA Opening Customer Specific
Java Classes
You can use this procedure command to open customer specific Java classes from M/TEXT
Procedures. In this way, customer specific Java code can be added to all positions from which
procedures are configured.
M/TEXT Classic Commands 6.26 174

M/TEXT Procedure Commands
PGM java PGM JAVA <class name> <parameter>
Parameter Explanation
<class name> Fully qualified name of a Java class to be called. The Java class must
implement the Interface IProcedureScript.
<program> Name of a program that can be called (Exe, Batch, and so on), with
path if necessary.
<parameter> As many additional parameters as desired, separated by a space, are
transferred to the Java class's calledexecute() method or to the
called program as a command line parameter.
You will find more information in the manual "M/TEXT Interfaces", Chapter "Calling up
Java Classes" (MTextEditor_En.pdf).
2.18 PRINT Formatting and Printing a
Document
The procedure command PRINT offers various possibilities for formatting and printing
documents.
PRINT P
P destination
Parameter Meaning
without parameter The document is displayed in preview mode.
The M/TEXT configuration file entry <destination name=“preview“> is
interpreted.
Printer(s) The document is printed via destination, which has to be defined in the
M/TEXT configuration file with <destination name=name>.
With the print command it is possible to address several destinations.
The first destination has to produce mfd output. The single
destinations have to be comma separated.
p win,oms
2.19 QUIT Ending an M/TEXT Session
(Signing Off)
Enter the procedure command QUIT without parameter at any time to completely leave the
M/TEXT system.
QUIT Q
QUIT should be the last command that you enter. QUIT works like OFF.
M/TEXT Classic Commands 6.26 175

M/TEXT Procedure Commands
2.20 SAVE Copying or Saving a Document
The procedure command SAVE copies the current document under a new name into the current
folder or into the folder specified in a previous TO command.
SAVE S {docname|*|docname*|docname**|docname***}
Parameter Meaning
docname Name for the copy.
* The document is saved under the same name.
docname* Name for the copy along with a 4-digit number that will be increased
by 1 each time a new docname* document is created.
docname** Name for the copy plus a 2-digit number.
docname*** Name for the copy plus a 3-digit number.
M/TEXT will inform you if there is already a document with the name you are trying to use for the
copy. Press <F4> to overwrite the existing document with the copy.
If no explicit document name is given the editor opens the Save as dialog. In this case
the folder subfolder is selected from the highest level and not from the current folder for
example.
Concerning the document names consider the following:
• Blanks terminate a document name.
• In procedures data model nodes and metadata references in document names are
not processed.
• When using variables the usual rules have to be considered: An underscore is
supported in variable names, a minus character is supported in MT variables. For
more information see Section 7.2.2, “Global Variables”.
2.21 SET Setting Parameters for Processing
Use the procedure command SET to make various temporary settings which will remain in effect
until you either enter a new SET command or end the M/TEXT session.
If these settings are to be automatically valid, then enter them in the start procedure.
SET SET CUA <parameter>
PF
ONERROR <#error-handling model>
V <data>
E <data>
PM <text>
TM <text>
api key 'value'
M/TEXT Classic Commands 6.26 176

M/TEXT Procedure Commands
Parameter Meaning
CUA <parameter> Menu bar definitions
For more information see the manual "M/TEXT Classic - Text
administration".
PF SET PF assigns functions to function keys.
Function keys can be assigned several functions. In this case, the
functions should be given separated by a comma, and should be
processed from left to right.
Functions that require a parameter can only be assigned if a
default parameter is lodged in the SET PF command.
Actions for the various work sections should be declared in the
following way:
• EditorAction.<
action name
>
for actions in the editor
• PreviewAction.<
action name
>
for actions in the preview
• DocumentListAction.<
action name
>
for actions in the list of documents
• Action.<
action name
>
for actions in the list of documents, the editor and the preview. (If an
action is not available in a dialog the command will be ignored.)
There are a number of default settings that can be overwritten:
• PF1 Action.HelpWindow
• PF2 Action.ToggleFormFocus
• PF3 Action.SearchAgain
• PF5 Action.Refresh
ONERROR <#error-handling Use the ONERROR parameter to call up a module that, when a
model> formatting error occurs, will automatically be inserted in the document
at the position at which the error has occurred.
The system variables provided by M/TEXT can be accessed in this error-
handling model. These variables help to locate and classify the errors.
You can also use the .ERR command to call up the error-
handling model in another model.
V <data> The system variable *90 is supplied with data. Whatever values the
*90 variables subsequently contain will only remain in the document
until the next PRINT procedure command is entered. The *90 variable
contents are deleted if you change to another document.
M/TEXT Classic Commands 6.26 177

M/TEXT Procedure Commands
Parameter Meaning
SET V data can be used to control print editing without first having to
alter a locked document.
E <data> The global variable *90 is supplied with data and is then available to
the procedure command E in the model dialog.
Contrary to SET V, here the content of the variables are already
displayed in the dialog and not only when printing. The *90 variable
contents are contained in the document until you change to another
document. In that case, they will be deleted.
PM <text> The command generates the output of a permanent message that will
be shown in the task bar.
TM <text> The command generates - like the MESSAGE command - the output of
a temporary message that will be shown in the task bar.
For more information see MESSAGE Generating a Message in
a Procedure.
api key 'value' Use the procedure command SET api key value to transfer a key-value
pair via API as soon as a job has ended in the editor and/or in the page
view.
You will find more information under
ClientJob#showDocumentPreview(),
ClientJob#explainDocument() and
ClientJob#showDocumentPreview in the javadoc, e.g. on
kwconnect.
Please note that apostrophes have to be used for values with
blanks.
2.22 SIGN Signing a Document
With the procedure command SIGN you can sign a document in a way that it behaves as in read-
only mode: display, printout and export are possible, but changes are not.
SIGN SIGN {L|R|A} [upassw]
With the signature you can define the position (either 'left' (L) or 'right' (R)) or 'accept' (A) the
document. Depending on the choice available, a model line, which contains the label for the right
and/or left signature or 'accepted', is placed in the code. Following this, the document is closed
to any further changes. Only the insertion of further signatures as well as the deletion of the
signature(s) or the accepted flag are possible.
Parameter Meaning
L Left signature.
In the editor via the menu option FILE/SIGN…or via the properties.
R Right signature.
In the editor via the menu option FILE/SIGN…or via the properties.
A Accept the document.
In the editor via the menu option FILE/SIGN…or via the properties.
upassw Your valid user password for M/TEXT. Via the MTEXT configuration file,
you can stipulate whether or not it is necessary to enter the password:
M/TEXT Classic Commands 6.26 178

M/TEXT Procedure Commands
Parameter Meaning
<sign-password-checked>true|false</sign-password-checked>)
On entering the procedure command SIGN, M/TEXT inserts into the beginning of the document
one model line per signature with the #SGN model. This makes it clear who (user name M/TEXT)
accepted (A) or signed when (date and time) left (L) or right (R).
Use the UNSIGN procedure command to remove the signatures from the document
(see Section 2.24, “UNSIGN Removing Signatures from a Document”). You can also
use the SIGNATURES tab of the PROPERTIES dialog in the M/TEXT Editor to remove all
defined signatures.
The model #SGNEND, if it exists, will run through to the end of every document when
formatting. Thus you can check during print preparation whether the necessary signatures have
been added. Via #SGNEND it might also be possible to add the name of the signatory to the
printout or to define removing a watermark from the document when the document has been
accepted and is ready to be printed.
2.23 TO Specifying a Target Folder
The procedure command TO specifies a folder to which a document is to be stored with the
procedure command SAVE.
The folder always is a subfolder of the current folder. To save a document under a
different home folder the JUMP instruction has to be used.
TO TO folder
Parameter Meaning
folder Name of the folder, where the documents are to be stored:
\folder\subfolder\....
Blanks in folder names and paths are allowed, you have to use
double or single quotes then (e.g. \'Folder A'\'Subfolder',
\"Folder"\"Subfolder A", "\Folder A\Subfolder").
If no explicit document name is given with the TO command the Save as dialog
is opened in the editor and the TO command within the procedure is ignored or
rather executed afterwards. As a consequence in the folder list the subfolder folder is
activated/selected from the root folder and not from the current folder, for example.
2.24 UNSIGN Removing Signatures from a
Document
With the setting of signatures via the SIGN procedure command, it is possible to lock certain
editing functions in the document (read-only mode) (see Section 2.22, “SIGN Signing a
Document”).
Use the procedure command UNSIGN to remove the signatures from the document and to
release all document functions again.
M/TEXT Classic Commands 6.26 179

M/TEXT Procedure Commands
UNSIGN
The command has no parameters.
You can also use the SIGNATURES tab of the PROPERTIES dialog in the M/TEXT Editor to
remove all defined signatures.
2.25 UPIP Closing a Document
The procedure command UPIP closes a document, eg. after the procedure command SAVE.
UPIP U [folder] docname
Parameter Meaning
folder Name of the folder where the document is stored. The parameter [folder]
accepts full or relative document path:
• full: \folder\subfolder\...docname
• relative (to current folder): subfolder\...docname
Blanks in folder names are allowed, you have to use quotes then.
docname If you don't know the name of the document you want to close, you
can use the following command: u *MT-FOLDER\*MT-DOCUMENT.
M/TEXT Classic Commands 6.26 180

3. Controlling M/OMS via M/TEXT
Commands
The .OCL MSPLIT command transmits control information to M/OMS. It must be entered in
M/TEXT models, but is not interpreted by M/TEXT itself. The splitter module that is then started
works through these .OCL MSPLIT commands and divides the document into split-files according
to the start and end labels.
When using M/TEXT TONIC, the transfer to M/OMS works in a different way. Therefore,
the .OCL commands only apply in the case of M/TEXT Classic. (For more information
on OMS control in M/TEXT TONIC, please refer to the manual "M/TEXT TONIC - Text
administration").
3.1 General Rules for the .OCL MSPLIT
Command
.OCL commands always work from, and up to the page on which they are positioned. Only entire
pages therefore are processed.
• The document pages for which the various commands are valid are determined by the
ON|OFF parameters:
• Predefinitions are activated with ON,
• with OFF they are switched off,
• if ON and OFF appear on the same page, then the commands are valid for exactly this page.
• There has to be at least one .OCL MSPLIT command in the document so that the subsequent
splitter module process can assume the job.
3.2 Determining Jobs
.OCL MSPLIT <target medium> {ORIG|COPY} nnnnn [job alias]
{ON|OFF|DEFINE|CLOSE}
A document must contain one or more split targets to be processed in M/OMS. A split target
consists of one or more document pages. Split targets may overlap, i.e. they may contain the
same page and can be turned on and off.
Each split target must be unique within a document. The parameters targetmedium, ORIG or
COPY, and nnnnn, which are transferred with the command .OCL MSPLIT, serve as filters for
identifying the tasks.
The stack definition only decides how the split targets will be processed within the stack.
Labeling the target medium serves only readability and maintenance.
M/TEXT Classic Commands 6.26 181

Controlling M/OMS via M/TEXT Commands
Parameter Meaning
<target medium> Specifies the output medium in M/OMS.
Predefined output media are:
PRINT|FAX|ARCHIV|MAIL
You can define your own output media or you can change the names
of the predefined output media.
ORIG|COPY Identifies the original and copy
If only one copy is required, the ORIG and COPY parameters can be applied in
this original sense
nnnnn Other filters for stack formation can be included via the numerical nnnnn
parameter because in complex structures the ORIG and COPY parameters are
inadequate.
<job alias> The job-alias parameter is optional and serves to group together several target
medium, or is the exact identification of a single target medium.
The job-alias makes it possible for the .OCL MSPLIT commands to apply to each
other in that, for example, virtual jobs or duplicates of jobs are "attached" or
text replacement is effectuated.
For more information see Allocating a Virtual Job and Duplicates.
ON|OFF|DEFINE|CLOSE ON: indicates that this .OCL MSPLIT command applies to this page and all
subsequent pages.
OFF: indicates that this .OCL MSPLIT command applies to this page but not the
subsequent pages. The split target is closed but can be opened again.
CLOSE: indicates that this .OCL MSPLIT command applies to this page but not
the subsequent pages. The split target is closed and cannot be opened again.
No more pages can be added.
CLOSE releases resources.
If ON and OFF|CLOSE appear on the same page, then the corresponding
command applies to exactly this page.
DEFINE labels a process job as available for later allocation of a virtual process
job.
For more information see Virtual Jobs.
The following command labels the beginning of a part-job:
.OCL MSPLIT <target medium> ORIG|COPY nnnnn [alias] ON
The following command labels the end of a part-job:
.OCL MSPLIT <target medium> ORIG|COPY nnnnn {OFF|CLOSE}
The alias parameter is dropped with the final bracket of a split job.
All jobs that are switched on up to this point are closed with the following command:
.OCL MSPLIT OFF
M/TEXT Classic Commands 6.26 182

Controlling M/OMS via M/TEXT Commands
Part-jobs can overlap. The pages of a part-job are accepted in the order in which they occur in
the processing job.
If a single page is to be accepted, then the page has to contain both .OCL MSPLIT commands.
3.3 Synchronous Splitting
Synchronous splitting means that the client waits for the splitting of each document to end. This
can be slower for the client but errors during splitting will be reported immediately to the client.
.OCL MSPLIT SPLIT_SYNC
This function can be switched on also via the new attribute SYNCHRONOUS SPLITTING
in the moms.conf.xml configuration file, if splitting is supposed to be synchronous in
general.
3.4 Mark documents as confidential
The document is confidential and cannot be displayed in the M/OMS administration interface
M/OMS Cockpit. It is not possible to download the resources.
.OCL MSPLIT CONFIDENTIAL
3.5 Virtual Jobs
Virtual processing jobs facilitate the “intermediate storage” of data and allow you to determine
the processing job to which this data should be allocated after processing has begun.
A processing job has to be defined beforehand.
You create an insurance policy consisting of a letter to the agents, the policy and several
enclosures. The letter to the agents should only be created if a certain type of policy is
involved. If the letter to the agents has to be output, it should be printed first, i.e. before
the policy.
The decision whether or not the letter to the agents is required can, however, only be
made when the policy is generated. Before beginning the letter to the agents therefore,
3 commands are required:
Define the PRINT target with the DEFINE parameter.
.OCL MSPLIT PRINT ORIG 01 <job_Alias> DEFINE
Open the virtual job:
.OCL MSPLIT VIRTUAL <alias_virtual_job> ON
Close the virtual job:
.OCL MSPLIT VIRTUAL <alias_virtual_job> OFF
M/TEXT Classic Commands 6.26 183

Controlling M/OMS via M/TEXT Commands
This portion of text will be thus be buffered. It will not necessarily be output and can
therefore be labeled a “virtual” job.
Now that it is clear whether or not the letter to the agents has to be output, and before
the policy is printed out allocate the virtual job (ie with the letter to the agents) to the
real job with the PRINT target medium:
.OCL MSPLIT ADD <alias_virtual_job> <job_alias>
Enter the following in the document to output the policy:
.OCL MSPLIT PRINT ORIG 01 <job_alias> ON
3.5.1 Opening and Closing Virtual Jobs
A virtual job is opened and closed with the keywords ON and OFF respectively. As with real jobs,
a virtual job can be nested as you like.
.OCL MSPLIT VIRTUAL <alias_virtual_job> ON|OFF
<alias_virtual_job> is a unique name via which this job will be accessed in the ensuing process.
3.5.2 Allocating a Virtual Job
Allocate a virtual processing job to a real processing job with the ADD command.
.OCL MSPLIT ADD <alias_virtual_job> <alias_real_job>
The alias names <alias_virtual_job> and <alias_real_job> identify the source and target jobs
respectively.
Once the page with the ADD command has been worked through, the following will occur:
The virtual job will be attached to the real job(s) to which it has been allocated by the ADD
command.
The parameters defined for the virtual job will be conveyed to the real job(s). Existing parameters
might be overwritten in the process (see Supplying Parameters with Values ).
Once the virtual job has been allocated, it will be set at OFF and its pages and parameters
deleted.
Virtual jobs that have not been allocated to a real job are deleted at the end of the document.
3.5.3 Defining Jobs
A virtual job can only be allocated to a "real" job if the "real" job has been defined beforehand.
The "real" job has to be either opened by the ON parameter or explicitly labeled by the DEFINE
parameter.
.OCL MSPLIT <target medium> ORIG|COPY nnnnn [alias] ON|DEFINE
The DEFINE parameter labels this job as available for later allocation of a virtual job.
M/TEXT Classic Commands 6.26 184

Controlling M/OMS via M/TEXT Commands
For more information see Determining Jobs.
If no pages are allocated to this job there is no output.
3.5.4 Rules for Implementing .OCL MSPLIT VIRTUAL
• Pages of the virtual job come before duplicates of the original job.
• The virtual ON job can occur after the original OFF job, and between the original ON and OFF
jobs.
• With ADD, all the pages that were not added by the previous ADD will be added to the original
job, including their duplicates.
• With two ADDs for two different virtual targets, the pages of the first and then the pages of the
second will be added to the original target.
• Pages of virtual targets are attached in accordance with the print mode of the last page of the
original target and with the print mode of the first page of the virtual target. This means that
they can already begin on the reverse side of the last sheet of the original target.
• Rendering pages in a different order from the control job (see chapter "Rendering pages in a
different order from the control job" in the manual 'Configuring and Administrating of M/OMS'.
3.6 Duplicates
.OCL MSPLIT DUP dup_alias {job_alias|ALL} [COUNT = n] {ON|OFF}
The duplicate command enables duplicates to be made within a part-job. The duplicates remain
part of the part-job.
Duplicate commands can be applied to all part-jobs or to individual part-jobs. Like part-jobs,
duplicates can be nested and switched on and off via ON|OFF commands.
Duplicates are attached to the end of the part-job concerned.
Parameter Meaning
dup_alias The dup_alias parameter has to be a unique alias name and serves as the exact
identification of a single duplicate
job_alias The job_alias parameter has to be an existing alias name for a single part-job.
ALL With ALL, the duplicate will be attached to all the part-jobs existing at the time.
The ON|OFF state of the part-job will be taken into account page by page.
COUNT The COUNT parameter is optional and indicates the number of duplicates (n) to
be created
n has to be greater than 0. If the COUNT parameter is not defined, then n will
be set at the default value 1.
There must be a blank before and after the equals sign (=).
ON|OFF ON: The duplicate is switched on.
M/TEXT Classic Commands 6.26 185

Controlling M/OMS via M/TEXT Commands
Parameter Meaning
OFF: The duplicate is switched off. The command still applies to the actual page
but not to the following pages.
.OCL MSPLIT DUP [dup-alias] OFF
When ON and OFF occur on the same page, the command applies to precisely
this page.
The pages of a duplicate are accepted in the order in which they occur in the processing job. The
individual duplicates of a part-job are attached to the end of a part-job in the order in which they
occur.
If a duplicate is to be attached to an original, the original must first be designated an
alias name.
.OCL MSPLIT PRINT ORIG 01 POLORIG ...
The .OCL MSPLIT DUP command will be applied to this alias of the original:
.OCL MSPLIT DUP POLORIGDUP POLORIG...
In addition to this identifier alias, the .OCL MSPLIT DUP command has another alias entry of its
own. This in turn enables another .OCL MSPLIT command (eg. REPL) to be applied to the DUP
command.
3.6.1 Rules for Implementing.OCL MSPLIT DUP
• With ADD, duplicates of virtual jobs will be output after the pages of the virtual targets but
before the duplicates of the original job.
• DUP can be switched to ON again after having been switched OFF, the pages in between will
not be duplicated.
• DUP only duplicates pages of jobs that have been set before DUP ON (DEFINE is not enough).
• With other ADDs, duplicates for virtual jobs will be output.
• Pages, which occur between a (virtual) OFF job and another ON job, will not be duplicated.
• DUP OFF between OFF and ON jobs will be considered.
• DUP OFF occurring on the same page as an OFF job will be considered, regardless of whether
it occurs before or after the OFF job.
• Duplicates will be attached only after the last OFF job.
• DUP ON between OFF and ON jobs will not be considered.
• Duplicates are attached in accordance with the print mode of the last page of the original
target and with the print mode of the first page of the virtual target. This means that they can
already begin on the reverse side of the last sheet of the original target.
M/TEXT Classic Commands 6.26 186

Controlling M/OMS via M/TEXT Commands
3.7 Supplying Parameters with Values
.OCL MSPLIT PARA {alias|ALL|OPENED} <customer parameter>=value
Parameters have an important control function in M/OMS, e.g. they are used as selection and
sorting criteria in the stack definition.
All parameters have to be defined in M/OMS. Some parameters are predefined in the system.
You can add as many parameters as you wish. If, for example, you wish your output to be sorted
on postal codes, you have to define the postalcode parameter in M/OMS and then supply this
parameter with a value in the M/TEXT document by way of the following command.
Essentially, parameters can apply to:
• individual jobs,
• a group of jobs or
• all jobs.
An empty value can be assigned to STRING parameters. Since version 4.1.0.104 empty
values can also be assigned to a not-STRING-type, but note the following: If you assign
an empty value to a not-STRING-type, the value NULL is stored in the database. With
this a defined default value is overwritten and also the split process would be marked as
invalid in case the 'NOT NULL' option would have been defined.
The parameters can be distributed arbitrarily since they are addressed via the
{alias|ALL|OPENED} parameter.
Parameter Meaning
alias The value allocated to the parameter refers to the job/split target
identified by alias.
ALL The value allocated to the parameter refers to all jobs/split targets.
OPENED The value allocated to the parameter refers to all open jobs/split
targets.
In order for parameters to be transferred to M/OMS with the specified .OCL MSPLIT
PARA command, they have to be defined in the M/OMS database.
3.7.1 Rules for Implementing .OCL MSPLIT PARA
• Parameters for closed split targets (target CLOSE or OFF) can only be applied by the .ocl
msplit para all command.
• Per default parameters can be defined for open split targets only. If you also want to have the
possibility to define parameters for closed split targets you can switch on this behavior by the
AllowParameterSettingOutsideSplittarget entry in the SERIE_M.INI configuration file.
• Explicit parameters affect a page, even if the split target on the same page is closed (target
OFF).
• Parameters that are set for all targets can be overwritten by target-specific parameters. Target-
specific parameters cannot, however, be overwritten by parameters set for all targets.
• If no value or just a blank is given in the .OCL MSPLIT PARA ... <parameter name> instruction,
for indexed parameters the value NULL is set to MOMS_SPLIT_DOC table (analog to M/OMS 4).
M/TEXT Classic Commands 6.26 187

Controlling M/OMS via M/TEXT Commands
3.7.2 Parameters (Optional) Instituted in M/OMS
The following parameters already instituted in M/OMS are at your disposal:
Parameter Meaning
KW_RENDERER_DESTINATION The output format is defined by M/OMS configuration parameter
DESTINATION in the stack definition.
You can create a different output format per split target by
defining a different destination name per split target via the
KW_RENDERER_DESTINATION document parameter.
The KW_RENDERER_DESTINATION parameter in the document
overwrites the DESTINATION entry within the M/OMS configuration. It
is forwarded to the defined extension.
If you define a destination in the stack definition that
is not defined in the M/TEXT configuration file, an error
occurs before processing the first document and the stack
runs into error status. If you define a destination for a
single document that is not defined in the M/TEXT printer
table, the stack does not run runs into error status. Even
the document is not set to error status. So, if you define
the KW_RENDERER_DESTINATION parameter within a
document you have to take care that this parameter is
handled "correctly" by the extension.
SHEETCOUNT Number of sheets (not pages)
If this parameter is not set explicitly it will receive its value from
M/OMS.
.OCL MSPLIT PARA ALL FORM=POLICE
3.7.3 Customer Parameters
If for example you wish to sort your output on postal codes, define the customer parameter
zipcode in M/OMS and insert the following command in the M/TEXT documents:
.OCL MSPLIT PARA ALL ZIPCODE=*05
The ZIPCODE parameter will be allocated the M/TEXT model variable (here *05), which holds the
postal code.
3.8 The Replace Function
.OCL MSPLIT REPL repl_alias {alias|ALL}[OPT=OVW|INS|EQU],
[ALL|ORIG|DUP]{ON|OFF|PAGE}old text=new text
or
...old text=[PAR|VAL](new text)
The replace command enables text to be replaced within a part-job or a duplicate. Text created
by .GRF .TXL commands can also be replaced, as can image URLs entered in .IMAGE or .GRF
commands.
M/TEXT Classic Commands 6.26 188

Controlling M/OMS via M/TEXT Commands
Replace commands can be applied to all part-jobs/duplicates or to individual part-jobs/
duplicates.
The replace command can be called several times within a document with the same
alias with an alterable combination "old text" / "new text". This allows you to produce
different texts on each side of the document.
Parameter Meaning
repl_alias The identifyer repl_alias has to be a unique alias name and serves
as the exact identification of this replace function
alias The identifier alias as to be an existing alias name for a part-job
or a duplicate.
ALL With ALL, the replace function will be executed in all the part-
jobs and duplicates existing at the time. The ON|OFF state will be
taken into consideration page by page.
old text Identifies the character string to be replaced.
new text Identifies the character string that will replace the old text. This
can be:
• arbitrary text
• VAL(new text) the text will be inserted within the brackets
• PAR(M/OMS parameter) the value of the specified M/OMS
parameter will be inserted.
OPT=OVW|INS|EQU The old text and new text parameters can be of varying lengths.
In this case, various rules as to how the text should be replaced
are provided via the OPT= parameter.
If no option is given explicitly, default will be OPT=OVW.
All three variants work in the same way - they replace
a string in an already formatted document (s. example
below the table).
OVW default.
text_old > text_new: The new text overwrites the old text
and the remaining old text characters are overwritten
with blanks.
text_old < text_new: The new text overwrites the old text
and beyond into subsequent text parts. If the old text is
at the end of a line, the new text is cut at the length of
the old text and the line is not enlarged.
INS The new text overwrites the old text. Any subsequent
text will be shifted back or forwards accordingly.
If the string to be replaced is formatted in
a different way than the following text the
following text will not be shifted.
EQU The length of the new text must not exceed that of the
old text, i.e.:
text_old < text_new: The new text will be restricted to the
length of the old text,
text_old > text_new: The remaining old text will be filled
with blanks.
ALL|ORIG|DUP A further option can be entered after a comma.
M/TEXT Classic Commands 6.26 189

Controlling M/OMS via M/TEXT Commands
Parameter Meaning
This option determines whether with replace commands that
apply to all or individual part-jobs, text replacement should
occur everywhere, only in the part-jobs themselves or only in the
duplicates.
ALL Replacement occurs in part-jobs and duplicates.
ORIG Replacement occurs in the part-jobs themselves but not
in their duplicates.
DUP Replacement occurs only in the duplicates.
OFF Replacement is switched off (OFF), switched on (ON) or switched
on only for the actual page (PAGE). If replacement is switched off,
ON text replacement will still occur on the actual page but not the
following page.
PAGE
.OCL MSPLIT REPL {repl_alias} {OFF|ON|PAGE}
The parameter OPT offers several different rules how the text replacement should work
exactly. The following example illustrates the effects of the various options:
M/TEXT example document:
Dies ist Seite 1 im Splitziel des Dokumentes
.DSC Öffnen des Splitziels PRINT ORIG 1:
.OCL MSPLIT PRINT ORIG 01 P01 ON
.DSC Öffnen des Splitziels PRINT ORIG 2:
.OCL MSPLIT PRINT ORIG 02 P02 ON
.DSC Öffnen des Splitziels PRINT ORIG 3:
.OCL MSPLIT PRINT ORIG 03 P03 ON
.DSC Öffnen des Splitziels PRINT ORIG 4:
.OCL MSPLI T PRINT ORIG 04 P04 ON
.OCL MSPLIT REPL R01 P02 OPT=OVW ON Splitziel 1=2 des Textes
.OCL MSPLIT REPL R02 P03 OPT=INS ON Splitziel 1=3 des Textes
.OCL MSPLIT REPL R03 P04 OPT=EQU ON Splitziel 1=4 des Textes
As result 4 documents with following text are generated:
Splitziel 1 = Originaltext:
Dies ist Seite 1 im Splitziel 1 des Dokumentes
Splitziel 2 = OVW ON Splitziel 1=Splitziel 2 des Textes:
Dies ist Seite 1 im Splitziel 2 des Textesntes
Splitziel 3 = INS ON Splitziel 1=Splitziel 3 des Textes:
Dies ist Seite 1 im Splitziel 3 des Textes des Dokumentes
Splitziel 4 = EQU ON Splitziel 1=Splitziel 4 des Textes:
Dies ist Seite 1 im Splitziel 4 des Dokumentes
Always remember that with text replacements, M/OMS cannot perform any formatting
functions at this point with proportional fonts the new text parts can alter the text
display considerably.
3.8.1 Rules for Implementing .OCL MSPLIT REPL
• A Replace command only works if it is defined after the first target ON.
• A Replace command for duplicates only works if it is defined after the first DUP ON.
• A Replace command that occurs after target ON will not be executed for previous pages of the
target.
M/TEXT Classic Commands 6.26 190

Controlling M/OMS via M/TEXT Commands
• A Replace command that occurs on the same page after target OFF will be executed for this
page.
• A Replace command, which occurs between target OFF and ON or DUP OFF and ON, will no
longer be executed after ON.
• A Replace command, which occurs before target OFF or DUP OFF, will apply to the pages after
the next ON.
• The replace for OPT=ORIG does not affect the duplicates of a target (to which the Replace
applies), which are switched on, on pages after Replace ON.
• .OCL MSPLIT REPL – instructions will be ignored if no value is given for the text to be replaced.
No error prompt will be issued.
The following tables describe how combinations of targets (split targets, duplicates or all) and
options (all, originals or duplicates) within the replace command affect the targets:
All, Orig- or Dup-Alias OPT=ALL, ORIG or DUP Replace is processed in
| All                     | ALL  | originals and duplicates of all Split targets |
| ----------------------- | ---- | --------------------------------------------- |
|                         | ORIG | originals of all Split targets                |
|                         | DUP  | duplicates of all Split targets               |
| Alias T1 (Splitziel T1) | ALL  | originals and duplicates of T1                |
|                         | ORIG | originals of T1                               |
|                         | DUP  | duplicates of T1                              |
| Dup-Alias D1            | ALL  | duplicates of D1                              |
|                         | ORIG | duplicates of D1                              |
DUP
3.9 Defining Output Markings
M/OMS supports the following output markings:
• OMR: barcodes for controlling mail lines
• Barcode/Datamatrix: 1- or 2-dimensional barcode for controlling mail lines and packaging
machines, returns processing or DP clearance.
The M/Workbench allows you to define in detail the sequence of OMR bars or the character
strings for the datamatrix/barcode. The individual definitions can be assigned to one or more
stacks in the form of an extension, so that they can be applied to documents when the stack is
processed.
The job of the stack is to apply the definitions of the markings to the documents. The result is:
• with OMR: Extension of the document with M/TEXT graphic commands which represent the
OMR bars and which can then be output by the print programs.
• with Datamatrix: Extension of the document with M/TEXT barcode commands (.OCL BAR
parameter), which determine output by the print programs. One of these commands contains
the datamatrix character string which represents the marking information.
M/TEXT Classic Commands 6.26 191

Controlling M/OMS via M/TEXT Commands
3.10 Stapling
Use the .OCL MSPLIT CTRL parameters instruction to control the bounding as well as the
document beginning within the split target.
Theme Parameter Meaning
Bounding In the mail lines, sheets can be bound together using
a „staple clip“. For this to happen, the markings on
(only has the sheets have to contain commands that state
consequences for when stapling should begin or end.
the markings)
Pages, on which stapling begins, are always odd-
numbered pages. Pages, directly following stapled
pages, are also always odd-numbered pages.
When staple on and staple off flags appear on a
single sheet, staple markings will not be output on
the sheet because it is meaningless to staple single
sheets. Nevertheless, in this case, the first page to
be stapled and the first page following a stapled
page will be a odd-numbered page.
In accordance with the above-mentioned .OCL
commands, the STAP_ON attribute will be set on
the first page of the stapled pile and the STAP_OF
attribute on the last page, in the control job. These
attributes are read by the ensuing staple commands
in order to determine the command values that will
control stapling on the postal highway.
Staple-Begin: This command sets the value 1 on
the first page to be stapled, or on the last page to
be stapled if the order of pages with the markings is
read backwards. Otherwise, the value set will be 0.
Staple-End: This command sets the value 1 on
either the last sheet to be stapled or on the sheet
following that. Alternatively, if the order of the pages
with the markings is read backwards, the value
will be set either on the first sheet to be stapled
or on the sheet immediately preceding that one.
Otherwise, the value set will be 0.
Staple-Set: This command sets the value 1 on all
stapled sheets. Otherwise, the value set will be 0.
Bounding (1) STAPLE_ON Switches the staple flag on (first page which is to be
stapled)
Bounding (2) LAST_STAPLED_PAGE Switches the staple flag off (last page which is to be
stapled).
Bounding (3) FIRST_NOT_STAPLED_PAGE Switches the staple flag off (first page which is no
more to be stapled)
Logical Documents DOCBEGIN Subdivides the logical documents in the MFD file
into several separate documents.
Only thus can the OMR labels for the beginning of
a document (predefined code name BOD) and the
end of a document (predefined code name EOC) be
correctly set.
M/TEXT Classic Commands 6.26 192

Controlling M/OMS via M/TEXT Commands
3.11 Printer Control (simplex/duplex)
The formally used parameter .OCL MSPLIT CTRL PRINTMODE=ONESIDED|TWOSIDED to control
the single or double sided printing is now always done via the M/TEXT command .SECTION.
.SECTION duplexMode=Simplex|DuplexLongEdge|DuplexShortEdge
A complete overview over the parameters for controlling the print process can be found
under Section 1.78, “.SECTION Defining a New Section”.
In principle M/TEXT organizes the printer control. There are just two cases where M/OMS comes
into action:
1. If you wish to add a marking on a back page of a simplex document an empty page is
generated.
2. For each stack with the Two2OneSided extension documents containing front and back
pages are changed in a way that they only consist of front pages.
3.12 Generating Empty Back Pages during
Duplex Printing
The M/TEXT Formatter can use the command .SECTION emptyBackPageLayout to generate an
empty back page (see Section 1.78, “.SECTION Defining a New Section”).
The command .OCL MSPLIT IEBP on the front page ensures that a back page is generated, and
all .OCL MSPLIT commands from the front page will be moved to this page.
If the command .OCL MSPLIT IEBP is on a back page, or if there is no M/TEXT .SECTION
emptyBackPageLayout command, the command will be used for the current page.
.OCL MSPLIT IEBP print orig 01 p1 OFF
The acronym IEBP can also be entered in lower case letters.
3.13 ARCHIVE Extensions ARC
.OCL MSPLIT ARC ARCHIV ORIG 01 <new content of the .ARC line
without the .ARC prefix>
To supply different ARCHIV targets of a processing job with different archive keys, an additional
.ARC line can be defined with the ARC extension. This overwrites the .ARC line of the document.
An ARC extension for an ARCHIV target may only occur after the ARCHIV ON line
otherwise it will be ignored. The ARCHIV ORIG 01 parameter must therefore refer to an
open split target as in the following example:
.OCL MSPLIT ARCHIV ORIG 01 ON
At present, only one single .OCL MSPLIT ARC line can be defined for each split target. If
however, there are more, then the last command will be used.
M/TEXT Classic Commands 6.26 193

Controlling M/OMS via M/TEXT Commands
3.14 Process Documents Directly After
Splitting (Instant Stack)
With this command you select those split goals for which no further instant stacks are to be
started if there is an error in processing by the instant stack in question:
.OCL MSPLIT ISTACK_TARGET_ABORT_AFTER_Error=<Task-Alias[,Task-Alias...]>
Do not archive if the email was not sent.
The following OCL command can be used to enter the order of split goals in which the instant
stacks are to be called:
.OCL MSPLIT ISTACK_TARGET_ORDER=<Task-Alias[,Task-Alias...]>
If there is an error and an exception is thrown to the client, then the following OCL command
must be used to inform the M/TEXT Formatter of the error:
.OCL MSPLIT ISTACK_THROW_EXCEPTION
3.15 .OCL MSPLIT commands separated of
the context in which they are used
Output Command
| .OCL MSPLIT | target medium |     | ORIG | COPY | Nn         | job alias  | ON | OFF  |
| ----------- | ------------- | --- | ----------- | ---------- | ---------- | --------- |
|             |               |     | (TYPE_FLAG) | (TYPE_NUM) | (optional) | | CLOSE | |
DEFINE
| .OCL MSPLIT | PRINT, ARCHIV,MAIL, FAX, |     | ORIG | 01  | P01 | ON  |
| ----------- | ------------------------ | --- | ---- | --- | --- | --- |
TEST...
| .OCL MSPLIT | PRINT |     | ORIG | 01  |     | OFF | CLOSE |
| ----------- | ----- | --- | ---- | --- | --- | ----------- |
| .OCL MSPLIT | PRINT |     | ORIG | 01  | P01 | DEFINE      |
| .OCL MSPLIT | PRINT |     | COPY | 01  | C01 | ON          |
| .OCL MSPLIT | PRINT |     | COPY | 01  |     | OFF | CLOSE |
| .OCL MSPLIT | PRINT |     | COPY | 02  | C02 | ON          |
| .OCL MSPLIT | PRINT |     | COPY | 02  |     | OFF | CLOSE |
Parameters Transfer
| .OCL MSPLIT |     | Command | split target/ job alias |     | Parameter=Value |     |
| ----------- | --- | ------- | ----------------------- | --- | --------------- | --- |
| .OCL MSPLIT |     | PARA    | ALL                     |     | PLZ=*PLZ        |     |
| .OCL MSPLIT |     | PARA    | P01                     |     | PLZ=*PLZ        |     |
| .OCL MSPLIT |     | PARA    | OPENED                  |     | PLZ=*PLZ        |     |
Duplicate control
.OCL MSPLIT Command Duplicate alias job alias COUNT=n ON | OFF
| .OCL MSPLIT | DUP | DP01 | ALL | COUNT=2 |     | ON  |
| ----------- | --- | ---- | --- | ------- | --- | --- |
| .OCL MSPLIT | DUP | DP01 | P01 |         |     | ON  |
M/TEXT Classic Commands 6.26 194

Controlling M/OMS via M/TEXT Commands
Duplicate control
.OCL MSPLIT Command Duplicate alias job alias COUNT=n ON | OFF
| .OCL MSPLIT | DUP | DP01 |     |     | OFF |
| ----------- | --- | ---- | --- | --- | --- |
Text Replacement
| .OCL MSPLIT | Command | REPL alias | job alias | Option    | Text change       |
| ----------- | ------- | ---------- | --------- | --------- | ----------------- |
| .OCL MSPLIT | REPL    | R1         | ALL       | OPT=OVW01 | Text alt=Text neu |
| .OCL MSPLIT | REPL    | R2         | P01       | OPT=INS   | Text alt=Text neu |
| .OCL MSPLIT | REPL    | R3         | C01       | OPT=EQU   | Text alt=Text neu |
Virtuell jobs
| .OCL MSPLIT | Command |     | virtual job alias |     |     |
| ----------- | ------- | --- | ----------------- | --- | --- |
| .OCL MSPLIT | virtual |     | V01               | ON  |     |
| .OCL MSPLIT | virtual |     | V01               | OFF |     |
| .OCL MSPLIT | virtual |     | V01               | P01 |     |
Instant stack control .OCL MSPLIT
| STACK_THROW_EXCEPTION |     | send error message to the client        |     |     |     |
| --------------------- | --- | --------------------------------------- | --- | --- | --- |
| STACK_TARGET_ORDER    |     | determination of the split target order |     |     |     |
ISTACK_TARGET_ABORT_AFTER_Errordetermination of error dependencies
Stapling control .OCL MSPLIT
| CTRL STAPLE_ON |     | switches the staple flag on |     |     |     |
| -------------- | --- | --------------------------- | --- | --- | --- |
CTRL LAST_STAPLED_PAGE Switches the staple flag off (last page which is to be stapled)
CTRL FIRST_NOT_STAPLED_PAGE Switches the staple flag off (first page which is no more to be
stapled)
.OCL MSPLIT...
SPLIT_SYNC Synchronous splitting means that the client waits for the splitting of
each document to end.
This function can be switched on also via the new attribute
SYNCHRONOUS SPLITTING.
CONFIDENTIAL The document is confidential and cannot be displayed within
M/OMS Cockpit.
M/TEXT Classic Commands 6.26 195

4. The .GRF Command for Forms
4.1 Basics for Graphic Commands
The graphic commands - in future referred to only as commands - fulfill the same basic principles
in terms of form and processing as the other M/TEXT commands. This means that:
• the .GRF commands are entered in M/TEXT models
• the variable parameters in the commands can be supplied via variable
• the .GRF commands and the other M/TEXT commands can be combined in any way and can
also be mixed with text lines.
4.2 Co-ordinate System and Positioning
Depending on the nature of the positioning, the co-ordinate system recognises two different
units for the calculation of distance between graphic (component) and printer starting point.
With absolute positioning, the graphic (component) is assigned a fixed page position. Here the
co-ordinates are the distances to the printer starting point. along the Y- and X-axes. The following
integer units form the basis for this positioning:
Unit on the Y axis: 1/1000 cm or 1 = 0,01 mm
Unit on the X axis: 1/1000 cm or 1 = 0,01 mm
The co-ordinate values (X- and Y-axes) must lie between -32768 and 32768.
With relative positioning, the whole graphic is assigned a page position which is dependent on
the last text or blank line to be displayed:
• Y-axis: number of line intervals (integer) to the last line displayed
• X-axis: number of column intervals (integer) to the left margin valid on this page.
The following integer units form the basis for this positioning:
Unit on the Y axis:1 line height, depending on the active font
Unit on the X axis:1 column, default 2,54 mm (1/10 Inch)
Only pixel graphics can be turned exclusively at 90°, 180° and 270° clockwise (negative values) or
anticlockwise (positive values). M/TEXT graphics cannot be rotated. Texts can be turned in steps
of 1° from 0° to 360° in both directions.
When positioning a graphic on the worksheet, a graphic benchmark is always made congruent
with the page position. This depends on whether the graphic is displayed in its original size or
with size changes (see Output Commands).
• Original size: Positioning occurs in relation to the graphic origin. This type of positioning
is preferred, for example, when the output is scanned logos or forms created with graphic
commands, because the size of the graphic does not have to be recalculated.
M/TEXT Classic Commands 6.26 196

The .GRF Command for Forms
• Size changes: Positioning occurs in relation to the field origin, which is the left upper corner
of the field in which the graphic is placed centered. The size of this field is determined in the
output command and causes a recalculation of the graphic size.
Graphic origin is different depending on the individual graphic:
• M/TEXT graphics: Here the graphic origin is the internal starting point of the graphic. It is
defined by the co-ordinate of the graphic component which lies furthest left and up, for
example a line. This starting point is the left upper corner of an imaginary rectangle, which
justifies the whole M/TEXT graphic. The starting point of an M/TEXT graphic can deviate
in every direction from the internal zero point 0/0, which naturally effects the graphic end
position. Therefore, it is advisable to have the internal zero point 0/0 coinciding with the
graphic starting point.
• Pixel graphics: In pixel graphics, the graphic origin is always the left upper corner. However, it
can happen that some "white" pixels remain around the visible picture and are consequently
saved. These may be printed, but are not visible on a white sheet background. The result of
this is that the real graphic origin of such a pixel graphic is not identical with the visible graphic,
but is higher and further left.
4.2.1 Absolute Co-ordinates
Absolute positioning of a graphic on the page is always in relation to its graphic origin. In the
case of graphics in their original size, this is the left upper corner of an imaginary rectangle
around the graphic. The position of the graphic origin in relation to the printer starting point is
determined via the output command. With the unit fixed by M/TEXT, this defines the absolute
intervals between the graphic origin and the printer starting point.
4.2.2 Relative Co-ordinates
The position of a graphic can be dependent on the position of the text on the page. However, the
text-graphic relationship remains the same, despite changes to text size, as the graphic changes
its position with the text. You have to determine as from which text line and which text column
graphic output should be started. This kind of positioning is known as relative positioning.
The distance between the graphic origin and the last text line displayed can be stipulated in the
output command (Y co-ordinate). Where there is no text on the sheet, the distance to the upper
margin is defined as follows:
• A possibly more effective header model produces lines or issues a command .OCL
PAGE_CONTROL TEXT_OFFSET_Y, from where the graphic is positioned relatively.
• Where there is no such model or command .OCL PAGE_CONTROL TEXT_OFFSET_Y, the entry
<default-text-offset top = nnnn> in the M/TEXT configuration file mtext.conf.xml is effective.
Positioning along the X-axis is set in accordance with the number of characters to the left margin.
This depends on the following factors:
• Commands .POS and .OCL PAGE_CONTROL TEXT_OFFSET_x: The parameter in these
commands defines the beginning of the left margin. In relative positioning, graphics can only
be displayed up to this left margin.
• Where there is no such command .POS or .OCL PAGE_CONTROL TEXT_OFFSET_x, the entry
<default-text-offset left = nnnn>in the M/TEXT configuration file mtext.conf.xml is effective.
M/TEXT Classic Commands 6.26 197

The .GRF Command for Forms
With relative positioning, a graphic is always positioned on a sheet in relation to its graphic
origin. For graphics in their original size, this is the left upper corner of an imaginary rectangle
around the graphic. You determine the position of the graphic origin according in relation to the
printer starting point via the output command. This defines the intervals between the graphic
origin and the last text line or the left margin in lines or characters (columns). Default is 1/6 Inch
and 10 CPI.
4.2.3 Graphic Placement in a Field
Relative and absolute positioning allows M/TEXT to place a graphic into a self-defined field. You
simply have to tell M/TEXT the height and the width of the field. In order to retain the graphic’s
internal proportions, first M/TEXT determines the current dimensions of the graphic and then
calculates a size factor which is common to the x and y-axes.
If graphic size can only be changed so that the height of the field but not simultaneously the
width can be fully used, M/TEXT centers the graphic width-wise - or vice versa height-wise. Thus,
when calculating the size, the graphic position depends on the size of the field.
M/TEXT centers the graphic in the field and then positions this in relation to the field origin,
which corresponds to the left upper corner of the field. Therefore, you position a graphic with
the field origin by allocating an absolute or relative page position to the left upper corner of the
field in which M/TEXT is to place graphic.
4.3 Overview: Graphic Commands
The following table lists all graphic commands:.
Overview: Graphic Commands
Command Meaning
.GRF output commands
.APV margin line attributes
.BCF group begin
.CAA fill style
.CMYK define CMYK color
.DBR box
.DTV continue line
.ECF group end
.ELL circle and ellipse
.FTN select Font
.LNA line style
.PFR graphic frame
.RGB define RGB color
.SDA polygon starting point
.SLN line starting point
.TCW text position and character size
.TRT select TrueType font character
M/TEXT Classic Commands 6.26 198

The .GRF Command for Forms
Overview: Graphic Commands
Command Meaning
.TSP text starting point
.TXL text output
4.3.1 Instruction Formats
The .GRF keyword initializes every graphic command. Every command has the following format:
.GRF .anw parameter...
The label (.anw) for the actual command follows the keyword (.GRF). The label is introduced with
a dot (.), followed by parameters. These are separated from one another either with a blank or
a slash (/). Each instruction states exactly the order of the parameters and separators (see next
table).
In this case the output commands represent an exception: instead of the instruction keyword,
there is the abbreviation MGRAF (in M/TEXT graphics) without preceding dot or the complete file
name contained in the respective pixel graphic.
As is similarly the case with M/TEXT, it is possible to provide the instruction parameters per
variables. In graphic instructions, this also applies to the instruction label, the separators, the
whole parameter string, and even to the whole instruction including .GRF. The only exceptions
to this are texts or text components in the .TXL instruction, unless the complete instruction
inclusive text is included in a variable.
The system carries out the following plausibility checks and changes on entering an instruction:
• numerical parameters are checked, possible errors are reported
• lower case characters are changed to upper case (but not in the .TXL instruction)
• superfluous blanks between the command parameters are removed
The following table shows the graphic command formats:
Graphic command formats
Output commands for self done graphics
.GRF MGRAF FIX tlin tcol original size, relatively positioned
.GRF MGRAF FIX Aypos Axpos original size, absolutely positioned
This command has been replaced
by .IMAGE Url=MGRAF (see Section 1.51,
“.IMAGE Inserting an External resource”).
.GRF MGRAF h/w tlin tcol modified size, relatively positioned
.GRF MGRAF h/w Aypos Axpos modified size, absolutely positioned
Output commands for pixel graphics
.GRF [\embedded|\~][folder\]file FIX tlin tcol original size, relatively positioned
.GRF [\embedded|\~][ folder\]file FIX Aypos Axpos original size, absolutely positioned
M/TEXT Classic Commands 6.26 199

The .GRF Command for Forms
Graphic command formats
.GRF [\embedded|\~][ folder\]file h/w[/angle] modified size, relatively positioned
tlin tcol
.GRF [\embedded|\~][ folder\]file h/w[/angle] modified size, absolutely positioned
Aypos Axpos
Commands for creating graphics
.GRF .APV [OFF]
.GRF .BCF yadd/xadd [yperc/xperc]
.GRF .CAA a-typ/color ((grey scale))
.GRF .CAA a-typ/[color]/angle ((line style))
.GRF .CAA a-typ//angle ((line style))
.GRF .CMYK {TEXT|color}
.GRF .DBR yplup/xplup yprdn/xprdn[/rad] ((absolute))
.GRF .DBR yplup/xplup high/wide[/rad] RE ((relative))
.GRF .DTV ypos/xpos ((absolute))
.GRF .DTV ydist/xdist RE ((relative))
.GRF .ECF
.GRF .ELL ycent/xcent rad [s-ang/i-ang] ((circle))
.GRF .ELL ycent/xcent yhalf/xhalf [s-ang/i-ang] ((ellipse))
.GRF .FTN {fontnr}
.GRF .LNA l-int/l-typ [color] [l-end/l-join]
.GRF .PFR
.GRF .RGB {TEXT|color}
.GRF .SDA ypos/xpos
.GRF .SLN ypos/xpos
.GRF .TCW ypos/xpos[/angle] [chigh/cwide] [width]
.GRF .TRT trtnr
.GRF .TSP ytyp/xtyp
.GRF .TXL text
.GRF .TXW ypos/xpos[/angle] chigh/fwide
4.4 Restrictions in the Support of
Commands
Restrictions in the support of graphic commands can result from the diverse output formats
themselves.
4.4.1 AFP
AFP does not recognise ellipses.
AFP-renderers only support graphic rotations of 90°, 180° and 270°. Other values will be ignored,
i.e. the graphic will not be rotated.
M/TEXT Classic Commands 6.26 200

The .GRF Command for Forms
4.4.2 PCL
If your PCL printer does not support a HP-GL2 data stream, you can suppress the production of
an HP-GL2 data stream using the following entry in the M/TEXT mtext.conf.xml configuration file
<HPGLSupport=No>
With this entry, the .GRF commands will not be transformed into an HP-GL/2 data stream but
will be output along with the possible instructions in PCL. The result is that circles, diagonal lines,
arcs, ellipses and other vector graphics cannot be generated. .GRF text can only be implemented
with PCL fonts (and not with freely scalable HP-GL/2 fonts).
PCL-renderers only support graphic rotations of 90°, 180° and 270°. Other values will be ignored,
i.e. the graphic will not be rotated.
4.5 Output Commands
The output command for pixel graphics and M/TEXT graphics are the most important. These
include all functions relevant to the graphics as a whole. This command is always at the end of a
command sequence which specifies the details of a graphic.
An output command identifies and positions the graphic, defines selectively its size change and
its rotation around a specific angle.
Without the concluding output command all previous commands remain ineffective.
There are two types of output instruction:
• Type 1: Output instruction without graphic size calculation. This means the graphic is
displayed in its original size (parameter FIX).
• Type 2: Output instruction with graphic size calculation. This means the graphic size is
recalculated before output.
.GRF par1 FIX par3 par4((Type 1))
.GRF par1 par2a/par2b[/par2c] par3 par4 ((Type 2))
The parameters in the instruction formats above mean the following:
Parameter Meaning
par1 Graphic source:
MGRAF: It's a M/TEXT graphic.
[\embedded|\~][folder\ ] file: It's a file which must be stored in the project or in
a referenced project. The parameter \embedded or \~ says that the graphic is
embedded.
FIX The graphic is displayed in its original size.
par2a/ par2b Text fields height (par2a) and width (par2b) in which the graphic is to be displayed.
The size of the text field is defined by the number of text lines (1 to 99) and the
number of text columns (1 to 99). The height of the text lines is based on the active
font, whereas the width of a column is a fixed 1/10 inch.
par2c Rotation angle for pixel graphics (90°, 180° or 270°, positive or negative) at which the
pixel graphic is to be rotated within the unchanging text field. For positive/negative
rotation angles, the graphic is rotated in an clockwise/anti-clockwise direction. For all
graphics, the pivot is the centre of the text field where the graphic is to be placed.
M/TEXT Classic Commands 6.26 201

The .GRF Command for Forms
Parameter Meaning
The Forms Designer cannot rotate integrated graphics.
par3 Depending on the type of positioning, there are different instructions:
• In the case of relative positioning to the text, the number of lines from where the
graphic (left upper corner) should be displayed stands here. The next line value is
1, the following 2, etc.
• In the case of absolute positioning, the Y co-ordinate from where the graphic
(left upper corner) should be displayed stands here. The letter 'A' marks absolute
positioning. This stands directly in front of the co-ordinate value (in integer
multiples of 1/100 mm). The co-ordinate value here is to be understood as the
distance along the Y-axis to the printer starting point.
par4 Depending on the type of positioning, there are different instructions:
• In the case of relative positioning to the text, the number of columns from where
the graphic (left upper corner) should be displayed stands here. The next column
value is 1, the following 2 etc. '1' stands for the left margin set through the .POS
control instruction.
• In the case of absolute positioning, the X co-ordinate from where the graphic
(left upper corner) should be displayed stands here. The letter 'A' marks absolute
positioning. This stands directly in front of the co-ordinate value (in integer
multiples of 1/100 mm). The co-ordinate value here is to be understood as the
distance along the X-axis to the printer starting point in X direction.
One output instruction always closes a sequence of instructions represented by the graphic.
After that, the effect of the graphic instruction standing before the output instruction is cancelled
In recalculating graphic size, M/TEXT locates a factor which is uniform for X- and Y-axes and,
where height and width of the given field are not simultaneously used to their full extent, places
the graphic in the middle of the field. In so doing, M/TEXT omits - in the case of positioning
relative to text - a half line and a half column each at the graphic borders, in order to ensure that
any surrounding text is not touched. Therefore, only here is the text field reduced by one line and
one column for the expansion. This is not the case for absolute positioning.
Only pixel graphics can be rotated at a fixed angle of 90°, 180° or 270° (positively and negatively).
M/TEXT graphics (vector graphics) cannot be rotated.
4.5.1 M/TEXT Graphic Output
.GRF MGRAF FIX tlin tcol ((1a))
.GRF MGRAF FIX A ypos A xpos ((1b))
.GRF MGRAF h/w tlin tcol ((2a))
.GRF MGRAF h/w A ypos A xpos ((2b))
The command above is the output command for M/TEXT graphics created with graphic
instructions. This command comes immediately after the sequence of commands representing
each respective M/TEXT graphic.
Parameter Meaning
MGRAF Keyword parameter for an M/TEXT graphic output
M/TEXT Classic Commands 6.26 202

The .GRF Command for Forms
Parameter Meaning
h/w Height and width of the field in which the graphic is to be placed. The size is defined by
the number of lines (1 to 99) and columns (1 to 99). The height of the text lines is based
on the active font, whereas the width of a column is a fixed 1/10 inch.
FIX Keyword parameter for fixed output, meaning output in the same size as the original
graphic.
tlin Distance of lines (positive) with which the graphic is to be positioned relative to text (1 to
99). The value 1 represents the graphic output as from the next line.
tcol Distance of columns (positive) with which the graphic is to be positioned relative to text (1
to 99). The value 1 means that the graphic will be output as from column 1.
Aypos Positive distance along the y-axis to the printer starting point, around which all graphic
internal y co-ordinates are to be moved, in order to assign the whole graphic an absolute
position on the page.
Axpos Positive distance along the x-axis to the printer starting point, around which all graphic
internal x co-ordinates are to be moved, in order to assign the whole graphic an absolute
position on the page.
4.5.1.1 Positioning an M/TEXT Graphic
With the output command, an M/TEXT graphic can be positioned:
• relative to the text (parameters tlin and tcol). This means that the graphic will be output
“tlin - 1” lines after the last text line displayed as from column tcol. These co-ordinate values
determine the position of the upper left corner of the text field.
• absolute (parameters A ypos and A xpos). These co-ordinate values are added to the co-
ordinate values contained in the instructions to this graphic, thereby representing in their total
the distance between the respective co-ordinates and the printer starting point. It is possible to
combine relatively positioned graphics with absolutely positioned graphics on one page.
4.5.1.2 Enlarging and Reducing M/TEXT Graphics
The output instruction allows you to enlarge or reduce an M/TEXT graphic (parameters h and w)
easily, without changing the proportions of the graphic in the process. These parameters define
the height and width of a field in terms of the lines and columns into which the graphic is placed
centrally.
You can also use the .BCF instruction for enlarging and reducing an M/TEXT graphic, although the
.BCF instruction requires the FIX parameter to work, otherwise it is ignored.
4.5.2 Pixel Graphic Output
.GRF [\embedded|\~][folder\]file[.ext] FIX tlin tcol ((1a))
.GRF [\embedded|\~][folder\]file[.ext] FIX A ypos A xpos ((1b))
.GRF [\embedded|\~][folder\]file[.ext] h/w[/angle] tlin tcol ((2a))
.GRF [\embedded|\~][folder\]file[.ext] h/w[/angle] A ypos A xpos ((2b))
The instruction above is the output instruction for pixel graphics created with other graphic
systems and possibly modified with M/TEXT.
M/TEXT Classic Commands 6.26 203

The .GRF Command for Forms
Graphics that are to be incorporated in a document have to be available in the project folder or
in a referenced folder.
If an integrated graphic does not contain any information about its resolution, the
source-resolution destination parameter out of the M/TEXT configuration will serve as
the default.
Parameter Meaning
[\embedded|\~] It is an embedded graphic.
folder\ Name of the folder, in which the graphic file is stored.
file.ext Name of the graphic file.
angle 0|90|180|270
Rotation angle of the pixel graphic (positive or negative) in integer multiples of 90°.
The Forms Designer cannot rotate integrated graphics.
You will find a description of all parameters under Output Commands.
4.5.2.1 Supported Graphic Formats
The following graphic formats are supported: .jpeg, .jpeg 2000, .gif, .bmp, .wbmp, .png, .pnm
and .tiff. (You can find the list of currently supported formats under http://download.java.net/
media/jai-imageio/javadoc/1.1/index.html.)
The Sun components Java Advanced Imaging and Java Advanced Imaging I/O Tools
will be used to display the images. These components also allow the images to be
shown in the original resolution.
4.5.2.2 Positioning a Pixel Graphic
A pixel graphic can be positioned:
• Relative to the text (parameters tlin and tcol). This means that the graphic will be output
“tlin - 1” lines after the last text line displayed as from column tcol. These co-ordinate values
determine the position of the upper left corner of the text field into which the pixel graphic is
placed.
• Absolute (parameters A ypos and A xpos). These co-ordinate values are in agreement with the
upper left corner of the pixel graphic.
It is possible to combine relatively positioned graphics with absolutely positioned graphics on
one page.
4.5.2.3 Enlarging and Reducing a Pixel Graphic
The output instruction allows you to enlarge or reduce pixel graphic (parameters h and w) easily
and without changing the proportions of the graphic. These parameters define the height and
M/TEXT Classic Commands 6.26 204

The .GRF Command for Forms
width of a field in terms of the lines and columns into which the pixel graphic is placed centrally.
The height and width of the field is defined using the number of text rows and columns. The
height of a text row is based on the current font, and the width of a column is set at 1/10 inch.
4.5.2.4 Rotating a Pixel Graphic
Rotation of a pixel graphic is only possible with a recalculation of graphic size, whereby the
rotation angle angle can only be in integer multiples of 90°. Other angles will be ignored. The
pivot is always the centre of the text field and thus of the pixel graphic. This is placed in the
centre of the unrotated text field.
4.6 Graphic Commands
This section describes the individual graphics commands.
4.6.1 .APV Activate and Deactivate Margin Lines
.GRF .APV [OFF]
The .APV (Area Parameter Visibility)) command controls whether surface borders should be
drawn or not.
Without this instruction the surface borders are always drawn per default.
Parameter Meaning
without parameter Draw surface borders (again).
OFF No longer draw surface borders..
The .APV command activates or deactivates the display of borders in the following figures:
• Circles and ellipse via.ELL command (see .ELL Circle and Ellipse ).
• Square and rectangles via.DBR commands (see .DBR Box ).
• Polygons via .SDA and .DTV commands (see .SDA Polygon-Starting Point and .DTV Continue
Lines ).
• Lines in polylines via .SLN und .DTV commands (see .SLN Line Starting Point ).
You can use .APV, for example, to cover colored surfaces in a graphic completely or partially,
either with white or another color. This is done by combining .APV OFF with the above
commands, or by using .APV OFF within a graphic to draw an invisible line and then continue
that line visibly.
4.6.2 .BCF Group Begin
.GRF .BCF yadd/xadd [yperc/xperc]
M/TEXT Classic Commands 6.26 205

The .GRF Command for Forms
The .BCF (Begin Composite Figure) command says that the commands which follow directly
belong to a group. The .ECF command (or the output instruction) defines the end of a group.
With .BCF, the (part)graphic represented by the group can be changed with regard to its position
and/or size
Parameter Meaning
yadd Relocate along the Y-axis (positive or negative): every Y co-ordinate in the group is
relocated through the addition of the value the y add.
xadd Relocate along the Y-axis (positive or negative): every Y co-ordinate in the group is
relocated through the addition of the value xadd.
yperc Positive integer percent value with which every Y co-ordinate of the group is modified
along the Y-axis: 1 to 99 for minimizing, 100 for the same size and 101 to 999 for
enlarging.
xperc Positive integer percent value with which every X co-ordinate of the group is modified
along the X-axis: 1 to 99 for minimizing, 100 for the same size and 101 to 999 for
enlarging.
Besides co-ordinate modification through the addition of the values yadd or xadd to the Y or X
co-ordinates of the group elements, enlarging and minimizing has the following effect on the co-
ordinates of the group elements:
Groups can not be nested. This means that between .BCF and .ECF, groups can only
be displayed one after another. The output instruction is at the same time the end of a
.BCF-initialized group and .ECF no longer needs to be explicitly given.
The .BCF command is ineffective if the FIX parameter is not included in the output
command, for in such a case, graphic size is recalculated. This has priority over the
modifications carried out via .BCF . This applies to all groups defined before such an
output command.
Any number of similar (each relocated in a different way) and/or different groups can be
displayed on a page with an output instruction. For example, one and the same symbol
can be displayed in different positions on the page. This is especially easy to execute if
you realize a group in the form of a model.
A list of the commands that cannot be used in a group are to be found in the.ECF
command (see .ECF Group End).
4.6.3 .CAA Surface Attributes
.GRF .CAA a-typ/color ((color))
.GRF .CAA a-typ/[color]/angle ((line style))
The command .CAA (Closed Area Attribute) defines the appearance of surfaces.
The following commands create surfaces: .SDA and .DTV, .DBR (rectangles) and .ELL (ellipse and
circles).
Parameter Meaning
a-typ 0|1|2|3
surface structure
0 = without fill, also transparent (white on white paper)
M/TEXT Classic Commands 6.26 206

The .GRF Command for Forms
Parameter Meaning
1 = structure less grey tone or color raster
2 = line style
3 = grid pattern
color 0, ... ,15
Surface color
Grey levels (0 to 6) or color with values of 7 to 15 in accordance with the .RGB
definition.
0 = white... = to6 = black... = to15
If the color value (color) is missing, black is taken by default.
angle Rotation angle code for the surface structure in a-typ is 2 or 3:
0 = 0 ° (a-typ = 2 or 3)
1 = 45 ° (a-typ = 2 or 3)
2 = 90 ° (a-typ = 2)
3 = 135 ° (a-typ = 2)
4.6.4 .CMYK Color Definition
.GRF .CMYK TEXT n.n/n.n[/n.n/n.n] ((color))
CMYK colors can be defined for Forms Designer objects. To do so up to four color values are
indicated.
Alternatively you can define the values in percentage.
Example:
.GRF .CMYK TEXT 0.0/0.3/0.0/1.0 results in the same color as .GRF .CMYK TEXT
0.0/30%/0.0/100%.
4.6.5 .COMB Comb Field
The graphic element comb field has been added to the M/Workbench form designer and to the
formatter. It is added to a form using the command .COMB.
.GRF .COMB CharactersCount=<int_value> Width=<unit_value>
StartLineHeight=<unit_value> EndLineHeight=<unit_value>
InnerLineHeight=<unit_value> SeparatorLineHeiht=<unit_value>
SeparatorPositions='<position1,position1,...>' OuterLineWidth=n
InnerlineWidth=n SeparatorLineWidth=n Color=<color>
TextColor=<color> Text=<string> Font=<font> Left=<unit_value>
Top=<unit_value>
M/TEXT Classic Commands 6.26 207

The .GRF Command for Forms
Parameter Meaning
CharactersCount Number of characters in the comb field
Width Total width of the field
StartLineHeight Height of the vertical start line
EndLineHeight Height of the vertical end line
InnerLineHeight Height of the vertical inner line
SeparatorLineHeight Height of the vertical separator line
SeparatorPositions Comma separated positions; a separator line must be placed after these
positions
OuterLineWidth Width of the outer vertical line
InnerLineWidth Width of the inner vertical line
SeparatorLineWidth Width of the inner vertical separator line
Color Color of the comb field lines
TextColor Font color for the characters in the comb field
Text Explanatory text above the comb field
Font Font for the text above the comb field
Left Comb field x position
Top Comb field y position
4.6.6 .DBR Box
.GRF .DBR yplup/xplup yprdn/xprdn[/rad] ((absolute))
.GRF .DBR yplup/xplup high/wide[/rad] RE ((relative))
The .DBR (Draw Box Rounded) command draws a box with pointed or round corners.
Parameter Meaning
yplup Y co-ordinate of the upper left box corner (negative only with the RE parameter and
as a group element).
xplup X co-ordinate of the upper left box corner (negative only with the RE parameter and
as group element).
yprdn Y co-ordinate of the lower right box corner (negative only with the RE parameter).
xprdn X co-ordinate of the lower right box corner (negative only with the RE parameter).
rad Radius (positive, negative values are not useful) of the quadrant drawn instead of the
corner. This value may be no greater than half of the smallest box side.
high Box height (Y-axis).
wide Box width (X-axis).
RE The values height and width are RElative and therefore do not represent co-
ordinates but distances.
There are various possibilities for designing boxes:
• Round or pointed corners (with or without the rad parameter).
• Change box borders via . LNA; default is .LNA 1/0 (see .LNA Line Attributes )
• Fill box area with .CAA; default is .CAA 1/0 (see .CAA Surface Attributes ).
M/TEXT Classic Commands 6.26 208

The .GRF Command for Forms
4.6.7 .DTV Continue Lines
.GRF .DTV ypos/xpos ((absolute))
.GRF .DTV ydist/xdist RE ((relative))
The .DTV (Draw To Vector) command continues a line started with the .SDA or . SLN command.
The indicated point is connected with the last line point so far. A line ends if another instruction
other than .DTV follows.
Parameter Meaning
ypos Y co-ordinate (positive) of the line point..
xpos X co-ordinate (positive) of the line point.
ydist Distance (positive or negative) along the Y-axis to the last line point so far in
multiples of 0.01 mm.
xdist Distance (positive or negative) along the X-axis to the last line point so far in of 0.01
mm.
RE The values are RElative instructions and not co-ordinates, therefore to be regarded
as distances to the last line point.
A line continued with .DTV can consist of an unlimited amount of line points.
If the line is started with the .SDA command, M/TEXT automatically draws a line from the last line
point via .DTV to the line starting point, thereby forming a closed surface. This close procedure
does not occur when the line is started with .SLN. Surfaces realized with .SDA can be assigned a
surface attribute via the .CAA command.
Individual or all lines in a polyline can be altered with the .LNA command (see .LNA Line
Attributes ).
4.6.8 .ECF Group End
.GRF .ECF
The .ECF (End Composite Figure)command marks the end of a group whose commands lie
between .BCF and .ECF.
.ECF can be omitted if the output command follows the last command of a group. For more
information about groups see .BCF Group Begin.
The following commands may not stand between .BCF und .ECF output commands,
.BCF, .ECF and .PFR.
The following commands continue to work beyond the end of a group and up to the next
output command: .CAA, .FTN, .LNA, .TSP.
4.6.9 .ELL Circle and Ellipse
.GRF .ELL ycent/xcent rad [s-ang/i-ang] ((circle))
M/TEXT Classic Commands 6.26 209

The .GRF Command for Forms
.GRF .ELL ycent/xcent yhalf/xhalf [s-ang/i-ang] ((Ellipse))
The .ELL (ELLipse) command draws circles and ellipse, as well as segments of these figures.
Parameter Meaning
ycent Y co-ordinate (positive) of the centre of the circle or ellipse.
xcent X co-ordinate (positive) of the centre of the circle or ellipse.
rad Radius (positive) of the circle.
yhalf Half-axle length (positive) of the ellipse along the Y-axis.
xhalf Half-axle length (positive) of the ellipse along the X-axis.
s-ang Start angle (0 to 360 or 0- to 360-) to the horizontal from where the interior angle i-
angle starts, the start angle thereby determining the position of the circle or ellipse
segment.
i-ang Interior angle of the circle or ellipse segment, which determines segment size (0 to
360 or 0- to 360-).
Circles and circle segments, ellipse and ellipse segments can be formed as follows:
• With border, whereby this can be modified via .LNA command (see .SLN Line Starting Point ).
• Without border, whereby the surface has to be filled with .CAA as otherwise a figure cannot be
displayed (see .CAA Surface Attributes ).
• With border and filled surface.
• Enlarging, minimizing and changing the proportions with .BCF (see .BCF Group Begin ).
4.6.10 .FTN Select a Font
.GRF .FTN {fontname|fontnr}
The .FTN (FonTName or FonTNumber) command sets a font for the symbol or text output via
the. TXL command.
A font is a character set or a symbols table with certain font characteristics or symbols. Every
font has its own name or a specific number.
Before text or symbol output, the corresponding font is to be selected, the text or symbol is to be
positioned and dimensioned with .TCW and finally issued with .TXL.
If the .FTN instruction is missing, M/TEXT uses for the following text output as default the font
Arial.
Parameter Meaning
fontname Name of the symbol font, for example WINGDINGS or the name of the character
font, for example BOOKMAN.
The selected font must be available in Windows and must be either TrueType font or
a PostScript font.
fontnr Number of the font. The following font numbers represent the choice available for
default:
Windows character set Courier New
50 Windows character set Times New Roman
M/TEXT Classic Commands 6.26 210

The .GRF Command for Forms
Parameter Meaning
60 Windows character set Arial
The following typographic commands only ever work in a single text output, which means in one
of the text lines as defined by the .TXL command (no symbols!). The typographical commands
either single or in any combination, must be entered before the text’s first character.
<F> Text bold
<U> Text underlined
<K> Text italic
4.6.10.1 Text Design
There are numerous possibilities for designing texts with Windows fonts:
The scalable Windows fonts allow you to dimension the characters in one text line as you wish
along the Y-axis, whereby resulting character width is automatic. Character size can be defined in
different ways:
• Set character height with the .TCW command (see .TCW Text Position and Character Size ).
• Font color can be reset line by line with the .RGB command (see .RGB Defining a Color ).
• The aforementioned typographic functions can be applied to all character fonts.
• Fonts can be rotated at angles between 0° and 360° in steps of 1°.
4.6.10.2 Text Configuration
Alongside text creation, the possibilities offered by text layout provide a further instrument for
placing texts in an optimal way and for integrating them in graphics:
• As components of groups, texts can be enlarged, reduced, rotated and relocated in the same
way as all the other group elements (see .BCF Group Begin ).
• The text can be positioned within a graphic anywhere you choose. The starting position of
the text is defined with the instruction .TCW. As well as this, text position can be significantly
influenced via the instruction .TSP. Thus it is possible, for example, to position texts centered,
flush left or flush right as a graphic component (see .TSP Text Start Position ).
4.6.11 .LNA Line Attributes
.GRF .LNA l-int/l-type[/color][l-end/l-join]
The .LNA (LiNe Attribute) command assigns attributes to the lines being displayed: line
thickness, style and where required, color.
The appearance of a line always remains the same, regardless of graphic size. However, in the
case of dramatic graphic reduction, some details could possibly disappear beneath particularly
bold lines.
If this instruction is missing, M/TEXT assumes the default values.
M/TEXT Classic Commands 6.26 211

The .GRF Command for Forms
Parameter Meaning
l-int <n.ncm> or 1, ... , 6
Line thickness (default: 0.1cm).
The line thickness (1 to 6) corresponds to the following absolute values in cm:
• 1=0,015cm
• 2=0,03cm
• 3=0,045cm
• 4=0,06cm
• 5=0,075cm
• 6=0,09cm
Line thickness can only be changed with the parameter l-typ = 0. Values of
l-type not equal 0 function like the value 0.
l-typ Line type with a value of 0 to 4.
Default is 0.
color Line color in accordance with a previously issued .RGB instruction, in which the value
0 to 15 defines color.
Default is 0 (black).
The color code is only used if the value is between 0 and 15; otherwise default 0 is
valid.
l-end Defines line start and line end.
Possible values:
0 - square end (default for solid lines), 1 - round end (default for dot, dash
and dashdot lines), 2 - butt end
l-join Defines line joins.
Possible values:
0 - miter join (default), 1 - round join, 2 - bevel join
The line attributes enable you to design graphics in a more meaningful way. For example,
outlines can be more clearly highlighted and hidden lines in perspective representations of 3-D
diagrams can be revealed.
M/TEXT Classic Commands 6.26 212

The .GRF Command for Forms
4.6.12 .PFR Frame a Graphic
.GRF .PFR
The .PFR (Picture FRame) command frames an integrated pixel graphic.
4.6.13 .RGB Defining a Color
.GRF .RGB {color|TEXT} red/green/blue
The .RGB (RGB colors, R = red, G = green, B = blue) command defines the color subsequent
surfaces and lines (color) or text (TEXT) are to have.
Up to 16 .RGB instructions can be listed one after other, which allocate the color codes 0 to 15
for the following selection.
| Parameter | Meaning |     |     |     |
| --------- | ------- | --- | --- | --- |
color Color code 0 to 15 for the color value defined with red/green/blue (an approx.
max. of 16 million possibilities).
Values not equal to 0 to 15 are interpreted as 0.
TEXT Keyword parameter for coloring the following text with the color value defined
in red/green/blue.
This parameter must be written in upper case letters.
red/green/blue Color values each for red, green and blue: (0 to 255).
The following color values are default for the color codes (color) from 0 to 15.
These color values can be used in the .LNA and .CAA instructions without having defined them
previously via .RGB.
A color value defined via .RGB before an output instruction over-writes the default value. After
an output instruction, the default values become valid again.
Default Color codes 0 - 15
| Color code | Color       | Red | Green | Blue |
| ---------- | ----------- | --- | ----- | ---- |
| 0          | white       | 255 | 255   | 255  |
| 1          | grey tone 1 | 213 | 213   | 213  |
| 2          | grey tone 2 | 170 | 170   | 170  |
| 3          | grey tone 3 | 128 | 128   | 128  |
| 4          | grey tone 4 | 86  | 86    | 86   |
| 5          | grey tone 5 | 43  | 43    | 43   |
| 6          | black       | 0   | 0     | 0    |
| 7          | red         | 255 | 0     | 0    |
| 8          | green       | 0   | 255   | 0    |
| 9          | blue        | 0   | 0     | 255  |
|            | brown       | 128 | 64    | 0    |
10
| 11  | yellow | 255 | 255 | 0   |
| --- | ------ | --- | --- | --- |
| 12  | orange | 255 | 128 | 0   |
M/TEXT Classic Commands 6.26 213

The .GRF Command for Forms
Default Color codes 0 - 15
Color code Color Red Green Blue
13 cyan 0 255 255
14 magenta 255 0 255
15 dark blue 0 0 128
In order for PCL to support colour, you have to make the following entry in the M/TEXT
mtext.conf.xml configuration file in the PCL-renderer configuration
<renderer:enable-color-support>true</renderer:enable-color-support>
4.6.14 .SDA Polygon Starting Point
.GRF .SDA ypos/xpos
The .SDA (Start Drawing Closed Area) command sets the starting point for the border of any
polygon (closed polygon).
Further points of the polygon have to be defined after that with the .DTV instructions. The
line ends as soon as another instruction other than .DTV follows. A connecting line is always
automatically drawn from the last line point to the starting point.
The line can consist of a maximum of 99 vectors.
Parameter Meaning
ypos Y co-ordinate (positive) of the border starting point.
xpos X co-ordinate (positive) of the border starting point.
The surface contained by the border can be filled with the .CAA instruction and the border can
be hidden with the .APV instruction.
4.6.15 .SLN Line Starting Point
.GRF .SLN ypos/xpos
The . SLN (Start LiNe) command defines the starting point of a line. After this, further points of
the line are defined with the .DTV commands.
The line ends as soon as another command other than .DTV follows.
Parameter Meaning
ypos Y co-ordinate (positive) of the line starting point.
xpos X co-ordinate (positive) of the line starting point.
4.6.16 .TCW Text Position and Character Size
.GRF .TCW ypos/xpos[/angle] width/cspacing
M/TEXT Classic Commands 6.26 214

The .GRF Command for Forms
The .TCW (Text Character Window) command determines character position and size in the text
window, and rotation angle if necessary.
Parameter Meaning
ypos Y co-ordinate (positive) of the text position.
xpos X co-ordinate (positive) of the text position
angle Rotation angle to the horizontal axle around the text position (0 to 360 or 0- to 360-).
This instruction is only valid for the next text output with .TXL.
Default is 0.
width Field width in 1/100 mm (positive).
The field width is calculated from the number of characters and the character
spacing.
cspacing Spacing between text characters in 1/100 mm (positive).
The width of the field will automatically adjust based on this value.
The spacing is automatically set as a default (0).
This parameter is supported by the Editor and when printing, but is not yet
supported in the form designer.
Editor:
Code:
.GRF .TCW 7300/500 480/0
.GRF .TXL This is standard spacing
.GRF .TCW 7800/500 480/400
.GRF .TXL This is spacing 4 mm
The variable text starting position can be very helpful when positioning the text (.TSP instruction).
It is this point within a text output line that is brought into line with the text position. Per default,
this is the start of the text base line, but can also be the right upper corner or the centre of the
text.
In M/TEXT, character height and character width are defined as follows
character height Distance between the base line and the highest point of the highest character.
Character width Determined by the font and character height..
According to this definition, the place occupied by a text line can be higher than the cited
character height would suggest. Possible text positions which may extend beneath the base line
should be taken into account.
4.6.17 .TRT Select a TrueType Font
.GRF .TRT trtnr
M/TEXT Classic Commands 6.26 215

The .GRF Command for Forms
With the . TRT (TrueType font character) command, it is possible to select and printout any
character or symbol of a windows TrueType font.
The .FTN command first selects the TrueType font and the trtnr parameter is the ANSI number
of the selected character. Where a font selection with .FTN does not occur, the default font no. 0
is taken.
In addition, character size must be defined with .TCW.
4.6.18 .TSP Text Start Position
.GRF .TSP ytyp/xtyp
The .TSP (TextStartPosition) command modifies as required the text position in relation to a fixed
point.
A text is positioned with the .TCW or .TXW instruction and displayed with .TXL . Default for the
.TSP command is U/L.
Parameter Meaning
ytyp Key word parameter for the Y-axis:
• U = upper (text upper edge)
• C = centre (text centre)
• L = lower (text lower edge)
xtyp Key word parameter for the X-axis:
• L = left (left text edge)
• C = centre (text centre)
• R = right (right text edge
When using scalable fonts in the PCL, please note:
If you are using scalable fonts, you may encounter displacement for the position
specification of C and U, as these fonts do not include any height information, and thus
height can only be determined approximately. We therefore recommend only using
texts with the position L/L in this case.
4.6.19 .TXL Text Display
.GRF .TXL text
The .TXL (TeXtLine) command displays text in M/TEXT font.
.TXL only works in combination with the instruction .TCW, through which text position, character
size and text angle are set.
Text lines are displayed one below the other if further .TXL instructions follow.
Parameter Meaning
text Text that is to be printed.
M/TEXT Classic Commands 6.26 216

The .GRF Command for Forms
Rules for using the typographical instructions:
• The typographical instructions have to be defined again for each .TXL line. They must be
entered in uppercase letters (<U> , <F> and <K>).
• The typographical instructions are closed automatically at the end of a .TXL line. This means,
you don't have to type the end labels (<G>, <N> and <J>).
• With the exception of the underscore, which is not supported by AFP, all typographical
instructions are supported by our printing programs (Formular-Designer, Preview, PCL5,
PostScript.
• You cannot define superscript or subscript text (<H> and <T>).
You get more information about the available typographic instructions under
Section 8.1, “Typographic Commands”.
M/TEXT Classic Commands 6.26 217

5. The .IMG Command for Model
Dialogs
5.1 Overview: The .IMG Command
The list below shows the .IMG command with its parameters. After that, all parameters are
described in detail (Section 5.1.1, “Parameters of the .IMG Command”). And finally the .IMG
commands and their characteristics are explained (Section 5.1.2, “The .IMG Command in Detail”).
Selection of .IMG commands
.IMG *nn znr snr att len [fieldtype]
.IMG *va znr snr att len [MAXLENGTH] [FONT=F nnn] [ROTATION=nnn]
.IMG znr snr att [len] 'daten' [FONT=F nnn] [ROTATION=nnn] [fieldtype]
.IMG {msg|Message} 'text' ['multimedia-datei']
.IMG BACKGROUND COLOR=color
.IMG BACKGROUND filename [STRETCHED|TILED|CENTERED]
.IMG BEVEL znr snr len high [LOWERED|RAISED] [fieldtype]
.IMG CHECKBOX *nn znr snr [len ] 'label ' [TRUE=text|FALSE=text] [Font=Fn] [fieldtype]
.IMG COMBOBOX *nn znr snr len high [name] [SORTED] [MAXLENGTH] [fieldtype]
.IMG COMBODDL *nn znr snr len high [name] [SORTED] [fieldtype]
.IMG CUR *nn
.IMG DATE *nn znr snr att len 'datum' [fieldtype] [bookmark=<'name'>]
.IMG DEFAULTORDER TRUE|FALSE
.IMG FONT F nnn 'fontname' size [STYLE=style] [COLOR=color]
.IMG IMAGE znr snr len high 'mm-datei' [STRETCHED].{BUTTONS|AUTOPLAY|ENDLESSPLAY} [fieldtype]
.IMG LISTBOX *nn znr snr len high [name] [SORTED] [fieldtype]
.IMG LISTITEM item
.IMG LISTEND
.IMG MLE * nn znr snr att len high zeilenanzahl [fieldtype]
.IMG PGM [d:] [\path] progname[.EXE|.COM] [par...]
.IMG PUSHBUTTON aid znr snr [len] [high] label [fieldtype]
.IMG ProcessCancel
.IMG RADIOBUTTON label [fieldtype]
.IMG RADIOGROUP *nn znr snr len high [columns] 'label ' [INDEX|TEXT] [Font=Fn] [fieldtype]
.IMG RADIOEND
.IMG znr snr attr 'Text' [Fn] [Rotation=xx] [FocusControl=*var]
M/TEXT Classic Commands 6.26 218

The .IMG Command for Model Dialogs
5.1.1 Parameters of the .IMG Command
| Parameter | Meaning                                    |     |
| --------- | ------------------------------------------ | --- |
| znr       | vertical position (line number or pixel)   |     |
| snr       | horizontal position (line number or pixel) |     |
*nn The entry field accepts the insertion for the local variable *nn.
*va The field displays the content of the local variable *va.
number of lines If a "multiple line entry field" is defined in the model dialog with .IMG MLE, then
the parameter <number of lines> indicates how many lines are reserved for the
entry.
label The field contains the character string transferred under labes as fixed text. The
string should be placed in inverted commas.
| fieldtype | Specifies a predefined field type. |     |
| --------- | ---------------------------------- | --- |
For more information see Section 1.38, “.FIELDTYPE Defining Role
Based Rights for Model Dialog Components”.
DEFAULTORDER Within the framework of the general properties of the model use this
parameter to define the sequence in which the tabulator jumps from one
element to the next in the model dialog:
TRUE: The variables will be processed from left to right and from top to bottom.
FALSE: The variables will be processed in the sequence of the .IMG commands.
CUR *nn The cursor is positioned in the entry field for the local variable *nn when you
open the model dialog. If this instruction is omitted, the default is *01.
{msg|Message} text You can replace the standard message „Please enter text“ with the user text
"text".
| aid | Function key to be executed (e.g. <F3>, <F11> etc). |     |
| --- | --------------------------------------------------- | --- |
DATE date You can enter the date format with this command. You can choose from the
following formats: „DD.MM.YY“, „DD.MM.YYYY“, „MM.DD.YY“, „MM.DD.YYYY“,
„YY.MM.DD“ or „YYYY.MM.DD“. If no date parameter is set explicitly M/TEXT will
use the setting in the configuration file.
Screen attribute for the fields defined with znr, snr and, if you use them, len or
Att
label.
|     | A=  | input field (default for local variables)         |
| --- | --- | ------------------------------------------------- |
|     | B=  | Blink                                             |
|     | C=  | Field not displayed in the model dialog.          |
|     | D=  | Dark, i.e. invisible (cannot be combined with S). |
|     | H=  | Highlighted                                       |
|     | J=  | B + U, Blink + Underline                          |
|     | K=  | B + R, Blink + Reversed Video                     |
  M= Modified, The field is considered modified even if no entry is made
in the model dialog.
  N= Numeric input field. You can only enter the numbers 0 to 9 with
thousands point, decimal point/comma, minus sign and the
commercial font.
  O= OutputFormat: For read only input fields this attribute defines
that the editor shows the value of the data model node in the pre-
defined output format.
  P= Protected: The entry field is protected and cannot be overwritten.
This attribute is useful when M/TEXT is called from applications,
and data from data bases which is intended for preparatory
processing needs to be displayed but not modified
M/TEXT Classic Commands 6.26 219

The .IMG Command for Model Dialogs
Parameter Meaning
1-7 Values for different colors, the exclamation mark (!) separates
foreground and background color, if it has been defined. The
model dialog only supports attributes A, C, G, P and S, all others
are ignored.
S= Display text for the model dialog which cannot be overwritten
(default for all fields except local variables); cannot be combined
with attribute D.
len Length of the element in columns or pixels.
MAXLENGTH Defines the maximum length for the input values in input fields, and combo
boxes that can be edited. If you do not specify any values, the value of the input
length will correspond to that specified in the len parameter.
high Height of the element in lines or pixels.
item List entry for list box constituents
label Text which appears in the element.
FocusControl=*var Optional parameter within the syntax of the label definition.
*var references to the edit field which should be assigned to the label.
With this parameter you define nemonics in labels. To do so insert '&' before a
character to set the character used in a shortcut to jump to a dialog field (for
example define label '&Phone' to have an associated edit field accessible using
keyboard shortcut 'Alt+P').
If you wish to include a '&' in the text of the label, enter the character twice so
that it is not mistaken for the symbol of an abbreviated entry of a command.
.IMG 103px 153px S7 '&Label1' focusControl=*01
.IMG *01 103px 197px A7 108px MAXLENGTH=0
defines one label with text 'Label1' and mnemonics 'L' and associated
edit field with variable *01.
text Text to be transferred to the model.
name Name of a section from the SERIE_M.INI or the WB.INI file.
This section tells you where to find data specified for a list box or combo-box.
columns Number of columns into which the radio buttons within a radio group are to be
arranged.
LOWERED Framed fields appear lowered into the surrounding surface.
RAISED Framed fields appear raised from the surrounding surface.
SORTED The constituent fields of a list or combo-box are displayed in alphabetical order.
TRUE= The subsequent text is used if the appropriate statement is marked in the
check-box.
FALSE= The subsequent text is used if the appropriate statement in the check-box is
not marked.
INDEX Serial number of the radio button, this is transferred to the model. Buttons are
numbered in ascending order from top to bottom and from left to right (see
tEXt).
MLE Defines a multiple line entry field.
FONT=Fnnn...... The FONT parameter allows you to define fonts for dialog texts. This instruction
´fontname´ must come before the label instruction so that a font is defined for the label.
The parameter F nnn is set automatically and increases by one with each newly
defined font for a label. The parameter can have the values F1 to F255. The
name of the font (fontname parameter) has to be enclosed in single quotation
marks and can have a maximum of 64 characters.
M/TEXT Classic Commands 6.26 220

The .IMG Command for Model Dialogs
Parameter Meaning
size Defines the font size for labels.
STYLE=style In the label definition, the following values are available for the optional
parameter STYLE: B(old), U(nderline) I(talic) and S(trikeOut). The desired values
can be entered in any order.
COLOR=color The following values are available for COLOR, also an optional parameter in the
label definition:
COLOR=clScrollbarKeywords on the Property Editor
COLOR=nVisual Basic Colors from 0 (black) to 15 (white)
COLOR=RGB(nnn,nnn,nnn) RGB colors in the form rgb (red, green, blue), where
the values for r, g and b go from 0 to 225.
ROTATION=nnn TrueType fonts can be rotated. The parameter nnn indicates the degree of
rotation and can have the value 0 to 359. 0 corresponds to the normal text
position. Rotation is anticlockwise.
BACKGROUND .IMG BACKGROUND designs the background for the model dialog.
multimedia-file Indicates the name of the multimedia file. The following file formats are
supported: BMP, ICO, ANI, WMF, EMF (expanded WMF format), JPG, JPEG, AVI,
WAV and MID.
These files have to be stored in the (referenced) project.
STRETCHED The optional parameter STRETCHED allows you to scale the integrated element
up or down. Otherwise, the element is inserted in the original size.
CENTERED The image integrated in the model dialog will be centred.
TILED The same image is placed side by side until the whole model dialog is filled.
BUTTONS BUTTONS allows the model user to use the multimedia control buttons.
AUTOPLAY AUTOPLAY means that, the multimedia element will automatically be played
through once.
ENDLESSPLAY ENDLESSPLAY means that the multimedia element will be played continuously
until stopped by the user.
TEXT The text, labeling the radio buttons within the radio group, is transferred to the
model (see INDEX).
bookmark='bookmark The optional parameter bookmark is added to the end of the .IMG command.
name' The Editor jumps to the position of the bookmark within the document as soon
as the dialog field comes into focus (<I 'bookmark name'<L>). (The bookmark
name has to be given in single quote marks!) This function can also be used for
hyperlinks.
This parameter is available for .IMG *nn (edit field), .IMG CHECKBOX, .IMG
MLE, .IMG LISTBOX, .IMG COMBODDL, .IMG COMBOBOX, .IMG RADIOGROUP
and .IMG DATE.
ProcessCancel=True| If the parameter is set to True, the code of the model will still be executed
False after clicking CANCEL in the dialog. The variable * MT-PFKEY receives the value
CANCEL, so that further processing can be specifically controlled by querying
the function key.
M/TEXT Classic Commands 6.26 221

The .IMG Command for Model Dialogs
5.1.2 The .IMG Command in Detail
5.1.2.1 .IMG BACKGROUND
The background of the model dialog can be designed via the control instruction .IMG
BACKGROUND. A background color can be defined with the parameter COLOR=color. Moreover,
you can insert a background image via the parameter 'filename', which indicates the name of
the image. The parameter STRETCHED enables the background image to be scaled up or down.
With CENTERED, the image is centered in the model dialog and with TILED, the same image is
repeated side by side until the whole model dialog is filled.
5.1.2.2 .IMG BEVEL
Use this control instruction to specify 3D effect-boxes in your model dialog. The framed
boxes will then appear raised (RAISED) from or sunken into the surrounding surface. The
accompanying parameters control the size and position of the box, as well as how it looks
(optional; default = LOWERED).
5.1.2.3 .IMG CHECKBOX
This control instruction allows you to generate a checkbox in your model dialog, in which a
user can use the mouse or the keyboard to mark whether or not a statement is correct for his
application. As parameters enter the variable number, the position and length of the check box
and the text that it is to be displayed.
You also have the option of specifying text with TRUE=text or FALSE=text, which is installed in a
model if it is marked (TRUE) or not marked (FALSE).
If the checkbox text is localized it corresponds to the document language.
You can either enter TRUE and FALSE together or leave both of them out. If you do not use
this option and you have marked the check box, an "X" will appear in the check box, if it is not
marked then the entry is blank.
5.1.2.4 .IMG COMBOBOX, .IMG COMBODDL
Use this control instruction to incorporate a combo-box in your model dialogs. A combo-box
initially shows only the first of the selection fields, but has a button with which you can display
the rest. There are two types of combo-box. In the first (.IMG COMBOBOX) you can manually
enter data; this is known as a combo-box. In the other (.IMG COMBODDL), which is known as
a drop-down list, you cannot. The parameters are the same as with the list box, including the
possibility to transfer lines of data from a file or from a data base.
When setting the size, the value you enter for the height of a combo-box specifies the
maximum number of lines which are to be displayed when the box is open. A combo-
box is limited to the lines of data which actually exist. If there are fewer than the height
M/TEXT Classic Commands 6.26 222

The .IMG Command for Model Dialogs
specification allows, the box will be correspondingly smaller, if there are more then the
specified number will be displayed and a scroll bar will appear at the edge of the box.
5.1.2.5 .IMG CUR
When the model dialog is opened, the cursor will be placed in the entry field of the local variable
*nn. If this control instruction is omitted, it will be placed by default, in *01.
5.1.2.6 .IMG DATE
This extended command specifies the date format. The command can contain any date/time
format.
For compatibility reasons, formats containing only days, months and years are not case-
sensitive. "DD.MM.YYYY" and "dd.mm.yyyy" are thus still formatted as "day, month,
year" although the correct format string would be "dd.MM.yyyy (see also https://
docs.oracle.com/javase/7/docs/api/java/text/SimpleDateFormat.html).
Formats containing letters other than d, m and y are case sensitive. e.g. m stands for
minute and M for month.
The "calendar selection element" in the model dialog reacts to the format by displaying the
date, time or both, depending on the setting. If the time format contains seconds, the selection
element also displays a field for this.
.DSC Data models:
.IMG DATE $D.dateAndTime 37px 128px A7 161px 'dd.MM.yyyy HH:mm'
.IMG DATE $D.time 88px 128px A7 137px 'HH:mm'
.IMG DATE $D.date 64px 128px A7 137px 'dd.MM.yyyy'
.DSC Local variables:
.IMG DATE *01 141px 127px A7 162px 'dd.MM.yyyy HH:mm:ss'
.IMG DATE *02 168px 127px A7 138px 'dd.MM.yyyy'
.IMG DATE *03 192px 128px A7 137px 'HH:mm'
5.1.2.7 .IMG DEFAULTORDER
Within the framework of the general properties of the model use this parameter to define the
sequence in which the tabulator jumps from one element to the next in the model dialog. The
values YES or NO can be set in the STANDARD TAB-ORDER field and the .IMG control instruction
extended by the TRUE or FALSE parameter. If you change the order in the variables list, this field
will automatically be set at NO.
5.1.2.8 .IMG FONT
Various fonts can be defined for dialog texts using .IMG FONT. The parameteres can be set
independently, parameters that are not set keep the default value.
This instruction has to be placed before the label instruction so that a font is defined for the
label.
.IMG FONT Fn ['fontname'] [size] [STYLE=style] [COLOR=clr]
M/TEXT Classic Commands 6.26 223

The .IMG Command for Model Dialogs
The parameter F nnn is set automatically and increases by one with each newly defined font for a
label. The parameter can have the values F1 to F255.
The name of the font (fontname parameter) has to be enclosed in single quotation marks and
can have a maximum of 64 characters.
size indicates the font size.
The following values are available for the optional parameter STYLE: B(old), U(nderline), I(talic)
and S(trikeOut). The desired values can be entered in any order.
The following values are available for COLOR which is also an optional parameter:
COLOR=clScrollbarKeywords on the Property Editor
COLOR=nVisual Basic colors from 0 (black) to 15 (white)
COLOR=RGB(nnn,nnn,nnn) RGB colors in the form rgb (red, green, blue), where the values for r, g
and b go from 0 to 225.
5.1.2.9 .IMG IMAGE
The control instruction .IMG IMAGE allows you to incorporate images and multimedia elements
in the model dialog. The following file formats are supported: BMP, ICO, ANI, WMF, EMF
(expanded WMF format), JPG, JPEG, AVI, WAV and MID. The optional parameter STRETCHED
enables the background image to be scaled up or down – otherwise, the image is inserted in
its original size. When incorporating multimedia elements, you have the additional optional
parameters BUTTONS, AUTOPLAY and ENDLESSPLAY are at your disposal:
• BUTTONS the model user to use the multimedia control buttons.
• AUTOPLAY the multimedia element will automatically be played through once and
• ENDLESSPLAY the multimedia element will be played until stopped by the user.
The 'multimedia file' parameter, which has to be enclosed in single quotation marks, indicates
the file name of the multimedia element. The file hast o be stored in the (referenced) project.
5.1.2.10 .IMG LISTBOX
Use this control instruction to create list boxes in which the user can select a certain line from a
list of lines using the mouse or the keyboard. In the appropriate parameters (see below) specify
the numbers of the variables which are to be filled and determine their size and position.
If you like you can also enter a name name which will be used within the SERIE_M.INI file to state
within an appropriate section "[EDITIMG.name]" where the data for the list box are located.
These data can originate either from an ASCII text file or via a BDE-responsive data base. You can
also add SORTED as an additional list box parameter: if this parameter is set, the fields in the list
box will be sorted alphabetically. If you do not wish to select the list box fields from a text file or
database, you should use the command .IMG LISTITEM.
When you are setting the size, remember that the height specification of the list box
is given in screen lines. The list box will always appear in this size, irrespective of how
many data lines it contains.
M/TEXT Classic Commands 6.26 224

The .IMG Command for Model Dialogs
5.1.2.11 .IMG LISTITEM
As mentioned above, this command covers the list box and the combo-box Use it to specify the
lines of data which will appear in these boxes. The command must follow immediately after the
.IMG LISTBOX, .IMG COMBOBOX or .IMG COMBODDL commands, otherwise they will not work.
If, for example, a different command comes first, .IMG LISTITEM is ignored. If there is a name
parameter in the combo-box/list box, access to the file or data base is switched off via the control
instruction .IMG LISTITEM.
5.1.2.12 .IMG LISTEND
Marks the end of the .IMG LISTITEM command.
5.1.2.13 .IMG MLE
A multiple line entry field can be defined in the model dialog using the control instruction .IMG
MLE *nn znr snr att len high <number of lines> [variablePerLine]. The user therefore has more
than one line/variable at his/her disposal for the text entry. The user simply enters the text
without having to manually switch to the next line in the field.
Per default the content of the MLE is stored in one variable. Without the VariablePerLine
parameter or with its value bein set to yes one variable is set for each line. The <number of
lines> parameter indicates how many lines/variables are available for the MLE. In this case
one variable is used for each line of the MLE. When defining the model dialog, make sure that
the variables reserved for the field are sequential. For example, if you define 4 lines for the
MLE (number of lines=4) and the first variable for the field is 05 (*nn), then make sure that
the variables *06, *07 and *08 are also free. The data will be saved in the local variables of the
modular lines.
Resist to set blanks between the variables in the code to just have one blank between
the variables in the document.
5.1.2.14 .IMG MSG
A spoken message can be issued with the command .IMG MSG 'multimedia file'. The multimedia
file has to be located in the (referenced) project.
You can use the message property in a model dialog as implemented in the command .IMG
MSG <message> to localize the message that is displayed when a dialog is opened. The language
versions are saved in the translation file.
5.1.2.15 .IMG PGM
With the.IMG PGM command, one or more programs can be called, data retrieved and inserted
in the model dialog even before the model dialog is opened. The parameters and way in which
the instruction works correspond to those of the command .PGM. Peculiarities include:
• The program call occurs immediately before the model dialog is opened.
M/TEXT Classic Commands 6.26 225

The .IMG Command for Model Dialogs
• The program call has to occur before all other .IMG commands.
• Several .IMG PGM commands can occur one after the other.
• Global and name variables are available.
• Local variables are only available if these are entered manually or via .DSC SET in the model
line. (90 local variables can now be filled via .DSC SET.) Variables can not be filled via .SET.
5.1.2.16 .IMG PUSHBUTTON
Use this command to incorporate pushbuttons in the model dialog. These are fields which
you can activate either via the mouse or the keyboard (eg for OK or close). The accompanying
parameters control which function key is executed, determine the size and position of the
pushbutton, and specify which text appears on the button.
Length and height specifications are optional. The default for height is 1 (line), the maximum
possible is 7. If you enter 0, the system will use the standard pushbutton height. If you do not
enter a length, this will be set automatically according to the text and the pushbutton will be
modified accordingly.
5.1.2.17 .IMG RADIOGROUP
You can use this command to generate a box for a group of radio buttons in your model dialog
and to lay down the appropriate selection criteria. Parameters are necessary to specify variable
number, position and size. Furthermore, you can specify the number of columns that the radio
buttons are to be arranged into (optional, default is 1), the text to be displayed as the title of
the box and finally, whether the current radio button number or the accompanying text is to be
transferred to the model (optional, default is current number).
5.1.2.18 .IMG RADIOBUTTON
Use this along with the .IMG LISTITEM command to set the individual radio buttons, only one
of which can be pressed (via mouse or keyboard) at any one time. .IMG RADIOBUTTON control
instructions are always based on the previously defined radio group. Any command entered
before .IMG RADIOBUTTON will be ignored. The radio buttons are numbered internally in the
order in which they were defined. If they are divided into various columns in the model dialog,
they will be numbered according to column and in ascending order from top to bottom.
5.1.2.19 .IMG RADIOEND
Marks the end of the .IMG RADIOBUTTON command.
M/TEXT Classic Commands 6.26 226

6. Commands to Generate Bar
Codes
This section shows how to generate barcodes.
6.1 Overview: M/TEXT Commands to
Generate Bar Codes
In M/TEXT, bar codes are generated using the .OCL BAR command.
The values of the commands are set as default values. These can be modified with the help of
the relevant .OCL BAR commands.
Bar codes are only output with the .OCL BAR END command.
6.1.1 .OCL BAR BEGIN
This command marks the beginning of a new bar code.
.OCL BAR BEGIN
M/TEXT Classic Commands 6.26 227

Commands to Generate Bar Codes
You can find an explanation of the supporting parameters for .OCL BAR BEGIN
described in Section 1.51, “.IMAGE Inserting an External resource”.
6.1.2 .OCL BAR CLRINV
.OCL BAR CLRINV= { 0 |1}
This command switches the colors of the output graphic (black/white).
Parameter Explanation
0 The graphic is normal.
1 The colors of the graphic are switched (black/white).
This functionality is supported only when using the KWBar barcode engine.
6.1.3 .OCL BAR CODE
.OCL BAR CODE= {ECC200|PDF417|CODE39|ITV25|CODE128|QR|EAN128|EAN13}
M/TEXT Classic Commands 6.26 228

Commands to Generate Bar Codes
This command defines the type of the bar code to be generated. At present, the values shown
above are available.
Parameter Explanation
ECC200 The data is encoded as a data matrix.
PDF417 The data is encoded as PDF417 code.
CODE39 A code39 is generated.
ITV25 An interleaved 2 from 5 is generated.
CODE128 A code128 is generated.
QR A QR is generated.
Additionally, only the .OCL BAR ERRORLEVEL parameter is
supported for QR.
EAN128 An EAN128 Code is generated.
EAN13 An EAN13 Code is generated.
6.1.4 .OCL BAR DATACOLUMNS
.OCL BAR DATACOLUMNS= dcols
Only applies to PDF417.
This command defines the number of columns for the PDF417 code. If this value is not given, it
will automatically be calculated when the character string is entered. Thus all the data remains
intact.
Parameter Explanation
dcols Numerical value from 1 to 30.
If both .OCL BAR DATACOLUMNS and .OCL BAR DATALINES are set, the PDF417 code
might be too big or too small for all the data to be encoded.
6.1.5 .OCL BAR DATALINES
.OCL BAR DATALINES= dlins
Applies only to PDF417.
This command has not been implemented yet.
This command determines the number of lines for the PDF417 code. If this value is not given, it
will automatically be calculated when the character string is entered. Thus all the data remains
intact.
M/TEXT Classic Commands 6.26 229

Commands to Generate Bar Codes
Parameter Explanation
dlins Numerical value from 3 to 90.
If .OCL BAR DATACOLUMNS and .OCL BAR DATALINES are set, the PDF417 code might
be too big or too small for all the data to be encoded.
6.1.6 .OCL BAR ENCODING
.OCL BAR ENCODING 0 |1|2|3|4
This command in the KWBAR module determines the degree of compression for data matrix ECC
200 and for code128. Various encoding methods can be used to compress the data in order to
minimize the symbol for a specific data type.
ECC 200
Parameter Explanation
0 (Default) Automatic
.OCL BAR ENCODING=0 is the same as .OCL BAR ENCODING=1 at the
moment.
If you prefer ASCII encoding, select the value 1 so as to avoid
problems in the future.
1 ASCII
This parameter is used to encode data that primarily contain ASCII
characters (0 – 127).
About 1 alphanumerical or 2 numerical characters are encoded per
byte.
Tip: Use ASCII to encode text, that contains upper-case and
lower-case letters, with or without figures and symbols.
All values (0 – 256) can be encoded with this parameter.
However, the values 128 - 256 are more optimally encoded
with parameter 4 (base 256).
2 C40 (not implemented yet)
This parameter is used to encode data that contains only numerical
characters and upper-case letters.
About 3 alphanumerical characters are encoded in 2 bytes.
3 Text (not implemented yet)
This parameter is used to encode data that contains mainly numerical
characters and lower-case letters.
About 3 alphanumerical characters are encoded in 2 bytes.
4 Base 256
This parameter is used to encode bytes, binary data and 8-bit values. It
works best for the binary values 128 – 256.
M/TEXT Classic Commands 6.26 230

Commands to Generate Bar Codes
Code128
Parameter Explanation
0 (Default) Automatic/dynamic
There is dynamic switching amongst the code sets A, B and C, so that
the smallest optimal bar code can be achieved for the input data.
Difference to value 4: If both code set A and code set B can be used,
code set B will be given priority.
1 Code set A
Character record A contains figures, upper-case letters, special
characters and ASCII control characters (e.g. line switch, tabulator…).
2 Code set B
Character record B can contain figures, all upper-case and lower-case
letters as well as special characters.
3 Code set C
Used specially for numerical requirements. Character record C assigns
100 value pairs from "00" to "99" to bar code templates.
4 Automatic/dynamic
There is dynamic switching amongst the code sets A, B and C, so that
the smallest optimal bar code can be achieved for the input data.
Difference to value 1
If both code set A and code set B can be used, code set A will
be given priority.
This functionality is supported only when using the KWBar barcode engine.
6.1.7 .OCL BAR END
.OCL BAR END
This command will output the bar code in the relevant graphic format and incorporate it in
the print output. At the same time, the values of the preceding .OCL BAR commands will be re-
initialized.
This command is crucial for the output of a bar code.
6.1.8 .OCL BAR ERRORLEVEL
.OCL BAR ERRORLEVEL= errl
This command indicates the level of the error correction.
M/TEXT Classic Commands 6.26 231

Commands to Generate Bar Codes
Parameter Explanation
errl Numerical value.
Default is 0 .
If this command is missing, the default value is used.
Data Matrix ECC 200
Not available for data matrix.
Code39
0 The generated code is not assigned additional control characters.
1 The generated code is assigned an additional control character.
Interleaved 2 from 5
Interleaved 2 from 5 has no error correction.
PDF417
0 No error correction.
1 to 8 PDF417 error correction level (cf. PDF417).
QR
0 L (~7% of the code and data can be restored)
1 M (~15% of the code and data can be restored)
2 Q (~25% of the code and data can be restored)
3 H (~30% of the code and data can be restored)
6.1.9 .OCL BAR INPUT
.OCL BAR INPUT= string
This command states the character string that is to be encoded as a bar code. The bar code can
contain several .OCL BAR INPUT commands.
For line feed and special characters, the code has to be entered in the usual M/TEXT
form: <A nn>
.OCL BAR INPUT=Name<A0D><A0A>
.OCL BAR INPUT=vorName
Parameter Explanation
string Character string that is to be encoded as a bar code.
The length and kind of the character string depend on the type of
the bar code a on the set parameters: The character string can be
M/TEXT Classic Commands 6.26 232

Commands to Generate Bar Codes
Parameter Explanation
numerical, alphanumerical or binary (alphanumerical with special
characters).
Data matrix ECC 200 Complete 8-bit ASCII from 0x01 to 0xFF.
Code39 Complete 7-bit ASCII from 0x01 to 0x7F.
Interleaved 2 from 5 Figures from 0 to 9; have to be an even number. They are encoded as
pairs.
PDF417 Lower ASCII from 0x20 (Space) to 0x7E (Dec. 126); TAB character (0x09)
and Enter characters (0x0A and 0x0D).
6.1.10 .OCL BAR ORI
.OCL BAR ORI= {0|1|2|3}
This command determines the degree of rotation of the graphic on the page.
Parameter Explanation
0 The graphic is not rotated.
1 The graphic is rotated by 90°.
2 The graphic is rotated by 180°.
3 The graphic is rotated by 270°.
6.1.11 .OCL BAR ORIINV
.OCL BAR ORIINV= {0|1}
This command mirrors the output graphic.
Parameter Explanation
0 The graphic is not mirrored.
1 The graphic is mirrored.
6.1.12 .OCL BAR POSITION
.OCL BAR POSITION= yyy,xxx
This command determines the absolute position of the bar code on the print page. The unit of
measurement corresponds to the M/GRAF unit, 1/100 millimeter.
Parameter Explanation
yyy Y position.
M/TEXT Classic Commands 6.26 233

Commands to Generate Bar Codes
Parameter Explanation
Default value is 0 .
xxx X position
Default value is 0 .
INLINE Barcode definition
Barcodes that contain this command are not printed immediately,
but rather can be referenced and printed at any other position in
the document. (see also the chapter "Inline Barcode Support" in the
manual 'M/TEXT Classic - Text administration').
6.1.13 .OCL BAR RESOLUTION
.OCL BAR RESOLUTION res
This command states the resolution of the output graphic in DPI.
Parameter Explanation
res When the value of the Tilesize remains the same, the graphic will
get bigger as the res-value decreases - and vice versa (cf. .OCL BAR
TILESIZEX and .OCL BAR TILESIZEY).
Default value is 75 .
6.1.14 .OCL BAR ROTATIONCOMPATIBILITY
.OCL BAR ROTATIONCOMPATIBILITY 0 | 1
This command configures whether the TILESIZEX parameter should always mean horizontal
direction and the TILESIZEY parameter should always mean vertical direction or whether the
meaning of these two values should depend on the rotation of barcode.
Parameter Explanation
0 The TILESIZEX/TILESIZEY values depend on the rotation of barcode. The
proportions are kept if the grafik was rotated via .OCL BAR ORI=1.
1 TILESIZEX always means horizontal direction and TILESIZEY always
means vertical direction.
6.1.15 .OCL BAR SIZE
.OCL BAR Size= dmsize
Only applies to the data matrix.
M/TEXT Classic Commands 6.26 234

Commands to Generate Bar Codes
The command determines the size of the data matrix.
Parameter Explanation
dmsize Numerical value:
• 0 = 10 x 10
• 1 = 12 x 12
• 2 = 14 x 14
• 3 = 16 x 16
• 4 = 18 x 18
• 5 = 20 x 20
• 6 = 22 x 22
• 7 = 24 x 24
• 8 = 26 x 26
• 24 = 8 x 18
• 26 = 12 x 26
-1 = the size is calculated automatically, based on the length of the
input string.
6.1.16 .OCL BAR TILESIZEX
.OCL BAR TILESIZEX= tlsx
This command states the tile size, in pixels, of the output graphic (size of the smallest black/white
boxes) on the X axis.
Parameter Explanation
tlsx Numerical value in pixels.
When the resolution stays the same, the graphic will get bigger as the
tlsx value increases.
Default value is 1 .
For the data matrix, the values for TILESIZEX and TILESIZEY have to be identical.
6.1.17 .OCL BAR TILESIZEY
.OCL BAR TILESIZEY= tlsy
This command states the tile size, in pixels, of the output graphic (size of the smallest black/white
boxes) on the Y axis.
M/TEXT Classic Commands 6.26 235

Commands to Generate Bar Codes
Parameter Explanation
tlsy Numerical value in pixels.
When the resolution stays the same, the graphic will get bigger as the
tlsy value increases.
Default value is 1 .
For the data matrix, the values for TILESIZEX and TILESIZEY have to be identical.
6.1.18 .OCL BAR TRANSPARENT
Specifies whether the background of the barcode should be transparent.
.OCL BAR TRANSPARENT= true|false
6.2 Commands to Generate Data Matrices
.OCL BAR BEGIN
.OCL BAR CODE=ECC200
.OCL BAR SIZE=dmsize
.OCL BAR RESOLUTION=res
.OCL BAR TILESIZEY=n
.OCL BAR TILESIZEX=n
.OCL BAR ORI=n
.OCL BAR ORIINV=n
.OCL BAR CLRINV=n
.OCL BAR POSITION=yyy,xxx
.OCL BAR ENCODING=n
.OCL BAR INPUT=string1
.OCL BAR INPUT=string2
.OCL BAR END
.OCL BAR BEGIN
.OCL BAR CODE=ECC200
.OCL BAR POSITION=2000,2000
.OCL BAR ENCODING=4
.OCL BAR INPUT=123456789012345678901234
….
.OCL BAR END
6.3 Commands to Generate PDF417
.OCL BAR BEGIN
.OCL BAR CODE=PDF417
.OCL BAR DATACOLUMNS=dcols
.OCL BAR DATALINES=dlins
.OCL BAR ERRORLEVEL=errl
.OCL BAR TILESIZEX=tlsx
.OCL BAR TILESIZEY=tlsy
.OCL BAR ORI=n
.OCL BAR ORIINV=n
M/TEXT Classic Commands 6.26 236

Commands to Generate Bar Codes
.OCL BAR CLRINV=n
.OCL BAR POSITION=yyy,xxx
.OCL BAR INPUT=string1
.OCL BAR INPUT=string2
.OCL BAR END
.OCL BAR BEGIN
.OCL BAR CODE=PDF417
.OCL BAR ERRORLEVEL=4
.OCL BAR POSITION=5000,3000
.OCL BAR INPUT=123456789012345678901234
….
.OCL BAR END
6.4 Commands to Generate Code39
.OCL BAR BEGIN
.OCL BAR CODE=CODE39
.OCL BAR ERRORLEVEL=errl
.OCL BAR CONTINUE=n
.OCL BAR RESOLUTION=res
.OCL BAR TILESIZEX=tlsx
.OCL BAR TILESIZEY=tlsy
.OCL BAR ORI=n
.OCL BAR ORIINV=n
.OCL BAR CLRINV=n
.OCL BAR POSITION=yyy,xxx
.OCL BAR INPUT=string1
.OCL BAR INPUT=string2
.OCL BAR END
.OCL BAR BEGIN
.OCL BAR CODE=CODE39
.OCL BAR ERRORLEVEL=1
.OCL BAR POSITION=5000,1000
.OCL BAR INPUT=0123456789
….
.OCL BAR END
6.5 Commands to Generate Interleaved 2
from 5
.OCL BAR BEGIN
.OCL BAR CODE=ITV25
.OCL BAR RESOLUTION=res
.OCL BAR TILESIZEX=tlsx
.OCL BAR TILESIZEY=tlsy
.OCL BAR ORI=n
.OCL BAR ORIINV=n
.OCL BAR CLRINV=n
.OCL BAR POSITION=yyy,xxx
.OCL BAR INPUT=string1
.OCL BAR INPUT=string2
.OCL BAR END
.OCL BAR BEGIN
.OCL BAR CODE=ITV25
.OCL BAR POSITION=1000,3000
.OCL BAR INPUT=0123456789
….
.OCL BAR END
M/TEXT Classic Commands 6.26 237

Commands to Generate Bar Codes
6.6 Commands to Generate Code128
.OCL BAR BEGIN
.OCL BAR CODE=CODE128
.OCL BAR RESOLUTION=res
.OCL BAR TILESIZEX=tlsx
.OCL BAR TILESIZEY=tlsy
.OCL BAR ORI=n
.OCL BAR ORIINV=n
.OCL BAR CLRINV=n
.OCL BAR POSITION=yyy,xxx
.OCL BAR ENCODING=n
.OCL BAR INPUT=string1
.OCL BAR INPUT=string2
.OCL BAR END
.OCL BAR BEGIN
.OCL BAR CODE=CODE128
.OCL BAR POSITION=2000,2000
.OCL BAR ENCODING=4
.OCL BAR INPUT=0123456789012345678901234
….
OCL BAR END
M/TEXT Classic Commands 6.26 238

7. M/TEXT Variables
7.1 What are Variables?
Variables are place holders for ever-changing data in the document,
• to which certain values can be actively assigned, or
• to which actual values are automatically assigned by the system.
Variables are used primarily in models where they are
• usually assigned values for the first time via entries in the model dialog or via interface by an
application,
• possibly changed and further processed via logical and/or mathematical operations, and
• then finally placed at the desired position in the document.
Variables are identified by the asterisk (*) which precedes them, followed by a
• 2-digit figure or
• any character string.
Variable names are not case-sensitive.
7.2 Types of Variables
M/TEXT differentiates between the following types of variables:
• Local variables that are available only within the current models (see Section 7.2.1, “Local
Variables”).
• Global Variables that within a document operate beyond model boundaries and can
transport data from one model to another (see Section 7.2.2, “Global Variables”).
The system variables *91-*99 and *MT-<variable name> are a special type of global variables.
They are assigned values by the system.
7.2.1 Local Variables
The first twenty variable of a model (*01 to *20) are local variables, which are available in the
current model. You can use the .MAX command to extend the number of local variables up to
*89.
Local variables can also be filled with a character string using the .DSC SET or .DSC
STG command (see Section 1.27, “.DSC SET Supplying Text to Local Variable” and
Section 1.28, “.DSC STG Supplying a Substring to Local Variable”).
M/TEXT Classic Commands 6.26 239

M/TEXT Variables
7.2.2 Global Variables
Within a document, these variables operate beyond model boundaries in that they can
transport data from one model to another. The content of a global variable is therefore available
throughout the document. The values assigned to them are mostly temporary and are often the
result of the logical and/or arithmetical processing of the contents of local variables.
7.2.2.1 The Global Variable’s Name
The names of global variables are freely defined by the user but the following specifics have to
be considered:
• The dollar sign ($) may not be used in name variables.
• The following characters serve as delimiters, means the end of a name variable character
string is identified by these characters: protected blank, blank, the tabulator key (<tab>) as well
as the following characters:
, * < > ) { [ ] } ! ? " + - : ; / % = ^ ' ` &
7.2.2.2 Formatting Global Variables
When formatting, the contents of the variables and the subsequent delimiters will be placed in
the text.
The dot has a special role among delimiters: it will only be placed in the text if it is followed by a
blank (as is the norm with typographic characters). If a character, not equal to a blank, is placed
after the dot, then the dot will not be output, because it then acts exclusively as the variable
name delimiter. Thus, name variables contents and text can be joined together perfectly.
If a dot has to be output between two name variables, then you would have to enter, for
example:
Date = *DD..*MM..*YY.
In this example, the first dot marks the end of the name of the name variable. This dot is
suppressed in the print output, because it is not followed by a blank (see above). The second dot
is therefore required in order that the first dot is output.
*MT- variables (all system variables and metadata) have to be separated by two dots.
7.2.2.3 Indexed Variables
Indexed variables are global variables with which data can be stored in an array. An integer index
is used to address and access the data.
The name of an indexed variable is made up of two parts, the name itself and the index. The
index can be a numerical value or a variable that was previously assigned a numerical value. The
index, written in brackets, can have maximum 6 characters.
M/TEXT Classic Commands 6.26 240

M/TEXT Variables
Example 1:
All the insured vehicles of a policyholder have to be specified in letters to that
policyholder. The number of insured vehicles varies from policyholder to policyholder.
The vehicle type is set in an indexed variable:
.SET *InsuredVehicle(1),car
.SET *InsuredVehicle(2),cycle
.SET *InsuredVehicle(3),van
Printout is in a loop in which output of all the assigned vehicles is ensured
.DSC Index initialisieren
.SET *index,1
.WHILE Not IsEmpty (*InsuredVehicle(*index))
*InsuredVehicle(*index)
.ADD *index,1
.END
Example 2:
In addition to the vehicle types, the type of insurance for each vehicle also has to be
specified. To assign the right type of insurance to the right vehicle, we use a combined
index. The first digit in the index stands for the vehicle type, the second digit for the
associated insurance type.
.SET *InsuredVehicle(1),car
.SET *InsuranceType(11),liability
.SET *InsuranceType(12),comprehensiveCover
.SET *InsuredVehicle(2),cycle
.SET *InsuranceType(21),liability
.SET *InsuranceType(22),partCover
.SET *InsuredVehicle(3),van
.SET *InsuranceType(31),liability
For the printout, we use an outer loop for the vehicle types and an inner loop for the
associated insurance types.
.DSC Initialize index for vehicle type
.SET *index,1
.DSC outer loop for listing the vehicle type
.WHILE Not IsEmpty (*InsuredVehicle(*index))
.DSC vehicle output
Fahrzeug: *InsuredVehicle(*index)
.DSC initialize index for insurance type
.SET *artindex,1
.DSC index for the insurance type and the current vehicle type
.DSC compilation of the index for the vehicle type and
.DSC the index for the insurance type
.SET *total index, *index, *type index
.DSC inner loop for associated insurance types
.WHILE not isEmpty (*InsuranceType(*total index))
*InsuranceType(*total index)
.DSC increment the index for the insurance type
.ADD *artindex,1
.DSC and compile the next insurance type for the
.DSC current vehicle type for output
.SET *total index,*index,*type index
.END
.DSC increment the index for the next vehicle type
.ADD *index,1
.END
M/TEXT Classic Commands 6.26 241

M/TEXT Variables
7.2.2.4 Summary of System Variables
System variables are global variables, which are assigned values by the system.
Whereas the values of the system variables *91 to *99 cannot be changed in principle, this is
possible in M/Workbench for the system variables whose names begin with * MT-. For example,
it might be meaningful to supply the *MT-FOLDER, *MT-USERNAME or * MT-DOCUMENT
variables with simulated values from the runtime environment for test purposes.
Exception is the *95 variable for labeling duplicates.
System variables can be transferred to another variable (local or global) via the .SET command.
System variables can be used directly in logical queries and can be used throughout the
document when formatting. All system variables can be displayed directly in model dialogs.
In procedures, only a few system variables are supported, namely *92, *93, *97,
*98, *MT-SDATE, *MT-TIME, *MT-TIMEX, *MT-DOCUMENT, *MT-FOLDER and *MT-
LOGINNAME.
The following table provides you with a summary of the system variables:
Summary of System Variables
Name Function
*90 System variable that can be filled withiin procedures.
The variable can be used to temporarily
set a parameter for the formatting of a
document. The parameter can be read out
during the formatting process but is not
persistently stored in the document.
For more information consult Section 2.21,
“SET Setting Parameters for Processing”.
*91 In support of the menu technology, these variables
for the model dialog contain the following cursor
positions: locations 1 - 3 contain the line position,
4 - 6 the column position of the first position in the
entry field.
Positions 7 - 50 are reserved.
*92 Position Content
01 - 08 Note: In M/Workbench the
default value "user" is set, in
M/TEXT the value is read from
M/USER.
09 - 16 Reserved
17 - 24 Time (hh:mm:ss) (see *MT-TIME
and *MT-TIMEX)
25 - 30 Operating system (coded)
31 Status of WBATCH switch:
E = explain mode (open model
dialog)
P = printing via destination
"preview".
M/TEXT Classic Commands 6.26 242

M/TEXT Variables
Summary of System Variables
| Name | Function |     |
| ---- | -------- | --- |
The print preview
and printing are
generated on locally
installed printers via this
destination.
T = Printing via all destinations
(different than preview)
2 = editing a document
|     | 32 - 34 | Formatting-run counter (see .EOJ |
| --- | ------- | -------------------------------- |
and *MT-FORMAT-COUNT)
|     | 35 - 42 | Not longer supported; replaced by |
| --- | ------- | --------------------------------- |
*MT-PRINTER variable.
|     | 43 – 44 | Code of employed keys: AID, 01 |
| --- | ------- | ------------------------------ |
to 24 for <F1> to <F24>, EN for
<ENTER>, the others are blank.
|     | 45 – 50                                     | Reserved |
| --- | ------------------------------------------- | -------- |
| *93 | folder name/directory name (see *MT-FOLDER) |          |
In M/Workbench the variable contains the
name of the current directory, in M/TEXT
the name of the current folder in the
following form: name name
| *94 | No longer supported                           |     |
| --- | --------------------------------------------- | --- |
| *95 | Duplicate label according to the .DUP command |     |
The variable *95 is the only system
variable which cannot be transferred
to another variable (local or global) via
the .SET command.
| *96 | Serial paragraph No. via control instructions .PAn |     |
| --- | -------------------------------------------------- | --- |
and .PNn (see *MT-BULLETVALUE)
| *97 | document name (see *MT-DOCUMENT) |     |
| --- | -------------------------------- | --- |
The variable *97 can be used in procedures.
| *98 | Machine date with 2-digit year number(see *MT- |     |
| --- | ---------------------------------------------- | --- |
SDATE).
The date format can be defined the
M/TEXT configuration file.
| *99 | Actual page number(see *MT-PAGENUM). |     |
| --- | ------------------------------------ | --- |
In footer models (.BOT) the variable *99
contains the page number of the following
page.
Do not use variables *99/*MT-PAGENUM
in the document body (i.e. outside header/
footer) in the code (.IF/.SET ...), as the
value may be wrong after a page break
(manual or automatic). It is always safe to
print the variables *99/*MT-PAGENUM.
| *MT-BASE | Name of the currently active base project (.BASE). |     |
| -------- | -------------------------------------------------- | --- |
*MT-BULLETVALUE The variable holds the value of last bullet or
numbering used within .PAR.
M/TEXT Classic Commands 6.26 243

M/TEXT Variables
Summary of System Variables
Name Function
*MT-DOCUMENT document name
*MT-FOLDER folder name/directory name
*MT-FOLDER(ind) folder name/directory name, in which ind defines
the depth of the structure (ind=1-n)
In M/Workbench the variable contains the
name of the current directory, in M/TEXT
the name of the current folder in the
following form: \name\name.
*MT-FORMAT-COUNT Formatting-run counter, which is set, when
formatting several times using the .EOJ command.
*MT-FRAGMENTS list of fragments that are listed under
the .FRAGMENT command
*MT-LOGINNAME Login ID
In M/Workbench the default value "user"
is set, in M/TEXT the value is read from
M/USER.
Metadata system variables There are different ways of spelling metadata and
they are also used in different situations:
• $Metadata.xxx can be used to read metadata
values and is supported by the code completion.
The code completion is not available
for automatically set attributes like
$Metadata.Editor.Freetext.Modified,
$Metadata.Editor.Models.Deleted,
$Metadata.Editor.Models.Inserted,
$Metadata.Editor.Models.Resolve,
$Metadata.ValidationState.
• *MT-Metadata.xxx is used to set metadata in
a .SET instruction.
$Metadata.Assignee assigned user (workflow)
*MT-metadata.Assignee
$Metadata.DocumentLanguage document language
*MT-metadata.DocumentLanguage
$Metadata.DefaultDocumentDescription default description for new documents in the
standard UI
*MT-metadata.Editor.DefaultDocumentDescription
$Metadata.DefaultDocumentName default name for new documents in the standard UI
*MT-metadata.Editor.DefaultDocumentName
*MT-metadata.Editor.Freetext.Modified system flag for modified freetext
*MT-metadata.Editor.Models.Deleted system flag for deleted models
*MT-metadata.Editor.Models.Inserted system flag for inserted models
*MT-metadata.Editor.Models.Resolved system flag for resolved models
$Metadata.GroupAssignee assigned user groups (workflow)
*MT-metadata.Editor.GroupAssignee
$Metadata.InitialDataBinding template used at document creation (binding)
*MT-metadata.Editor.InitialDataBinding
M/TEXT Classic Commands 6.26 244

M/TEXT Variables
Summary of System Variables
Name Function
$Metadata.State document state (workflow)
*MT-metadata.State
$Metadata.ValidationState document validation state
*MT-metadata.ValidationState
*MT-MODE model formatting mode
*MT-MODELNAME name of the current model
*MT-PAGECOUNT Total number of pages
*MT-PAGENUM has a valid value only
at the end of formatting. It is an implicit
‚delayed‘ variable: it can be printed
but not be used in any command (see
Section 7.5, “Place Holders for Variable
Values obtained through Formatting”). If
it is used in calculations or with an .SET
assignment, you will get an error message.
You can use the .SECTION attribut
pageNumberStart to reset the system
variables *MT-PAGENUM and *MT-
PAGECOUNT. Both variables start from 1.
*MT-PAGENUM Actual page number
In footer models (.BOT) the system
variable *MT-PAGENUM contains the
current page number and not the page
number of the following page (like variable
*99).
You can use the .SECTION attribut
pageNumberStart to reset the system
variables *MT-PAGENUM and *MT-
PAGECOUNT. Both variables start from 1.
Do not use variables *99/*MT-PAGENUM
in the document body (i.e. outside header/
footer) in the code (.IF/.SET ...), as the
value may be wrong after a page break
(manual or automatic). It is always safe to
print the variables *99/*MT-PAGENUM.
*MT-PFKEY Code of employed keys: AID, 01 to 24 for <F1> to
<F24>, EN for <ENTER>, the others are blank.
*MT-PRINTER Name of the destination which was used for
printing.
*MT-REGRESSIONTOOL Fix value for regression tests.
*MT-SDATE Machine date with 4-digit year number.
The date format can be defined the
M/TEXT configuration file.
*MT-SELECTED-PRINTER selected local printer
*MT-TIME Current system time (hh:mm)
*MT-TIMES Current system time (hh:mm:ss)
*MT-USERNAME User name/presentation name
M/TEXT Classic Commands 6.26 245

M/TEXT Variables
Summary of System Variables
Name Function
In M/Workbench the default value "user"
is set, in M/TEXT the value is read from
M/USER.
The system variables are available in M/Workbench and in M/TEXT. Please note that the following
variables do have different values in both environments:
• User data: *MT-LOGINNAME, *MT-USERNAME and *92 (position 1 – 8).
• Folder information: *MT-FOLDER und *93.
• Document name : *MT-DOCUMENT und *97
For testing purpose you can modify the values of the system variables *MT-<name> in
M/Workbench by using simulated values from runtime environment.
7.3 User Specific Information
M/USER data is provided via the default DataProviders $CurrentUser and $Users. The data can
be retrieved via the code completion with the prefix $ sign:
$CurrentUser.<xxx> retrieves information about the current user; $Users.<loginid><xxx>
retrieves information about the user with the <loginid> ID: the first name of the current user is
inserted using the $CurrentUser.firstName variable, the telephone number of the user with the
login-Id 1234 is inserted via $Users.1234.telephone.
These DataProvider variables only receive their valid contents during runtime and not in
M/Workbench.
7.4 DataProvider Functions
Use DataProvider functions to read information out of the DataProvider within a model or a
dynamic document template. The general syntax is:
M/TEXT Classic Commands 6.26 246

M/TEXT Variables
$dataprovider.funktion()
The DataProvider can be retrieved via the code completion.
The following functions are at your disposal:
• count(): supplies the number of sub-nodes of the current node
• instanceCount(): supplies the number of instances within repeat structures
• name():supplies the name of a node
• indexOf():supplies the instance of the current node
• indexOfInstance():supplies the instance of the current node within repeat structures
• get(<index>): supplies the value of the sub-node identified by <index>, whereby <index> is an
integer and the first sub-node that has the <index> value 0 (zero).
• instance(<index>): supplies the value of the instance identified by <index>, whereby <index> is
an integer and the first instance that has the <index> value 0 (zero).
• toOutputFormat(): returns the string defined in the output format for the data model node
• valueDescription(): returns the description of the data model node
The functions can be combined.
M/TEXT Classic Commands 6.26 247

M/TEXT Variables
| DataProvider Function | Result | Explanation |
| --------------------- | ------ | ----------- |
Counting instances and sub nodes
| $Portfolio.Stock.count() | 3   | The node Stock has 4 subnode |
| ------------------------ | --- | ---------------------------- |
$Portfolio.Stock.instanceCount() 6 The node Stock is repeated 4 times.
Printing node names and value descriptions
| $Portfolio.Address.ZIP.name() | ZIP | Name of the node |
| ----------------------------- | --- | ---------------- |
$Portfolio.Address.Gender.valueDescriptioMna()le Description of the value of the node.
The description can be added directly
for the validation type Value list of node.
With the validation type Value list of data
model nodes a description can be given
to the data model nodes themselves.
The localization of the value is based on
$Metadata. DocumentLanguage.
Asking for special instances
process elements in a loop over the 0 DEUTSCHE BANK Instance of 1. node=0
| Portfolio.Stock node: | AG NA O.N. |     |
| --------------------- | ---------- | --- |
Instance of 1. node=1
| $Stock.Name.indexOf() $Stock.Name | 1 5779,00 |     |
| --------------------------------- | --------- | --- |
Instance of 1. node=2
| $Stock.Rate.indexOf() $Stock.Rate | 2 30 |     |
| --------------------------------- | ---- | --- |
Instance of 1. node=0
| $Stock.Amount.indexOf() $Stock.Amount | 0 SAP AG O.N. |     |
| ------------------------------------- | ------------- | --- |
Instance of 1. node=1
1 3586,00
Instance of 1. node=2
2 50
…
…
| process elements in a loop over the | 0   | 1. instance of Stock |
| ----------------------------------- | --- | -------------------- |
Portfolio.Stock node:
|     | 1   | 2 instance of Stock |
| --- | --- | ------------------- |
$Stock.indexOfInstance()
|     | 2   | 3. instance of Stock |
| --- | --- | -------------------- |
Referencing special instances
$Portfolio.Stock.instance(1).Name SAP AG O.N. Value of node Name of the second
instance of Stock
$Portfolio.Stock.get(0) DEUTSCHE BANK AG Values of the 3 sub nodes of first instance
of Stock
| $Portfolio.Stock.get(1) | 5779,00 |     |
| ----------------------- | ------- | --- |
| $Portfolio.Stock.get(2) | 30      |     |
7.5 Place Holders for Variable Values
obtained through Formatting
As of Release 6.2, you will be able to define place holders for the print output that will be
replaced by the value of a variable after formatting. The last value that the variable receives
during formatting will be used.
In some cases, this function can replace re-formatting of a document using the .EOJ n command.
A place holder is defined in the following way:
*{placeholder,<symbolic value for the place holder>}
M/TEXT Classic Commands 6.26 248

M/TEXT Variables
Parameter Meaning
place holder Name of the place holder
<symbolic value for the The symbolic value for a place holder can consist of any combination of
place holder> symbols and letters. During formatting, the formatter uses precisely the
value stated here in order to reserve space for the actual value that will
become available only after the formatting process.
Once formatting has been completed, the formatter goes through the results of the formatting
process again and replaces the place holder with the value of the variable. The line holding the
place holder is thereby formatted again and it is ensured that the substitute value is inserted
perfectly in the previous and ensuing text. If the paragraph margins are disturbed by the inserted
value, a formatting error will arise.
A classic application for a place holder is the output of the entire page count of a document
(page 1 of 15), which is of course only known after formatting.
In the print output of the module, the place holder is defined in the following way:
page *99 of *{pagecount,88}
The *pagecount variable could be set in a header module:
.SET *pagecount,*99
After formatting, the *pagecount variable will hold the page number of the last page of the
document and the formatter replaces the place holder with this page number.
The place holder variables are intended for the output. A formatting error will be issued
if such a place holder variable is used at a position at which a variable is expected: .SET
*{A,99},text
If a place holder variable is used at a position at which a variable is expected, it will be
interpreted as text: .SET *X,*{A,99}. The output of *X would be *{A,99}.
M/TEXT Classic Commands 6.26 249

8. Annexe
8.1 Typographic Commands
Within the model designers code editor in M/Workbench you can use typographic commands to
emphasize or highlight individual characters, words, sentences, or paragraphs by marking the
part and select the typographical command via code completion (3 x space bar).
The following table lists the typographic functions supported by M/TEXT.
Typographical Commands
Command / Example Result
<F>bold<N> begin/end boldface
<U>underlined<G> begin/end underlinig
<K>italics<J> begin/end italics
<R>reverse<S> begin/end reverse video (white on black)
<C>striked out<D> begin/end striking out
<I>'bookmark name'<L> begin/end bookmarking
<H>superscript<T> begin/end superscript
<T>subscript<H> begin/end subscript
<P>protected text<Q> Beginning/end of a text that cannot be split up by a linebreak (protected text,
e.g. "Section 96 Paragraph 6 EStG")
<X>hidden text<Y> Beginning/end of a text that - depending on the definition of the used
destination - is shown or hidden in a document.
Please note the use of typographic commands in the following example:
.STYLE Normal font=(ARIAL,10)
.STYLE red color=red font=(ARIAL,10)
<P><style red>§ 269 SGB VI<style normal><Q>
Line break protection is not in use here. It is introduced with the <P> attribute, but
then immediately ended by <style red>, as style red does not make use of line break
protection. This is true for all other attributes (e.g. <F><style red>Section 269 SGB
VI<style normal><N>will not produce bolded text).
8.2 'Deprecated' Commands
All commands listed in this chapter are marked as deprecated by us.
These commands can still be used for compatibility reasons, but support has been
discontinued. This means that if they do not work as expected, no more adjustments
will be made.
In the description of the individual instructions, the first thing you will find is a note
about the new instruction that can replace the old one.
M/TEXT Classic Commands 6.26 250

Annexe
8.2.1 .ABS Setting up Paragraph Protection
Please use the .PAR command attributes Attribute keep and keepwithnext (see .PAR
Defining a New Paragraph).
The .ABS command defines paragraph protection. Use .ABS if you do not want a paragraph
to be divided at a page break. In addition, M/TEXT offers a retroactive paragraph protection
facility. This means that, not only will the protected paragraph be printed on the new page if it
cannot be printed in its entirety on the actual page, but a defined number of lines of the previous
paragraph will also be moved to the new page. With retroactive paragraph protection you can,
for instance, ensure that the closing formula of a letter does not appear on its own on a new
page
With the option automatic paragraph protection of the last line=2 in the environment table you
can archive – independent of the explicitly defined paragraph protection (.ABS) - that newer only
one single line of a continuous text mode paragraph (.STF/.STR) will appear on a new page but
that the preceding line will be written on the new page too.
.ABS nn [mm ]
.ABS BEGIN [ mm]
.ABS END
Parameter Meaning
nn Minimum number of lines (1 to 99) which must be available on the current
page.
The command .ABS must always be placed immediately before the paragraph
which you wish to keep intact.
mm If the .ABS command forces a page break, mm lines of the current page will be
put on the new page.
The parameter mm may not be greater than 12.
If you use retroactive paragraph protection (mm), take care that the
affected text lines do not contain a .COL command.
BEGIN | END The lines between ABS BEGIN and .ABS END are subject to paragraph
protection and will be printed out on the same page.
Columns and Paragraph Protection: Paragraph protection (.ABS) within columns (.COL) is
completely ignored. Within the paragraph protection with .ABS BEGIN and .ABS END you can
use columns on following conditions:
• The column must be defined in format 1 (.COL 1 n ... .COL 2 m ... .SYN).
• You can use only one column definition.
• There must be a further text line after the end of the column ( .SYN) and before the .ABS END.
(This line can contain a protected blank character.)
M/TEXT Classic Commands 6.26 251

Annexe
.ABS BEGIN
.COL 1 1
text
.COL 2 30
text
.SYN
text
.ABS END
Use the .SECTION command if you need more the 2 columns.
A maximum of 200 .ABS lines is processed in the buffer. An .ABS protected text should never be
longer than the page size defined via .PSZ.
Paragraph Protection in Combination with Different Fonts
Example 1: Paragraph Protection Regarding Different Line Heights
.PSZ 10 page break after 10 lines
.FON COURIER10,ON,92,100 line height is 100 (1/6 inch)
line 1
line 2
line 3
line 4
line 5
line 6
.FON COURIER6,ON,154,50 line height is 50, that means that the double number of lines
can be printed on the page
line 7
line 8
line 9
.ABS 6 the following 6 lines are kept together.
line 10
line 11
line 12
line 13
line 14
line 15
line 16
In the example above a page break is forced after line 9, because only 5 lines of the active font
COURIER6,ON,154,50 can be printed on this page. An .ABS 5 command would not force a page
break. The first page would end after line 14 regarding the .PSZ 10 command.
If the .ABS 6 command is followed by another change of font, this definition is not taken
into account.
Example 2: Paragraph Protection Regarding Different Line Height
.PSZ 10 page break after 10 lines
.FON COURIER10,ON,92,100 line height is 100 (1/6 inch)
line 1
M/TEXT Classic Commands 6.26 252

Annexe
Example 2: Paragraph Protection Regarding Different Line Height
line 2
line 3
line 4
line 5
line 6
.FON COURIER6,ON,154,50 line height is 50, that means that the double number of lines can be
printed on the page
line 7
line 8
line 9
.ABS 5 the following 5 lines are kept together.
line 10
.FON COURIER10,ON,92,100 line height is 100 (1/6 inch)
line 11
line 12
line 13
line 14
line 15
line 16
The .ABS 5 command in the second example does not force a page break. The active font is
COURIER6,ON,154,50 and thus 5 lines can be printed on the page. In fact the page break is done
after line 12 and not after line 14, because a font with greater line height is active after line 10.
8.2.2 .ANN Conditional Statement with Numeric
AND
Please use the .IF command (see .IF Defining a Logical Condition ).
The command .ANN expands a logical query introduced by the commands .IF, .IFN or .NOT by
adding a numeric condition.
.ANN *vax,co,number
.ANN *vax,co,*vay
This condition must be met for the query condition as a whole to be met. All .AND conditions
must be met for the condition as a whole to be met (i.e. to be true).
Parameter Meaning
*vax Variable whose content (number or blank) is compared to the actual value
number or the content of variable *vay based on the comparison operator co.
*vay Variable which contains the comparison operand: decimal or whole number..
number Comparison operand as actual value: decimal or whole number.
co Comparing operator:
M/TEXT Classic Commands 6.26 253

Annexe
Parameter Meaning
EQ (equal) GE (greater or e qual)GT (greater than)LT (l ess than)LE (l ess or e
qual)NE (not e qual) NH (not greater than)NL (not l ess than)
You cannot check for blanks with this command because it checks only numerically and
not alphanumerically. The value 'blank', when passed in a variable, is interpreted as the
number zero. Blank is not accepted as a directly specified parameter. This is also true
for the commands .IFN and .ORN.
A model may not exceed 195,000 logic lines.
8.2.3 .ARC Putting Meta Data to the MFD Document
Please use the .SECTION command (see .SECTION Defining a New Section ).
The .ARC command allows you to put the accompanying comment into the MFD document as
meta-information.
.ARC <description>
Parameter Meaning
<description> Comment of any length
In future releases, this meta-information will be evaluated if need be.
For more information see .KEY Putting Meta Data to the MFD Document.
8.2.4 .BOT Calling a Footer Model
Please use the .SECTION command (see .SECTION Defining a New Section ).
Use the .BOT command to define an in-line footer or to activate/deactivate a footer model.
.BOT
.BOT <#footer model>
.BOT START|END
.BOT EXIT <#footer model>
It is possible to call exactly one subsequent model with .BOT EXIT in the activated model.
Parameter Meaning
without parameter Deactivate footer model.
<#footer model> Name of the model which formats the footer. This model must be stored in the
project or in a referenced project.
M/TEXT Classic Commands 6.26 254

Annexe
Parameter Meaning
The model is activated at every page break and formats the footer of the
current page before the next page begins. The footer does not appear on the
last page.
Local variables are not allowed in footer models.
START This begins an in-line footer model. An in-line model is part of a document. The
lines which format the footer come after .BOT START.
END This ends an in-line footer model. You can have as many document lines as you
like after this command. The in-line model, which is ended by this command, is
activated at every subsequent page break. The footer does not appear on the
last page.
EXIT <#footer model> With the EXIT parameter, a subsequent model (<#footer model>) is called in
the footer model which will still be processed by .BOT. This could be a logo
which, once designed, can be incorporated in any number of documents, as
with Include files.
If you activate the footer model before the first page break, the footer can appear on the first
page. If the footer contains the page counter *99, then it already contains the page number of
the next page.
A footer model activated with .BOT remains in effect until the last page break. Thus the last page
of a printout does not get a footer, nor do documents which are only one page long. If you want
a footer on either of these pages, you must enter the footer model at the end of the document
as a normal model call.
You can, for example, change footers at any time by entering a new .BOT command with a
different footer model.
Any tabs within a footer model are executed separately from tabs in the raw text of a document,
as the latter continue working after a page break.
The best way to format the footer is to use the commands .CEN and .TAB as well as line tabs and
typographic commands.
Commands not permitted in footer models
.ABS .DBL .LAB .PGM
.ALI .COM .PRT
.BOT .ECK .LOC .PUT
.INC .MAX .SIZ .CHK
.ETX .MSG .IMG .COL
.COP .TXT .STK
.GOT .PNn .TOP .CON
.HYP .PAG .SYN .PAn
For more information see .TOP Calling a Model for Formatting a Header.
8.2.5 .BOX Drawing a Box around Text
Please use the .TABLE command (see .TABLE Defining a Table ).
M/TEXT Classic Commands 6.26 255

Annexe
The command .BOX creates a line mask (a box) and is particularly useful for designing tables.
.BOX c1 c2 c3 ... cnn
.BOX
.BOX END
Parameter Meaning
no parameter M/TEXT draws a horizontal line at the point in the text where the .BOX
command is entered. The vertical lines are extended down to meet the
horizontal line.
c1 c2 c3 ... c25 Column numbers where the vertical lines of the box will be drawn. At least two
column settings are required to form a box. If you enter only one, M/TEXT will
merely draw a single vertical line.
END This ends the box and draws the final horizontal line to close it. The vertical
lines come down to meet the line containing the command.
The box will be automatically closed off before the BOT model at each page break and
then reopened by the TOP model on the next page.
The command .BOX cancels any .STR or .STF command that comes before it, in a similar way to
.EST.
A box can contain fixed and/or continuous text, tabs and typographic instructions. If you are
editing text in two columns with .COL, you can have a box in each column.
A box created via .BOX may not be used above or within a table, nesting is not allowed.
8.2.6 .CEN Centering Text
Please use the .PAR command (see .PAR Defining a New Paragraph ).
Use the command .CEN to centre text on a particular column.
A line break will be produced within a centered paragraph if a line width has been defined in the
automatically generated .DSC GUI WRAP nn command (default: 70).
.CEN [nn]
.CEN {END|0}
Parameter Meaning
no parameter Centre text on column 35 (fixed text). If a .STF or .STR command has been
entered, the centering point is based on the margins it sets.
nn Column number for centering text (21 - 79).
{END|0} End centering.
You can use .CEN to centre all following lines of text (until .CEN END) on column nn. Always start
the text lines in column 1
M/TEXT Classic Commands 6.26 256

Annexe
The caret (^) is centered as a character not equal to blank. Any blanks, which are contained in the
text to be centered, are counted as part of the grand total of characters for centering.
Centering continues across page breaks. You can modify it with a new .CEN nn or end it with
.CEN END or a .STR, .STF or .TAB command .CEN does not affect a duplicate label in *95.
For more information see .DSC GUI WRAP Automatic Line Break with Centering.
8.2.7 .CLM Multiple Column Text Formatting
Please use the .SECTION command to create column formatting and the
command .PAR breakAfter/ breakBefore column to force a column break (see .SECTION
Defining a New Section and .PAR Defining a New Paragraph ).
The .CLM command marks the beginning of text that is to be formatted in several columns. This
multi-column text formatting ends with the .SYN command.
.CLM 1 <col1> <col2> …
CLM BREAK
Parameter Meaning
1 <col1> <col2> … The ensuing text will be formatted in several columns.
The first column will begin in column col1, the second in column col2…
The .CLM command allows up to 23 columns.
Values for column positions can be given in decimals, ie using the decimal
point.
.CLM 1 10.5 30.5 50.5
The number of lines in each column will be calculated automatically
and page breaks will also be automatically set. To ensure that
all columns begin at the same height, blanks (e.g. via .PAR
spacebefore=<nn><unit>) at the beginning of an automatically
generated continuation column will be ignored. In contrast, blanks
that are defined immediately after the .CLM command will be printed
out and in addition, determine the vertical starting position of the
continuation column.
The height of the lines varies according to the height of the font used.
BREAK The .CLM BREAK command forces a column break.
Restrictions
A page may be a maximum 3000 lines long. Memory size for .CLM lines is 32 768 Byte.
The commands .MOV und .COL are not allowed between .CLM and .SYN.
For more information see .SYN Ending the Formatting of Text in Columns.
M/TEXT Classic Commands 6.26 257

Annexe
8.2.8 .COL Formatting Text in Two Columns
Please use the SECTION command (see .SECTION Defining a New Section ).
The command .COL signals the beginning of the text which is to be formatted in two columns.
Use the command .SYN to end the two-column formatting
.COL 1 <col1> ((format 1))
.COL 2 <col2> ((format 1))
.COL 1 <col1 <col2 ((format 2))
Parameter Meaning
COL 1 <col1> The following text is formatted in column 1 from position <col1>.
COL 2 <col2> The following text is formatted in column 2 from position <col2>.
1 <col1> <col2> The following text is formatted in two columns. The first/second
column begins in position <col1>/<col2>.
The number of lines in each column will be calculated
automatically and page breaks will also be automatically set
To ensure that all columns begin at the same height, blanks
(e.g. via .PAR spacebefore=<nn><unit>) at the beginning
of an automatically generated continuation column will be
ignored. In contrast, blanks that are defined immediately
after the .CLM command will be printed out and in addition,
determine the vertical starting position of the continuation
column.
The height of the lines is the same in all columns and is determined by
the height of the largest character.
There are two ways in which you can use the command .COL to format text in two columns:
format 1: .COL 1 <col1> column 1 begins in position <col1> and
.COL 2 <col2> column 2 in position <col2>
format 2: .COL 1 <col1> <col2> column 1 begins in position <col1>, column 2 in position
<col2>
The two format 1 columns can contain differently formatted text. You could have fixed text with
tabs in column 1, and continuous text in column 2, or the other way round. Both columns can be
as long as you like, ie can contain as many lines as you like. The lines themselves can also be of
varying lengths, ie the columns can be of different widths.
Columns defined according to format 2 can also contain fixed and/or continuous text. Any
format 1 specifications are also valid here. In format 1 however, each column is separately
defined and structured, but in format 2, M/TEXT switches automatically from the first (left)
column to the second (right). The length of the two columns (ie the number of lines) is identical,
or there is a difference of at most one line. If this is the case then the left column is one line
longer
.BOX in columns is formatted correctly only if the column does not change.
Columns and Paragraph Protection: Paragraph protection ( .ABS) within columns ( .COL) is
completly ignored. Within the paragraph protection with .ABS BEGIN and .ABS END you can use
columns on following conditions:
M/TEXT Classic Commands 6.26 258

Annexe
• The column must be defined in format (.COL 1 <col1> … . COL 2 <col2> ... .SYN).
• You can define only one column definition.
• There must be a further text line after the end of the column (.SYN) and before the .ABS END.
(This line can contain a protected blank character.)
.ABS BEGIN
.COL 1 1
text
.COL 2 30
text
.SYN
text
.ABS END
For more information see .SYN Ending the Formatting of Text in Columns.
8.2.9 .COP Printing Multiple Copies of a Document
Please use the .SECTION command (see .SECTION Defining a New Section ).
Use the command .COP to specify how many complete copies of a document to print.
.COP nn
Parameter Meaning
nn Number of copies to be printed. You cannot enter zero for nn.
Use the command .COP and the parameter nn to specify how many complete copies of a
document to print..
For more information see .PRT Printing Multiple Copies of a Page.
8.2.10 .DBL Setting Line Spacing
The command .DBL sets the line advance at n lines. It takes effect from the first line after the
command .DBl, but only for F0 font.
.DBL <nn>
Parameter Meaning
values for <nn> Switch on ½-line advance
0.5
0,75 Switch on 0.75-line advance
1 Switch on 1-line advance (same as .DBL OFF)
M/TEXT Classic Commands 6.26 259

Annexe
Parameter Meaning
1.5 Switch on 1½-line advance
2 Switch on 2-line advance (same as .DBL ON)
2.5 Switch on 2½-line advance
3 Switch on 3-line advance.
3.5 Switch on 3½-line advance
4 Switch on 4-line advance.
1-line advance (single spacing) is the default for printing with M/TEXT. If you want to use anything
other than single spacing, use the command .DBL.
The commands .SIZ, .PSZ and .PAG and the variable *94 do not allow any other line advance
commands than .DBL ON. Therefore do not use .DBL commands with numeric values with the
commands below:
• .COL
• .SYN
The number of printed lines per page set with the command .PAG or .PSZ is not changed by a
.DBL command. If you specify, for example, double-spacing, the blank lines that M/TEXT adds
are counted as 'print lines'. Likewise with all other line advance settings, M/TEXT also counts the
blank lines as print lines and executes the page breaks accordingly, i.e. with fewer actual printed
lines per page.
8.2.11 .DSC GUI WRAP Automatic Line Break with
Centering
With the .DSC GUI WRAP nn command, an automatic line break will be produced within a
centered paragraph (.CEN) whenever the line width denoted by nn has been reached..
.DSC GUI WRAP nn
With the .DSC GUI WRAP nn command, an automatic line break will be produced within a
centered paragraph (.CEN) whenever the line width denoted by nn has been reached.
The centering point for .CEN nn and the column width for .DSC GUI WRAP nn can be set
on the rule. Default value for .DSC GUI WRAP nn is 70.
For more information see .CEN Centering Text.
8.2.12 .EST Beginning Fixed Text Editing
Please use the .PAR command (see .PAR Defining a New Paragraph ).
The command .EST ends continuous text formatting with .STR or .STF, defines the following text
as fixed text, and activates the most recent .TAB command.
M/TEXT Classic Commands 6.26 260

Annexe
.EST [nn]
Parameter Meaning
no parameter End stresm text formatting and begin fixed text. Cancel all margin settings.
nn If .EST is entered with the parameter nn, then the left margin of the lines
following .EST is moved nn spaces to the right. The indentation continues
to be effective across page breaks. It is cancelled when one of the following
commands is entered: .EST, .STF, .STR, .CEN, .TAB.
An active tab (command .TAB) cancels .EST nn. You must therefore cancel
any tabs that come before .EST nn by entering a .TAB command with no
parameters.
The text you enter after .EST is treated as fixed text; it is printed in the same form in which you
entered it in the document.
If you enter .EST 10, for example, the text following the command will be printed as fixed text
indented 10 spaces to the right of the preceding text. This continues until you cancel or alter the
setting with another .EST setting.
The command .EST activates any tabs (.TAB) that you have not already cancelled. To use .EST
therefore, you must first cancel any existing tabs by entering a .TAB with no parameters.
You cannot use .EST in header and footer models.
8.2.13 .GRF MGRAF FIX A0 A0
This command integrating graphics into forms has been replaced by the Url attribute of the
.IMAGE command.
For more information see Section 1.51, “.IMAGE Inserting an External resource”.
8.2.14 .GRF .SYM Drawing Symbols
The .SYM (SYMbol) command draws standard symbols. Here we are concerned with various
designed boxes and an EDP symbol for the print out list.
.GRF .SYM sym ycent/xcent [yhalf/xhalf]
A symbol is positioned centered; its extension along the Y and X-axes depends on the size of the
corresponding half-axle.
Parameter Meaning
sym Keyword parameter for each symbol:
BOXN = normal box, BOXS = shaded boxBOXD = double box, LIST = list symbol
ycent Y co-ordinate (positive) of the symbol centre.
xcent X co-ordinate (positive) of the symbol centre.
M/TEXT Classic Commands 6.26 261

Annexe
Parameter Meaning
yhalf Half-axle length (positive) of the symbol along the Y-axis.
If this value is missing, M/TEXT adopts 2.5 mm as default, unless it is contained in a
previous .SYM command, in which case the value is taken from there.
xhalf Half-axle length (positive) of the symbol along the X-axis.
If this value is missing, M/TEXT adopts 2.5 mm as default, unless it is contained in a
previous .SYM command, in which case the value is taken from there..
8.2.15 .GRF .TXW TEXT Position and Size
The functions of this command have been replaced by the .TCW command with the new
parameter character spacing and by the form element Textfield.
.GRF .TXW ypos/xpos[/angle] chigh/fwide
The .TXW (TeXt Window) command specifies character position and size in a text field.
Here, M/TEXT calculates character width so as to ensure maximum use of a text field, which
means that character width is dependent on the following text displayed with .TXL.
Parameter Meaning
ypos Y co-ordinate (positive) of the text position.
xpos X co-ordinate (positive) of the text position.
angle Rotation angle to the horizontal axle around the text position (0 to 360 or 0- to
360-). This instruction is only valid for the next text output.
Default is 0.
chigh Character height in 1/100 mm (positive).
Character height is the distance between the base line and the highest point of
the highest character. This instruction, once given, is valid and unchanged for all
subsequent .TXL instructions. Therefore, in the case of constant character size it
only has to be entered for the first time.
fwide Field width in 1/100 mm (positive) that a following text, displayed through the .TXL
instruction, is allowed to occupy.
We suggest working with .TXW instead of .TCW if the space a text line may occupy is
more important than a rigid character width.
8.2.16 .HYP Switching Hyphenation On/Off
Please use the .PAR command (see .PAR Defining a New Paragraph ).
The command .HYP activates or deactivates automatic hyphenation in text formatted with
.STF or .STR. You can also use .HYP to activate hyphenation based on the rules of a particular
language.
Hyphenation is based on the new rules of the Spelling Reform.
M/TEXT Classic Commands 6.26 262

Annexe
.HYP ON|OFF
.HYP lng
Parameter Meaning
ON Switch on hyphenation.
OFF Switch off hyphenation.
lng Language whose rules control the hyphenation.
Valid entries for lng are: CZE (Czech), DAN (Danish), DUT (Dutch), ENG (English),
FRA (French), GER (German), ITA (Italian), NOR (Norwegian), POR (Portuguese),
SPA (Spanisch), SWE (Swedish), POL (Polish) und FLA (Flemish).
You can change languages whenever you like within a document.
The command .HYP lng is also interpreted by M/SPELL. If for example
the english language is selected for the GUI then also the english spell
checking is activated. But, if for a special section in the document
the german hyphenation is defined via .HYP ger, this section will be
checked by M/SPELL in German.
Continuous text formatting with or without right-justified margins is retained after the
hyphenation function is switched off; words are simply no longer divided at line breaks.
If you want a word to be divided in a particular way in continuous text, or if you want to prevent
its being divided at all, use the M/TEXT control character 'underscore'.
If there are instances where the automatic hyphenation function divides words incorrectly, you
can enter the correct hyphenation in the M/SPELL exception table.
For more information see the manual "M/TEXT Classic - Text administration".
8.2.17 .IF Alphanumeric Relation Condition
Please use the .IF command (see .IF Defining a Logical Condition ).
The .IF command introduces a logical query with an alphanumeric condition. It compares the
content of a variable to the content of another variable or to an actual value (a string of up to 50
characters) according to the specified comparing operator.
The initial condition (.IF, .IFN or .NOT) can be expanded with a condition introduced by the .AND
command. This condition in the form of an alphanumerical comparison also has to be fulfilled if
the entire condition has to be fulfilled.
The .OR command expands a logical relation condition, which has been introduced or expanded
by an .IF, .IFN, .NOT, .AND or .ANN command, by an alternative alphanumerical relation
condition..
.IF|.AND|.OR *vax,co,c|*vay
. ELS
. END
M/TEXT Classic Commands 6.26 263

Annexe
The initial condition can be expanded with conditions introduced by the commands .OR or .ORN,
or leftd to conditions specified by the commands .AND or .ANN. The .END command has to end
a query.
If the condition as a whole is met (ie is true), M/TEXT continues with the document line following
the command which carried out the expansion. If the condition is not met, it goes to the
alternative introduced by the .ELS command. If there is no alternative, it goes on to the
document line, which follows the .END command, which ends the query
Parameter Meaning
*vax Variable whose content (character sequence) is compared with the actual value
c... or the content of the variable *vay according to the comparing operator co.
*vay Variable that contains an operand in the form of a character sequence.
c Alphanumeric comparison operand as a direct value – character sequence of
numbers, letters, and/or special characters.
co Comparing operator:
EQ (equal) GE (greater or equal)GT (greater than)LT (less than)LE (less or
equal)NE (not equal) NH (not greater than)NL (not less than)
8.2.18 .IFN Logische Abfrage, numerisch
Please use the .IF command (see .IF Defining a Logical Condition ).
The.IFN command introduces a logical query with a numeric comparing condition. It compares
the content of a variable to that of another variable or to a direct value (decimal or whole
number), according to the specified comparing operator.
The .ANN command expands a logical query, which has been introduced by an .IF, .IFN or .NOT
command, by an additional numerical AND-condition. This condition in the form of a numerical
comparison also has to be fulfilled if the entire condition has to be fulfilled.
The .ORN command expands a logical relation condition, which has been introduced or
expanded by an .IF, .IFN, .NOT, .AND or .ANN command, by an alternative numerical relation
condition.
You can not check for blanks using the .IFN, .ANN and .ORN commands because these
commands only check numerically and not alphanumerically. The value blank, which
has been transferred in a variable, will be interpreted as a numerical zero. A blank given
as a directly assigned parameter will be rejected.
.IFN|.ANN|.ORN *vax,co,number|*vay
. ELS
. END
The initial condition can be expanded with conditions introduced by the commands .OR or .ORN,
or leftd to conditions specified by the commands .AND or .ANN. The .END command has to end
a query.
If the condition as a whole is met (ie is true), M/TEXT continues with the document line following
the command which carried out the expansion. If the condition is not met, it goes to the
alternative specified by the.ELS command. If there is no alternative, it goes on to the document
line, which follows the .END command, which ends the query.
M/TEXT Classic Commands 6.26 264

Annexe
Parameter Meaning
*vax Variable whose content is numerically compared with the actual value number
or with the content of the variable *vay (decimal or whole number) according
to the comparing operator co.
*vay Variable that contains the comparing operand (decimal or whole number).
number Numeric operand as an actual value (decimal or whole number).
co Comparing operator:
EQ (equal) GE (greater or equal)GT (greater than)LT (less than)LE (less or
equal)NE (not equal) NH (not greater than)NL (not less than)
8.2.19 .LIN Specifying a Starting Line for Printing
From now on, the TopDistance parameter of the .PAR instruction should be used (see
Defining the parameters ).
The command .LIN prints the following text on line <nnn> by filling the lines between any
previous text and line <nnn> with blank lines.
.LIN <nnn>
Parameter Meaning
<nnn> Line number of the page where printing will begin (<nnn> = 1 - 200), whereas
a line is defined as 1/6 inch. This corresponds to a font with 10 points and
without line distance.
The coordinates of the first line (.LIN 1) depend on the print area of the printer,
as well as on the <default-text-offset top="nnnnn mpt"/> setting in the M/TEXT
mtext.conf.xml configuration file.
The command .LIN is useful where text needs to begin at a certain line on a page, irrespective of
what has been printed previously, for example in headers and footers, with standardized printer
paper, or for entries on forms.
.LIN does not cancel commands previously entered for formatting purposes in the document,
e.g. .CEN, .HYP, .STR, .STF or .TAB; these continue to work from line <nnn>.
The upper limit on <nnn> in a .LIN command is set by the parameter <nnn> in a .PSZ or .SIZ
command in the document. This upper limit can be increased if necessary.
If, when formatting, the number of the line, which contains .LIN, is smaller than the line number
specified in .LIN, then .LIN is not executed.
8.2.20 .LOC Number of Local Variables in the Model
Dialog
The .MAX command now also covers the .LOC functions (see .MAX Limiting Insertions in
a Model Dialog ).
Use the command .LOC to set the maximum number of local variables for a model dialog.
M/TEXT Classic Commands 6.26 265

Annexe
.LOC *nn
.LOC must come before .MAX and can only be used in a model dialog designed with .IMG. Both
commands .LOC and .MAX must come before the .IMG commands.
Parameter Meaning
*nn Maximum number of local variables (01 - 90) that you can specify in .MAX.
8.2.21 .MOV Define Text Frames
Please use the .TEXTFRAME command (see .TEXTFRAME Defining a Textframe ).
The .MOV command allows you to position text fields/text frames anywhere on a page.
.MOV [A]<posy> [A]<posx >
.MOV
The top left corner of a text field is given by the <posy> and <posx> parameters. The size of the
text field automatically depends on the content
Parameter Meaning
<posx> <posy> Left /top corner of the text field in M/GRAF units (1/100 mm) with relative
positioning, referring to the last point in the document at which printing
started.
The size of the text field is automatically calculated depending on the content.
A<posx> A<posy> Left/ top corner of the text field in M/GRAF units (1/100 mm) with absolute
positioning.
The size of the text field is automatically calculated depending on the content.
.MOV Ends the text field and all given formatting commands within the text filed.
With further formatting, M/TEXT then orientates itself around the printing point
in the document that was active before the text field command.
All formatting commands are valid only in the current text field. This means, that e.g. the .FON
command has to be defined in each text field even if you use always the same font.
• To display one or more text frames on a single sheet, at least one blank line or one
text line in printer font within the command sequence is necessary for printing to be
possible.
• If a text field goes beyond a page break it might make sense to insert a pagesize
command and, thus, to adapt the standard pagesize individually.
.MOV A1000 A1000
.PSZ 200
[...]
.MOV
The .COL, .CLM and .SYN commands may not be used within a text field.
M/TEXT Classic Commands 6.26 266

Annexe
8.2.22 .NOT Alphanumeric Comparison Condition
Please use the .IF command (see .IF Defining a Logical Condition ).
The .NOT command introduces a logical query with an alphanumeric comparison condition.
.NOT *vax,co,value...
.NOT *vax,co,*vay
It compares an alphanumeric character string in one variable either with the character string in
another variable or with a directly specified value for non-agreement. A comparison operator
specifies the type of comparison.
The condition introduced by .NOT can be expanded by other conditions using AND and/or OR,
whereby AND is a stronger connector than OR. These conditions have to be written one after the
other in one row.
If the whole condition is met (= true), processing continues with the line that follows the last
expanding command. Otherwise, processing continues with the alternative following .ELS, or, if
no alternative is available, the line following the .END command that closes the query
Parameter Meaning
*vax Variable whose content (character sequence) is compared with the direct value
value or with the content of the variable *vay. The alphanumeric comparison is
based on the comparison operator co.
*vay Variable which contains the comparison operand in the form of a character
sequence
value Alphanumeric comparison operand as a direct value (character string with
numbers, letters and/or special characters).
co Comparing operator:
EQ (equal) GE (greater or equal)GT (greater than)LT (less than)LE (less or
equal)NE (not equal) NH (not greater than)NL (not less than)
8.2.23 .OCL Controlling the Printer
Use the.OCL command to control the printer output and the printer itself in various ways.
8.2.23.1 Online Printing Function
The function described below is exclusively concerned with online printing.
Parameter Meaning
((n)) The current sheet is taken from bin n (1 - 6). This is only of use for printers
that have single sheet feed and multiple sheeters. The command for sheeter
control must be on the relevant page. If you omit .OCL ((1)), the sheets will
automatically be taken from sheeter 1.
M/TEXT Classic Commands 6.26 267

Annexe
8.2.23.2 Formatting Functions (Preview)
Please use the .SECTION command (see .SECTION Defining a New Section ).
The .OCL -WPS- .ORI {LANDSCAPE|PORTRAIT} caommand allows you to switch between portrait
and landscape format in both the M/TEXT preview and in the printout under Windows..
In the M/TEXT Editor preview the page width is automatically calculated. The page
length has to be defined with a .PSZ command. (The Default for Courier,12 is 45.)
The command is always valid for the whole side until a different format is selected on the
following page.
8.2.24 .OCL Page Layout Functions
Please use the .SECTION command (see .SECTION Defining a New Section ). While
replacing the commands please note that .SECTION usually refers to the pages to come
and thus has to be set before the page break.
The .OCL PAGE_CONTROL ... command offers possibilities to describe a document page and to
control printing depending on the document – and not as in former versions depending an the
printer.
1) Commands, which affect the whole document
• .OCL PAGE_CONTROL PAGE_POSX=<nn>
• .OCL PAGE_CONTROL PAGE_POSY=<nn>
• .OCL PAGE_CONTROL COPY=<nn>
• .OCL PAGE_CONTROL COLLATE=YES|NO
2) Commands, which are active from current page till end of the document or till next
occurence of the same command
• .OCL PAGE_CONTROL TEXT_OFFSET_X=<nn>
• .OCL PAGE_CONTROL TEXT_OFFSET_Y=<nn>
• .OCL PAGE_CONTROL DUPLEX_MODE=SIMPLEX|DUPLEX_SHORT_EDGE|…
… DUPLEX_LONG_EDGE
• .OCL PAGE_CONTROL OUTPUT_TRAY=<logischer Name>
• .OCL PAGE_CONTROL PAGE_SIZE=A2|A3|A4|A5|LETTER|LEGAL|…
• .OCL PAGE_CONTROL ORIENTATION=PORTRAIT|LANDSCAPE|REVERSE_PORTRAIT|…
…REVERSE_LANDSCAPE
• .OCL PAGE_CONTROL PAPER_SOURCE=<logischer Name>
3) Commands, which affect current page only
• .OCL PAGE_CONTROL PAGE_COPY=<nn>
• .OCL PAGE_CONTROL PAGE_SIDE=FRONT|BACK|NEXT
M/TEXT Classic Commands 6.26 268

Annexe
Parameter Meaning
Commands, which affect the whole document
PAGE_POSX=nn Defines the starting position of the logical page on the paper (for text
and graphic) in MGRAF units (1/100 mm).
PAGE_POSY=nn
This instruction overwrites the following entry in the M/TEXT
configuration file mtext.conf.xml:
<destinations>
<page-pos left="nn" top="nn" />.
This page-pos entry in the configuration file can be defined
for each printer so that documents can be printed out
identically on all printers despite different printer starting
points.
COPY=nn This entry defines the number of copies of the whole document.
This command replaces the .COP nn command.
COLLATE=YES|NO • YES : The copies are sorted (1,2,3...1,2,3 ...)
• NO: The copies are not sorted (1,1,1...2,2,2 ...)
Commands, which are activ from current page till end of the document or till next occurence of the
same command.
TEXT_OFFSET_X=nn This entry defines the displacement of text (and graphics which are
positioned relatively) from the zero point in MGRAF units (1/100 mm).
TEXT_OFFSET_Y=nn
The .OCL PAGE_CONTROL TEXT_OFFSET… instruction overwrites the
following entry in the M/TEXT configuration file mtext.conf.xml:
<global>
<default-text-offset left="nn" top="nn"/>
The entry in the configuration file replaces the Shifttop
and Shiftstd entries of the „old“ M/TEXT printer table
and ensures compatibility with documents in which
this definition has been incorporated. We recommend
that you use the .OCL TEXT_OFFSET control instruction
in new documents. Enter this control instruction in the
#DOCUMENT_DEFAULTS module to ensure a central setting
for shifting text and shifting relatively positioned graphics in
the X and Y directions from point zero.
The TEXT_OFFSET_X=nn command replaces the .POS
command.
DUPLEX_MODE=SIMPLEX| • SIMPLEX: printing simplex
......DUPLEX_SHORT_EDGE| • DUPLEX_SHORT_EDGE: short edge binding duplex wenden
......DUPLEX_LONG_EDGE • DUPLEX_LONG_EDGE: long edge binding duplex
The M/OMS client interprets both the .OCL PAGE_CONTROL
DUPLEX_MODE and .OCL MSPLIT PRINTMODE commands.
In case both commands have been set by accident for one
and the same document, the .OCL MSPLIT PRINTMODE
command will take precedence. We recommend that you use
the .OCL PAGE_CONTROL DUPLEX_MODE command.
If the duplex mode has been activated, you can use the OCL
PAGE_CONTROL PAGE_SIDE command to print out a single
page on the front or reverse side of a sheet.
M/TEXT Classic Commands 6.26 269

Annexe
Parameter Meaning
OUTPUT_TRAY=<logical name> This entry selects the upper or lower printer output tray.
In the M/TEXT configuration file mtext.conf.xml, a mapping for the
logical name has to take place via the <output-trays> element in the
renderer configuration.
The actual name of the output printer tray can depend on
the output format or even on the printer used. It should
therefore be possible to use different <output-trays>
configurations for two destinations with the same renderer.
Example for PCL
<renderer:output-trays>
<renderer:output-tray name="UPPER">1
</renderer:output-tray>
<renderer:output-tray name="LOWER">2
</renderer:output-tray>
</renderer:output-trays>
Example for PostScript:
<renderer:output-trays>
<renderer:output-tray name="UPPER">…
…(TOP OUTPUT BIN)</renderer:output-tray>
<renderer:output-tray name="LOWER">…
…(LEFT OUTPUT BIN)</renderer:output-tray>
</renderer:output-trays>
For the definition of the input tray see .OCL PAGE_CONTROL
PAPER_SOURCE.
PAGE_SIZE=A2|A3|A4|A5| There are the following standard predefined page sizes:
LETTER|
• A2
...LEGAL
• A3
• A4
• A5
• …
The definition of a physical sheet size also implicitly determines the
print area on the sheet, i.e. the number of lines to be printed. The print
area is calculated in the following way:
<physical sheet height> – 2.033 inches
Example for A4 (Default)
inch: 11,693 – 2,033 = 9,66 cm: 29,7 – 5,2 = 24,5
A print area of 9.66 inches or 24.5 cm corresponds to 58
lines with a line height of 1/6 inch.
The default A4 will be set if neither .PSZ nor .OCL
PAGE_CONTROL PAGE_SIZE are defined.
Example for A5
8,3 inch – 2,033 inch = 6,267 inch
A print area of 6,267 inches corresponds to 38 Zeilen lines
with a line height of 1/6 inch.
M/TEXT Classic Commands 6.26 270

Annexe
Parameter Meaning
Restriction under PCL
The B5 and C5 formats are not supported by the
PCL renderer.
If you state a paper size that is not supported, the
paper size will automatically be set Legal.
ORIENTATION=...PORTRAIT| This entry defines the orientation of the page.
LANDSCAPE|
• PORTRAIT: portrait format
...REVERSE_PORTRAIT|
• LANDSCAPE: landscape format
...REVERSE_LANDSCAPE
• REVERSE_PORTRAIT: reversed portrait format (turned by 180°)
• REVERSE_LANDSCAPE: reversed landscape format (turned by 180°)
Note:
This command replaces the .OCL -WPS- .ORI
LANDSCAPE|PORTRAIT command.
PAPER_SOURCE==<logical name> This entry selects the printer input tray.
In the M/TEXT configuration file mtext.conf.xml, a mapping for this
logical name has to take place via the <paper-sources> element in the
renderer configuration.
The actual name of the paper source tray can depend on
the output format or even on the printer used. It should
therefore be possible to use different <paper-sources>
configurations for two destinations with the same renderer.
Example for PCL
<renderer:paper-sources> <renderer:paper-source name="1">0</
renderer:paper-source> <renderer:paper-source name="2">1</
renderer:paper-source></renderer:paper-sources>
Example for PostScript
The actual names of the paper source trays for a PostScript printer are
lodged in a PPD file which is announced to the renderer:
<renderer:ppd-file><path/name>.PPD</renderer:ppd-file>
<renderer:paper-sources> <renderer:paper-source
name="1">PF310A</renderer:paper-source></renderer:paper-
sources>
This command replaces the .OCL (( x )) command.
Commands for the current page
PAGE_COPY=nn This entry defines the number of copies of the special page of the
document.
This command replaces the .PRT nn command.
M/TEXT Classic Commands 6.26 271

Annexe
| Parameter | Meaning |     |     |
| --------- | ------- | --- | --- |
PAGE_SIDE=FRONT|BACK|NEXT Duplex printing hast o be switched on (.OCL PAGE_CONTROL
DUPLEX_MODE).
FRONT: current page side is front
BACK: current page side is back
NEXT: next page (normal behaviour, opposite of last page side)
Implementation of the. OCL PAGE_CONTROL Command
| Command | PDF TIF | Post- PCL | AFP Local print, |
| ------- | ------- | --------- | ---------------- |
Script Editor, Preview
| .OCL PAGE_CONTROL…PAGE_POSX | yes yes | yes yes | yes yes |
| --------------------------- | ------- | ------- | ------- |
| .OCL PAGE_CONTROL…PAGE_POSY | yes yes | yes yes | yes yes |
| .OCL PAGE_CONTROL...COPY    |         | yes yes | yes yes |
| .OCL PAGE_CONTROL...COLLATE |         | yes yes | yes yes |
| .OCL                        | yes yes | yes yes | yes yes |
PAGE_CONTROL...TEXT_OFFSET_X…
TEXT_OFFSET_Y
| .OCL |     | yes yes | yes yes |
| ---- | --- | ------- | ------- |
PAGE_CONTROL ...DUPLEX_MODE
| .OCL PAGE_CONTROL...OUTPUT_TRAY |         | yes yes | yes     |
| ------------------------------- | ------- | ------- | ------- |
| .OCL PAGE_CONTROL...PAGE_SIZE   | yes yes | yes yes | yes yes |
| .OCL PAGE_CONTROL...ORIENTATION | yes yes | yes yes | yes yes |
| .OCL                            |         | yes yes | yes yes |
PAGE_CONTROL...PAPER_SOURCE
| .OCL PAGE_CONTROL...PAGE_COPY |     | yes yes | yes   |
| ----------------------------- | --- | ------- | ----- |
| .OCL PAGE_CONTROL...PAGE_SIDE |     | yes yes | yes   |
8.2.25 .OCL IMM Incuding Medium Maps
Please use the .SECTION command (see .SECTION Defining a New Section ).
You can incorporate existing medium maps in the AFP library using the .OCL command.
.OCL IMM <imm name>
Parameter Meaning
<imm name> Name of the Medium Maps.
8.2.26 .ORN Conditional Statement with Numeric OR
Please use the .IF command (see .IF Defining a Logical Condition ).
M/TEXT Classic Commands 6.26 272

Annexe
Use the.ORN command to add an alternative condition to a logical query introduced and/or
expanded with the commands .IF, .IFN, .NOT, .AND or .ANN.
.ORN *vax,co,number
.ORN *vax,co,*vay
The initial condition is met if the condition defined with the.ORN command is met (i.e. is true).
The query can contain multiple .ORN commands, each of which represents an alternative
condition.
Parameter Meaning
*vax Variable whose content (number or blank) is compared with the direct value
number or with the content of the variable *vay. The comparison is based on
the comparison operator co.
*vay Variable that contains the comparison operand (decimal or whole number)..
number Comparison operand as a direct value (decimal or whole number)..
co Comparison operator:
EQ (equal) GE (greater or e qual)GT (greater than)LT (l ess than)LE (l ess or e
qual eich)NE (not e qual) NH (not greater than)NL (not l ess than)
A module may not exceed 195,000 logic lines.
8.2.27 .PAG Page Break
Please use the .PAR and the .SECTION command (see .PAR Defining a New Paragraph
and .SECTION Defining a New Section ).
The .PAG command causes a page break during printing. Printing continues on the next page.
You can also use the.PAG command to specify the maximum number of print lines on each page
of a document.
.PAG [<nn>] [BREAK]
.PAG FORCE
The attributes for the new page can be defined in the PROPERTIES view:
Parameter Meaning
without parameter Initiate a page break
<nn> Number of print lines on the next page (<nn> = 1 – 200). <nn> does not include
lines printed by the header and footer models. The new <nn> value applies to
all subsequent pages; it overwrites any other values from a previous .PAG or
.PSZ command
M/TEXT Classic Commands 6.26 273

Annexe
Parameter Meaning
BREAK The BREAK parameter triggers a form feed at this position in the document
even if there is no print output between two .PAG instructions.
Any text you enter after the.PAG command will begin on a new page; the parameter <nn>
determines the number of print lines on the new page
At the same time as initiating a page break, the command also activates any footer model being
used. After the page break it also activates any header model being used
Any commands for text formatting entered before continue to work after the page break. This is
also true of .TAB commands, even if there are no tabs, in the header and footer models. M/TEXT
administers these separately.
.PAG <nn> resets the value <nn> in any .PSZ command that may be present for all subsequent
page breaks. If there is a later .PSZ command, its <nn> supersedes the <nn> of the .PAG. In
other words the most recent command, which sets the number of lines per page, is the one that
M/TEXT uses. This number of lines does not describe the physical page size (.SIZ), but rather the
number of lines that will be printed before an automatic page break occurs.
Use .PAG or .PSZ at the beginning of the document to set the basic number of lines per
page for the whole document. Then you can use .PAG with no parameters to initiate any
special page breaks you need.
8.2.28 .PAG FORCE Inserting Blank Pages
Please use the .PAR and the .SECTION command (see .PAR Defining a New Paragraph
and .SECTION Defining a New Section ).
Per default blank pages are suppressed in M/TEXT while printing. With the .PAG FORCE
command you can define the output of blank pages anyway.
.PAG FORCE
The command causes a page break – even if there is no print output in between two .PAG
commands. And it causes a page break before printing the first page of a document.
The command is set once per document. It cannot be annulled within the document – which
means it is valid until the end of the document.
.PAG FORCE has to be entered in capitals.
8.2.29 .PAn Increasing the Paragraph Number by 1
Please use the .PAR command (see .PAR Defining a New Paragraph ).
The.PA n command increases the paragraph number in paragraph level n by 1.
.PA n
M/TEXT Classic Commands 6.26 274

Annexe
| Parameter Meaning                        |     |     |
| ---------------------------------------- | --- | --- |
| n Number of the paragraph level (1 - 6). |     |     |
M/TEXT supports six-level paragraph numbering. The commands PA1 to .PA6 increase the
paragraph number of the relevant paragraph level by one in variable *96. Thereafter *96
contains the current and complete paragraph number.
You can use .P a n, along with .PN n, .STK and .PUT, to create a table of contents using paragraph
numbers.
.PN n resets the paragraph number of level n to 1.
If the.PA n command is in a document section in which formatting is prevented via.CON
command, M/TEXT will ignore it when counting.
The only limit on paragraph numbers in a given paragraph level is that the number cannot
contain more than 50 characters. See the table below for the formatting rules of the numbers
and levels.
Paragraph Number
|       | from                | to                  |
| ----- | ------------------- | ------------------- |
|       | |1 |                | n |                 |
|       | |1.|1               | |n.|n               |
|       | |1.|1.|1            | |n.|n.|n            |
|       | |1.|1.|1.|1         | |n.|n.|n.|n         |
|       | |1.|1.|1.|1.|1      | |n.|n.|n.|n.|n      |
|       | |1.|1.|1.|1.|1.|1   | |n.|n.|n.|n.|n.|n   |
|       | ===========         | ===========         |
| Level | |1 |2 |3 |4 |5 |6 | | |1 |2 |3 |4 |5 |6 | |
8.2.30 .PNn Resetting a Paragraph Number to 1
Please use the .PAR command (see .PAR Defining a New Paragraph ).
The .PN command resets the paragraph number in paragraph level n to 1
.PN n
| Parameter Meaning                        |     |     |
| ---------------------------------------- | --- | --- |
| n Number of the paragraph level (1 - 6). |     |     |
.PN1 to .PN6 reset the paragraph number which is stored in variable *96 to its starting value of
1. You will need . PN n, for example, if you want to use . PA n to create more than one table of
contents in a single document.
Use .PN n, along with the commands .PA n, .STK and .PUT, to create a table of contents using
paragraph numbers.
M/TEXT Classic Commands 6.26 275

Annexe
The .PN n command increases the paragraph number of level n by 1.
8.2.31 .POS Setting the Left Margin for Printing
Please use the .SECTION command (see .SECTION Defining a New Section ).
The.POS command shifts the left margin of the remainder of the print output to the right by as
many columns as you choose.
.POS nn
Parameter Meaning
nn Number of columns the margin is moved to the right (maximum 99).
Generally the parameter <default-text-offset left =“nnnn“> in the <global> section of the
M/TEXT configuration file mtext.conf.xml determines the shift of the left margin to the right.
The .pos instruction temporarily replaces this standard.
The.pos command is valid for a whole page. If there are two or more .pos commands on a page
then always the last instruction is valid. If there is only one .POS command in the document, it
will apply to the whole document regardless of the page on which the instruction is located.
The .OCL PAGE_CONTROL TEXT_OFFSET_X command, which replaces the .pos
command, is effective from the page on which it has first been defined. However, in
case text has to be output on this page before the command, the .OCL PAGE_CONTROL
TEXT_OFFSET_X command will only be effective from the next page onwards.
The .POS command cannot be used within stacks (.STK).
8.2.32 .PRT Printing Multiple Copies of a Page
Please use the .SECTION command (see .SECTION Defining a New Section ).
The .PRT command specifies how many times an individual page in a document should be
printed.
.PRT nn
Parameter Meaning
nn Number of copies per page (1 - 99).
Zero is not permitted.
.PRT prints the current and all subsequent pages of a document nn times. If, for example,
you enter .PRT 3 in a multi-page document, the first page will be printed three times, then the
second, etc.
M/TEXT Classic Commands 6.26 276

Annexe
A .PRT command is overwritten by a subsequent .PRT. This means that you can enter different
parameters for every page.
8.2.33 .PSZ Specifying the Number of Lines to Print
on a Page
Please use the .SECTION command (see .SECTION Defining a New Section ).
The .PSZ command determines the number of lines printed on a page before an automatic page
break.
In general, the .SECTION instruction defines the physical size of a page and therefore
also implicitly determines the number of lines on the page to be printed. The default
is A4, which corresponds to 58 print lines with a line height of 1/6 inch. The .PSZ
instruction will therefore be required if the number of lines to be printed on the page
differs from the default value.
.PSZ <nn>
Parameter Meaning
<nn> Number of print lines on a page (1 - 200), Default is 58 .
The parameter nnn refers to "1/6 inch lines", which means that the instruction
.PSZ 60 defines a print range of 10 inch. The default of 58 lines defines a print
range of 9,66 inch.
The number of lines, which is really printed, depends on the line distance of the
active font.
The print range - defined via .PSZ - does include the number of lines a head
model produces (.TOP), but does not include the number of lines produced by
footer models (.BOT).
The .PSZ command becomes effective starting at the page on which it was entered.
8.2.34 .SIZ Setting the Page Size as a Number of
Lines
Please use the .SECTION command (see .SECTION Defining a New Section ).
The .SIZ command defines the physical size of the page in lines per page.
In general, the .SECTION instruction defines the physical size of a page and therefore
also implicitly determines the number of lines on the page to be printed. The default
is A4, which corresponds to 58 print lines with a line height of 1/6 inch. The .PSZ
instruction will therefore be required if the number of lines to be printed on the page
differs from the default value.
M/TEXT Classic Commands 6.26 277

Annexe
.SIZ nnn
Parameter Meaning
nnn Number of lines (max. 200) that can be printed on one page (1 - 200), Default is
72 .
The parameter nnn refers to "1/6 inch lines", which means that the instruction
.PSZ 60 defines a print range of 10 inch.
The number of lines, which is really printed, depends on the line distance of the
active font.
As opposed to the control instructions .PAG and .PSZ, this includes the lines
produced by header and footer models
The .SIZ command becomes effective starting at the page on which it was entered.
8.2.35 .SPC Adding Blank Lines
Please use the.PAR (SpaceBefore bzw. SpaceAfter) command (see .PAR Defining a New
Paragraph ) or <A0D> at the end of line in source code.
The .SPC command prints nn blank lines in the document
.SPC [ 0 ]
.SPC nn
.SPC always uses the line height of the F0 font. The F0 font is always available in the
document. If it is not defined explicitly, Courier 12pt will be used. The line height will be
1/6 inch.
Parameter Meaning
no parameter Same result as .SPC 0
A variable with zero content is also accepted as a parameter
0 The subsequent continuous text begins on a new line according to the current
.STF or .STR instruction. No blank line is added and the hanging indent is
disregarded; in other words, this is a new line, not a new paragraph.
When two .SPC 0 follow one another in a document, the second
instruction is ignored.
nn Number of blank lines to be inserted (1 - 99).
8.2.36 .STF Continuous Text with Ragged Right
Margins
Please use the .PAR command (see .PAR Defining a New Paragraph ).
M/TEXT Classic Commands 6.26 278

Annexe
The .STF command defines that the following text is printed with a ragged right (unjustified)
margin.
Furthermore, .STF has the effect, that several blanks between two words are reduced to one
blank while being processed for printing and that words written one underneath the other are
put one beside the other.
If there is an empty line in the area affected by the .STF command the text is interrupted in a
way that the empty will also appear in the printed version. Thus the empty line initiates a new
paragraph.
Column settings can be defined in parameters. The settings are given in cpi, thus the effective
character width is regarded for calculation.
.STF
.STF l r
.STF l r l1
If you enter the .STF command without parameter the default margin values 1 and 70 are valid.
Furthermore, hyphenation is activated unless it is explicitly turned off with .HYP OFF.
The following explanations and examples are equally valid for the command .STR (continuous
editing of justified text).
Parameter Meaning
no parameter Subsequent text is formatted according to the last .STF with parameters,
provided that .STF was first entered with the values l=1 and r=70
l Column setting for the left margin of the subsequent text..
r Column setting for the right margin of the subsequent text (mind. 21, max.
250).
l1 Column setting for the first line of subsequent text (indent or hanging indent).
With indent, the left margin specified for l does not start until the second line.
With hanging indent, it begins in the first. The first word begins in column l1,
the second in column l (blanks are interpreted as the end of words).
The following control instructions end continuous text formatting: .BOX, .CEN, .COL, .EST, .PUT,
.SYN aund .TAB.
After a .STK command, the last .STF command to be run is automatically reactivated.
8.2.36.1 An Expanded.STF Command
The expanded .STF cmmand allows you to indent paragraphs or to keep text windows open for
graphics or pictures.
You can, for example, set a simple paragraph indent with the command:
.STF 10 65 1
With this command, all subsequent text lines between columns 1 and 65 are formatted. The first
word in the first line begins in column 5.
M/TEXT Classic Commands 6.26 279

Annexe
Use the line tab (<10> or <10) if you want to ensure that the second word from the first
line is output starting with column 10.
For more information see .STR Continuous Text with Right-justified Margins , .EST
Beginning Fixed Text Editing und .HYP Switching Hyphenation On/Off.
8.2.37 .STR Continuous Text with Right-justified
Margins
Please use the PAR command (see .PAR Defining a New Paragraph ).
The command .STR defines the columns which border the printed text. The following text is
formatted as continuous text with right-justified margins
At the same time .STR supersedes any previously specified formatting mode, such as fixed text
or continuous text with ragged right margins. Furthermore, hyphenation is activated unless it is
explicitly turned off with .HYP OFF.
.STR
.STR l r
.STR l r l1
As opposed to continuous text formatted with ragged right margins (.STF), .STR adds blanks
between words within a formatted printed line as necessary to achieve a right-justified margin
(where the last word in every line ends in the same column). As a result the right margin is even.
The command .STR l r calculates the right margin independent of the type density: (r – l)
x 1/10 inch. The following text is formattet between r and l. An adversarial type density
causes stretched or compressed text.
Other than this, proceed with .STR exactly as you would with .STF.
For more information see .STF Continuous Text with Ragged Right Margins.
8.2.38 .SYN Ending the Formatting of Text in
Columns
Please use the .SECTION command (see .SECTION Defining a New Section ).
The .SYN command ends the formatting of text in columns (initiated by previous .COL or .CLM
commands).
.SYN
M/TEXT Classic Commands 6.26 280

Annexe
Omitting .SYN may produce formatting errors.
For more information see .CLM Multiple Column Text Formatting and .COL Formatting
Text in Two Columns.
8.2.39 .TAB Defining and Activating Tabs
Please use the .PAR or the .TABLE command (see .PAR Defining a New Paragraph or
.TABLE Defining a Table ).
The command .TAB sets up tabs.
.TAB
.TAB <tab1><tab2>...<tabnn>
.TAB TYP n
The tabs are entered one after the other without spaces or commas to separate them.
Parameter Meaning
no parameter Cancel the last tab setting, ie .TAB no longer works. The effect is the same as
with .EST with no parameters.
tab The tabs are positioned on a specific column whereas a column has a defined
width of 1/10 inch – indepent of the defined font.
The tabs can be left-justified, right-justified, centred or aligned according to the
decimal point:
Left-justified text (<ccc) begins at the left margin of an intended character
frame:
.TAB <5
The left margin of an intended character frame goes through the middle of
centred text (Csss):
.TAB C5
Right-justified text (>sss) ends at the fight margin of an intended character
frame:
.TAB >5
M/TEXT Classic Commands 6.26 281

Annexe
Parameter Meaning
With a decimally aligned text (Dsss), the digit before the decimal point ends at
the right margin of an intended character frame:
.TAB D5
You can also set tabs using the .PAR control instruction. Make sure that there
are differences between these two control instructions in regards to the
positioning of right-justified and decimally aligned tabs.
For more information see .PAR Defining a New Paragraph.
TYP n The parameter n can be 1 or 2. The default is 2.
This command controls the underlining of tabbed text and the spaces between
the columns with the typographic instructions <U> and <u> as follows.
n = 1 <U> underlines the spaces between words; <u> does not.
n = 2 The spaces between the words are not underlined (default).
To use the tab character as text within tabbed text, you must enter it in its hex-code form.
Lines of text, which are tabbed with the command.TAB, may not contain any line tabs.
Spaces, which precede or follow a character string, are handled as follows:
• Left tab: preceding spaces are retained; subsequent ones are not.
• Right tab: neither preceding nor subsequent spaces are retained.
• Centre tab: same as for left tab.
• Decimal tab: same as for the right tab. The positioning is always based on the decimal point.
A .TAB command defines new tab positions or deactivates previously defined tabs. If you do not
cancel the tab settings, the next .EST command reactivates the last tab settings you defined.
You can change the printout appearance of a table by setting ccc = 00 for one or more tab
columns. The text in the column for which ccc = 00 is ignored during formatting and therefore
not printed
You can also rearrange the columns in a table simply by switching around the ccc specifications
in the .TAB instruction.
The tab positions (ccc) can also be given in variables. The respective labels for the alignment (<,
>, C and D) must be set either directly in the control instruction or in a seperate variable. For
example:
.TAB <*va1.D*va2>*va3
Example: A .TAB command in a single variable
.SET *VAX,1
M/TEXT Classic Commands 6.26 282

Annexe
Example: A .TAB command in a single variable
.SET *VAK,<
.SET *VAG,>
.SET *VAB,64
.SET *VAK,*VAK*VAX
.SET *VAG,*VAG*VAB
.SET *18,.TAB *VAK*VAG
*18 The complete command is .TAB <1>64
Example: A simple table
Raw text
.TAB <25>55
Manchester;one;1.00
Leeds;minus ten;10.00-
Bolton;hundred;100.00
Sheffield;thousand;1000.00
.TAB
Print image
| Manchester | one       | 1.00    |
| ---------- | --------- | ------- |
| Leeds      | minus ten | 10.00-  |
| Bolton     | hundred   | 100.00  |
| Sheffield  | thousand  | 1000.00 |
You can change the columns of a table around without having to rewrite the table. You can do
this simply by switching around the column specifications in the .TAB command. The switching of
column specifications (.TAB >55>25) in example 2 produces the following print image:
Example: Switching columns in a table
Raw text
.TAB >55<25
Manchester;one;1.00
Leeds;minus ten;10.00-
Bolton;hundred;100.00
Sheffield;thousand;1000.00
.TAB
Print image
| Manchester | 1.00    | one       |
| ---------- | ------- | --------- |
| Leeds      | 10.00-  | minus ten |
| Bolton     | 100.00  | hundred   |
| Sheffield  | 1000.00 | thousand  |
For more information see .EST Beginning Fixed Text Editing.
M/TEXT Classic Commands 6.26 283

Annexe
8.2.40 .TOP Calling a Model for Formatting a Header
Please use the .SECTION command (see .SECTION Defining a New Section ).
The command .TOP defines an in-line header model or activates/deactivates a header model.
.TOP
.TO <#header model>
.TOP START|END
.TO EXIT <#header model>
It is possible to call exactly one subsequent model with .TOP EXIT in the activated model.
Parameter Meaning
without parameter Deactivate a header model and end the formatting of the header
<#header model> Name of the model which formats the header. This model must be stored in
the project or in a referenced project.
The model is activated at every page break and formats the header of the next
page. The header does not appear on the first page.
Local variables are not allowed in header models.
START Designates the beginning of an in-line header model, which is part of the
document in which it appears. The lines which make up the header follow .TOP
START.
END Designates the end of an in-line header model. This instruction is followed
by document lines; the in-line model which is ended by this instruction is
reactivated at every subsequent page break.
EXIT <#header model> With the EXIT parameter, a subsequent model (#mod) is called in the header
model that will still be processed by .TOP. This could be a logo that, once
designed, can be incorporated in any number of documents, as with Include
files.
The header is not printed until the second page of the document. If the header model contains
the page counter *99, it contains the page number of the next page.
A header model activated with .TOP remains active until the last page break. This means that
the last page of the document also gets a header. If a document has only one printed page, that
page does not get a header. If you want a single-page document to have a header, you have to
call the header model with a normal model call at the beginning of the document.
You can use another .TOP instruction with a different header model anywhere in the document if
you want to change headers.
Tabs in a header model are executed separately from tabs in the raw text, and the tabs in the
text continue to work across page breaks.
To design the sheet header, it is best to use the commands .CEN and .TAB as well as line tabs and
typographic commands.
Control instructions not permitted in header models
.ABS .DBL .LAB .PGM
M/TEXT Classic Commands 6.26 284

Annexe
Control instructions not permitted in header models
| .ALI |                | .COP | .PRT |
| ---- | -------------- | ---- | ---- |
| .BOT | .ECK           | .LOC | .PUT |
| .TXT | .MAX           | .SIZ | .CHK |
| .ETX | .MSG           | .INC | .COL |
| .FLG | .CON           | .STK | .COM |
| .GOT | .OCL -PON/POF- | .TOP |      |
| .HYP | .PAG           | .SYN |      |
| .IMG | .PAn           | .PNn |      |
Example: header model with page number
.DSC Formatting the next page
.PSZ 60
.LIN 3
<04MARKETING 1997
<60Page *99
.SPC 3
The #NEXT model is activated by the control instruction .TOP for formatting headers on
all pages after the first.
Activating the model with control instruction .TOP
.DSC Chapter 1 of the 1997 marketing manual
.TOP #NEXT
For more information see .BOT Calling a Footer Model.
8.2.41 .TXT Explanatory Text for Local Variables in
the Model Dialog
Please use the .IMG command (see .IMG Designing a Model Dialog ).
Use the command .TXT toto define the explanatory texts for local variables in a standard model
dialog. At the same time the highest local variable (in .TXT) determines the size of the standard
model dialog if it is larger than the specification in the control instruction .MAX.
.TXT *nn,text
.TXT *nn,len,text
| Parameter | Meaning |     |     |
| --------- | ------- | --- | --- |
*nn Local variable nn, which relates to .TXT (nn = 01 to 20).
text Explanatory text, containing up to 25 characters, which appears in the model
dialog for local variable nn.
M/TEXT Classic Commands 6.26 285

Annexe
Parameter Meaning
len Length of the entry field in characters (1 - 50), ie the entry in the local variable
is restricted to maximum len characters. The advantage of len is that you can
exclude entries that are too long and thus avoid errors.
The command .MAX must appear before the first .TXT command. .MAX defines the size of the
dialog, with a maximum of 20 local variables. If you want to have more than 20 fields (max. 90),
you must use the command .IMG instead of .TXT.
Use the command .IMG with newly created models. With .IMG, you can define your own model
dialogs. To do this, you require the command .LOC, which does not work, however, in a dialog
designed with the command .TXT.
M/TEXT Classic Commands 6.26 286