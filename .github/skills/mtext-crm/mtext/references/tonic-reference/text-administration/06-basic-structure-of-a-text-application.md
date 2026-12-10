<a id="chapter_jym_3ml_hwb"></a>

# Basic structure of a text application

Technically, a text application is roughly divided into the following aspects:

- Graphical aspects such as **styles** and **layout**
- **Data****procurement/data supply of** the documents with data from specialist systems
- **Document logic** for dynamization of document content
- **Document content**

These aspects are technically distributed to different, special files, which are distributed to different projects in the workspace.

**Cross Reference.**

The basic structure of a workspace is described in the manual 'RessourceManagement'.

<a id="section_azm_3ml_hwb"></a>

## Structure of a text application

Usually a workspace is structured in such a way that generally valid aspects of the company (logo, styles, layouts, recurring document parts) are outsourced to special library projects and referenced by the specialist projects.

Specialist projects reference general project to inherit general resourcesThis allows resources to be stored largely without redundancy, even though the templates look and function similarly.

Resource inheritance is usually built up in a multi-level manner by including at least one more level:

Multi-level resource inheritance.

While it may be sufficient for smaller workspaces to outsource only partial aspects such as the global layout, data models and global models to shared projects, it makes sense for larger text applications to also provide control logics as well as the complete document framework as a so-called **framework**.

<a id="section_bzm_3ml_hwb"></a>

## "Framework" development pattern

The term *framework* in the area of text applications is borrowed from a development pattern in software development. While in the classical development (software development as well as development of a text application) reuse results from the fact that generally valid elements (model code, text fragments, ...) are paged out into reusable libraries/model and are included/called if necessary by concrete code, the call/use hierarchy turns around with a framework: A framework is in the software development thus a subsystem, which holds even the expiration control of the application and calls the actual specialized code if necessary.

In a Serie M/ text application, a framework is a set of general models (together with other general resources), which in turn include the actual domain-oriented content of the domain-oriented projects. For this purpose, the technique of *content extensions* in M/TEXT TONIC is used. When we speak of a *framework* in the text application, we therefore mean a generally valid part of the text application developed according to a special inclusion pattern, consisting of layout definitions, modules, style definitions, graphics, etc., which provides the basic document structure for most of the entire text application and into which the specialist projects "inject" their concrete content.

**Example.**

**Simplified example of a framework:**

In the classic usage pattern, the template includes models for specific aspects (salutation, greeting, ...) and uses the including statement to control whether and where the models are used. The use of models is therefore controlled in the template itself:

In the "Framework" usage pattern, the template simply includes a framework module that builds up the entire document and allows the including template to contribute content only at designated points. Thus, the framework module controls the basic structure, i.e. layout, styles and structure of the document:

Only the content itself is "contributed" by the template, by being given to the framework module in a content extension (here: *ContainerExtension*).

Although development using a framework appears somewhat different due to the distribution of control and document parts, the basic techniques are the same. Data supply, document logic and document content are performed in the same way, only the responsibilities for the aspects are shifted. Whereas in classical development the template developer has full responsibility and flexibility over all aspects of the document, the template developer using a framework loses some of his flexibility, but he gains by the fact that all framework conditions are already predefined. In return, the framework developer now has responsibility for a much larger portion of the document and document control. In most cases, the roles of framework developer and template developer are distributed among different people.

Unless explicitly stated otherwise, the examples in the further chapters of this manual refer to a system without using the framework pattern. The statements can usually still be applied to development with framework, only the distribution of the code (and thus the organizational responsibility for it) is different.

[Text Administration chapter index](README.md)
