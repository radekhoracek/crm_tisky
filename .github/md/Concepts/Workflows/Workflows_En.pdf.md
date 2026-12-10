Serie M/ 6.26

Concept documentation

Exemplary implementation of a
workflow with Redmine

This manual was released at 02.04.2026

Copyright © 2026 kühn & weyh Software GmbH

Linnéstr. 1-3, D-79110 Freiburg
Fone 0761/8852-0
Fax 0761/8852-666
E-Mail documentation@kwsoft.de
Homepage www.kwsoft.de

Table of Contents

1.  Introduction ........................................................................................................................... 1
2. Integration of the Serie M/ .................................................................................................... 2
2.1. Workflow in the design process .................................................................................. 2
2.1.1. Redmine to control the design workflow .......................................................... 2
2.1.2. Redmine deployment scenario / number of users ............................................ 2
2.2. Interface of the workflow designer ............................................................................. 3
2.3.  Set  of  rules ................................................................................................................. 5
2.4. Notification options (e.g. e-mail) ................................................................................. 6
2.5. HTML interface of the workflow participant ................................................................ 6
2.5.1. Review of the current development status ....................................................... 6
2.5.2. Commenting on the current development status ............................................. 8
2.5.3. Ad-hoc forwarding and queries to other workflow participants ........................ 9
2.5.4. Approval by workflow participants ................................................................. 12
2.6. Integration / coupling with workflow components of the specialist system ................ 13
2.6.1. Workflow in the creation and editing process ................................................. 13
2.7. Integration into task management ............................................................................ 13

Exemplary implementation of a workflow with Redmine 6.26

iii

1. Introduction

Workflow functionality can be found in the design process of text applications as well as in the
interactive and dark creation and editing process of documents.

Exemplary implementation of a workflow with Redmine 6.26

1

2. Integration of the Serie M/

Serie M/ is designed to integrate seamlessly into the customer's environment. For this
reason, our system offers numerous interfaces to connect known systems or those that are
already successfully integrated into existing processes in your company. In this way, training,
maintenance, backup, development, etc. can also be organized using established processes.
Workflow management, version control, scaling, etc. are mapped in most projects by using
in-house solutions or specialized applications. kwsoft® can thus concentrate on the further
development of the core solution for document creation and output management.

2.1 Workflow in the design process

In the design process, the collaboration between the person responsible for the template and
the template creator is coordinated and supported by a workflow or ticket system. Changes
to text applications, such as new creation, template changes, changes to text models, changes
to document rules or other adjustments to the text application are each entered as individual
tickets in the ticket system. Serie M/ can be operated with all common ticket systems.

2.1.1 Redmine to control the design workflow

As a rule, we use software already in use at the customer's premises to map workflows in the
document creation design process.

Redmine is a free, web-based project management software. It can be used for user and project
management, discussion forums, wikis, ticket management or document storage. Redmine is
used in many large projects around the world. For this reason, we explain the integration of
Serie M/ into existing workflows using Redmine software as an example.

2.1.2 Redmine deployment scenario / number of
users

Since we do not know the exact requirements for the planned deployment scenario for the
ticket system, we assume the usual configuration that is used by many large companies. There
are one or more core teams of document designers / editors / administrators who maintain
the application and maintain the document content. The members of the core team plan and
implement changes to the text applications. Depending on the desired tasks and corporate
culture, all or some of the core team members have specific roles to carry out workflow steps
(e.g. approval authorization or scheduling changes). The exact allocation of roles is coordinated
with the specific deployment scenario during the implementation project. However, the
requesting of changes or the reporting of errors can be carried out by a much larger group of
users, for example by all employees of the company. This means that the workflow/ticket system
is fully available to the core team, while only the required functions can be made available and
restrictions configured for ticket creation. Usually, employees who are not part of the core team
are only given very limited options, as they only need to be able to open tickets and view them
again if necessary, for example to monitor the processing status.

So-called trackers are configured in the ticket management area, each of which contains a series
of structured fields (e.g. "Assigned to", "Category", "Target version", "Submission date"). Standard

Exemplary implementation of a workflow with Redmine 6.26

2

Integration of the Serie M/

trackers are "Bug", "Feature", "Support", "Task", which can be extended and supplemented as
required. In addition to the field assignment, each tracker has a series of statuses in which the
tickets can be located. In the workflow administration, the status transitions for the individual
roles can be configured for each tracker, e.g. whether the developer himself can release a ticket.

2.2 Interface of the workflow designer

Redmine offers extensive designers for the various system areas. Below we present some
screenshots of the graphical workflow designer.

Figure 2.1. Projects overview

Figure 2.2. Ticket status

Exemplary implementation of a workflow with Redmine 6.26

3

Integration of the Serie M/

Figure 2.3. Roles and rights

Figure 2.4. Users

Exemplary implementation of a workflow with Redmine 6.26

4

Integration of the Serie M/

2.3 Set of rules

Figure 2.5. Interface of the graphical workflow designer

The transitions between the assigned tracker statuses are configured here and permission is
granted per role. The status transitions are part of the configurable set of rules.

Exemplary implementation of a workflow with Redmine 6.26

5

Integration of the Serie M/

2.4 Notification options (e.g. e-mail)

Figure 2.6. Editor for e-mail notifications

The automatic e-mail notifications for the various process actions are configured here.

2.5 HTML interface of the workflow
participant

2.5.1 Review of the current development status

In the following, we have illustrated the various process steps involved in processing a model due
to a fictitious change in legislation in the HTML interface of Redmine.

