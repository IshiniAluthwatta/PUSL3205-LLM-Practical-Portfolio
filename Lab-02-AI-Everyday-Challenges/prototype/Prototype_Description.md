# CampusFlow AI - Visual Prototype

## 1. Product Overview

- Product Name: CampusFlow AI
- Tagline: Plan smarter. Study better.
- Selected Challenge: The Busy Student
- Target Users: University students
- Prototype Type: Static mobile interface mock-up
- Design Tool: ChatGPT image generation
- Number of Design Boards: 3
- Number of Interface Screens: 6

## 2. Prototype Objectives

The prototype demonstrates how an AI-assisted academic planning application could help university students organise academic responsibilities, prioritise tasks and review personalised study recommendations.

## 3. Design Principles

The visual design uses a consistent navy and teal colour scheme, readable typography, card-based layouts, status indicators and bottom navigation.

The main responsible AI design principle is:

LLM recommends. Software validates. Student approves.

## 4. Design Board 01 - Dashboard and Task Management

![Dashboard and Task Management](01_Dashboard_and_Task_Management.png)

### Screen 01 - Home Dashboard

The dashboard presents upcoming academic deadlines, task counts, daily schedule information and a quick action for generating a study plan.

### Screen 02 - Task Management

The task management screen presents academic tasks, deadlines, estimated effort, priority indicators and completion status.

Search and category filters are also represented.

## 5. Design Board 02 - Task Entry and AI Assistant

![Task Entry and AI Assistant](02_Task_Entry_and_AI_Assistant.png)

### Screen 03 - Add New Task

The interface demonstrates how students could enter academic responsibilities using natural language.

The mock-up illustrates how a proposed LLM could extract task information such as the title, category, deadline and estimated duration.

Students are reminded to verify extracted information before saving the task.

### Screen 04 - AI Planning Assistant

The interface demonstrates conversational academic planning, workload summarisation, task prioritisation and study availability.

A visible warning informs students that AI-generated recommendations require review and approval.

## 6. Design Board 03 - Schedule Review and Task Overview

![Schedule Review and Task Overview](03_Schedule_Review_and_Task_Overview.png)

### Screen 05 - Schedule Review and Approval

This interface represents the corrected academic planning simulation using Monday as the selected daily view.

The proposed schedule includes required study periods, explicit breaks and unresolved academic conflict warnings.

The approval button is visually disabled because clarification is required.

### Screen 06 - Task Overview

The interface displays detailed task information, estimated effort, deadline, priority, completion status and proposed study sessions.

The proposed sessions are clearly labelled as awaiting schedule approval.

## 7. Proposed User Journey

1. Open the Home Dashboard.
2. Review existing academic responsibilities.
3. Enter a new task using natural language.
4. Review the AI-extracted task details.
5. Generate an AI-assisted study plan.
6. Review the proposed schedule.
7. Clarify potential scheduling conflicts.
8. Approve the schedule when suitable.
9. Monitor academic task completion.

## 8. Academic Planning Example

| Task | Deadline or event time | Estimated study effort |
|---|---|---:|
| Programming Assignment | Wednesday, 11:59 PM | 4 hours |
| Database Quiz preparation | Thursday, 10:00 AM | 3 hours |
| Group Presentation preparation | Friday, 9:00 AM | 2 hours |

### Weekly Schedule Summary

| Activity | Duration |
|---|---:|
| Required study time | 9 hours |
| Scheduled breaks | 2 hours 15 minutes |
| Additional review time | 45 minutes |
| Thursday buffer | 4 hours |
| Total availability | 16 hours |

The nine study hours are separate from the 45 minutes of additional review. The total availability is 16 hours (Monday to Thursday, 4:00–8:00 PM). The weekly totals are from the corrected simulation; the static mock-up displays only Monday’s detailed schedule. The quiz and presentation potentially overlap the stated lecture periods (9:00 AM–12:00 PM) and require clarification.

## 9. Prototype Limitations

The prototype consists of static visual mock-ups.

It does not contain functioning navigation, database operations, authentication, live LLM integration, automated scheduling algorithms or security controls.

Several interface limitations were identified during visual evaluation: incorrect active navigation on the AI Planning Assistant screen, task counts requiring reconciliation, incomplete weekly schedule views, limited visible privacy controls and potential mobile readability concerns. These remain documented improvement areas. No formal user, accessibility or security testing was conducted.

## 10. Evaluation Evidence

- [Prototype Planning](../screenshots/14_Prototype_Planning_Response.png)
- [Final Prototype Evaluation](../screenshots/22_Final_Prototype_Evaluation_Response.png)
- [Challenges and Troubleshooting](../activity/05_Challenges_and_Troubleshooting.md)
- [Prompt Engineering Log](../prompts/Prompt_Engineering_Log.md)
