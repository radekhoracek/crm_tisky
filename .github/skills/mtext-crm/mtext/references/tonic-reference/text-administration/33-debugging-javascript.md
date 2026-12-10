<a id="section_ukm_cmw_nvb"></a>

# Debugging JavaScript

Within the *debugging perspective of* M/Workbench, there are a number of Eclipse functionalities that facilitate the handling of errors, warnings and hints. The individual views of the perspective are briefly introduced at [Scripting in M/TEXT TONIC](11-scripting-in-m-text-tonic.md#chapter_izj_v3j_lvb).

In M/TEXT TONIC, only JavaScript expressions are debugged. The following shows how to use it with an example.

1. In the document preview, open the *Scripts* tab at the bottom left. There you will see all JavaScript expressions of the template.
1. Set breakpoints to individual expressions by double-clicking on the left margin.
1. Open a used data model and set break points in a calculated node.
1. Open the *Data* view in the document template and start debugging by clicking on the icon  (Debug document template).
1. Depending on the configuration, you will be asked if you want to switch to the *Debug* perspective. Confirm with *Switch*.
1. In the *Debugging* perspective, the first interruption point passed is displayed in the middle area. The corresponding line is highlighted in green.
1. Open the Expressions view and specify objects whose value you want to control. Data model nodes as such are displayed here as complex objects. Usually it makes more sense to specifically query their value or other properties.
1. To navigate within the JavaScript expressions and between breakpoints, use the F5 (or ), F6 (or ), F7 (or ), and F8 (or ).

[Text Administration chapter index](README.md)