Exemplary implementation of a workflow with Redmine 6.26

6

Integration of the Serie M/

Figure 2.7. Newly opened ticket for editing the model

The screenshot shows an open ticket that has just been created by Angelika Mayer and assigned
to the editor Manuel Tress. It has a ticket ID via which the ticket can be cross-linked, a short title
and a long description. For the declaration of affected areas to be changed, the category "Tooth
addition" was configured as an example and assigned here. This view shows the HTML interface
of the workflow participant for reviewing the current development status and one of the options
for workflow participants to mark "Areas to be changed" in the current development status.

Exemplary implementation of a workflow with Redmine 6.26

7

Integration of the Serie M/

2.5.2 Commenting on the current development
status

Figure 2.8. Query from the editor

In the screenshots, the processor Mr. Tress asks Ms. Mayer a question. In the comment, Ms.
Mayer is referenced via "@Mayer", which means that a notification email is automatically sent
to Ms. Mayer in the background that she has been addressed in a ticket. This display shows the
comment on the current development status and the query to other workflow participants.

Exemplary implementation of a workflow with Redmine 6.26

8

Integration of the Serie M/

Figure 2.9. Reply

In the screenshot, Ms. Mayer responds by addressing Mr. Tress in the comment via "@Tress" so
that he receives an email immediately.

2.5.3 Ad-hoc forwarding and queries to other
workflow participants

Figure 2.10. Ad-hoc forwarding

Exemplary implementation of a workflow with Redmine 6.26

9

Integration of the Serie M/

In the screenshot, Manuel Tress asks Fritz Mayer to take over the work. He addresses him in the
comment and assigns the ticket to Mr. Mayer.

Mr. Mayer will now start to make the change to the model and commit it to the version
management system. Whether changes are made directly in the main branch or in feature
branches in the version management system is a decision that is made in the implementation
project.

Figure 2.11. Implementation and completion of editing

Exemplary implementation of a workflow with Redmine 6.26

10

Integration of the Serie M/

Figure 2.12. Execution and completion of editing - Part 2

The screenshot shows how Mr. Mayer confirms his work. Mr. Mayer has already completed the
work, switched the status to "DONE" and noted the editing in his comment. At the same time, he
has checked in his changes to the text system in the version management system (here: git). The
ticket is then assigned to the person authorized to release it, Mr. Egon Fritz.

Exemplary implementation of a workflow with Redmine 6.26

11

Integration of the Serie M/

2.5.4 Approval by workflow participants

Figure 2.13. Release by workflow participants

The approver, Mr. Fritz, can now use his permission to switch the ticket back to the "Open" status
(in the event that it is not approved) or set it to the "Approved" status (approval granted). In the
example, Mr. Fritz decides to approve the changes and switches the ticket to the "Approved"
status.

Figure 2.14. Successful approval

Exemplary implementation of a workflow with Redmine 6.26

12

Integration of the Serie M/

The screenshot shows the successfully approved ticket.

Separate from the processing of individual tasks (such as individual block changes), the date
is planned on which the collected changes are imported into the test system via repository
synchronization in order to test them there.

2.6 Integration / coupling with workflow
components of the specialist system

Based on the Java API or the web service interface of the document system, information required
for the workflow, such as the document status, follow-up processor and any other metadata, can
be evaluated and transferred to higher-level workflow systems.

The workflow system controls and monitors the individual processes such as editing, formatting,
archiving or printing at a higher level and, if necessary (e.g. based on input/selection in the
document), places tasks in a central mailbox. The Serie M/ is called up by the workflow system
with individual jobs and reports the respective results back to the workflow system.

2.6.1 Workflow in the creation and editing process

When creating and processing documents, Serie M/ integrates itself into the higher-level
workflow of the specialist system in which the specialist transaction takes place and in which the
data for document creation is available. The document workflow is mapped via metadata and
transition rules. Document statuses such as "subject to approval" and "approved" are mapped
using metadata that can change based on events in the document.

Based on this event-driven metadata and document status (not subject to approval, subject to
approval, approved, etc.), checks and approvals (e.g. according to the 4- or 6-eyes principle) can
be realized.

The mailbox supplied by kwsoft® as standard offers basic functionality for forwarding (personal
mailbox, group mailbox), but no escalation or deputy rules. Based on the strategy of offering
the user a central interface, our customers usually integrate the system into higher-level task
management/workflow systems based on the web service/Java interfaces.

The workflow participants usually work in the interface / inbox of the leading application or in a
document portal to be developed specifically for the customer. The M/TEXT Editor is only called
up for document processing.

2.7 Integration into task management

The system offered provides Java and web service interfaces for integration into other
applications. In almost every project, integration into a controlling / higher-level application is
implemented by the customer or by kwsoft® on behalf of the customer.

The document workflow is always mapped within Serie M/ using metadata and transition rules.
In the document creation system, rule-based metadata is set based on the data available in the
document or user input (e.g. document status = subject to approval, subsequent processor =

Exemplary implementation of a workflow with Redmine 6.26

13

Integration of the Serie M/

head of department). Based on the Serie M/ interface, this metadata can be read and evaluated
by a higher-level application.

This means that workflows can be optimally integrated into your applications and intuitively
operated by users without having to change systems. Users always work in their familiar
environment and do not have to check and process multiple mailboxes. Not least for this reason,
our solution offers a very powerful interface concept. Based on the idea of optimal integration
into existing application systems described here, many successful projects have already been
realized with very satisfied users.

Exemplary implementation of a workflow with Redmine 6.26

14

