# Challenges and Troubleshooting

## 1. Introduction

Several challenges were identified during the LLM-assisted product development and conceptual evaluation of CampusFlow AI.

The following records document the observed problems, their potential causes, proposed solutions and current resolution status.

## 2. ISSUE-01 - Excessively Long LLM Response

### Problem Description

The initial problem exploration response contained extensive explanations and visual elements, making the response difficult to capture and review efficiently.

### Potential Cause

The initial prompt did not specify a maximum response length or restrict unnecessary visual content.

### Resolution

Subsequent prompts introduced word limits, structured Markdown output and instructions to exclude images.

### Verification

The subsequent responses provided more focused product descriptions, comparison tables and requirements.

### Status

Improved through prompt refinement.

## 3. ISSUE-02 - Ambiguous Product Evaluation Results

### Problem Description

StudyMate AI and BalanceBuddy AI received identical overall evaluation scores of 23 out of 25.

However, the LLM recommended StudyMate AI.

### Potential Cause

The individual evaluation criteria had different importance to the selected university student challenge, despite contributing equally to the total score.

### Resolution Approach

Review the individual criteria and prioritise the product concept that directly addresses academic scheduling and deadline management.

### Status

Product selection made. The scoring remains subjective and has not been validated through user research.

## 4. ISSUE-03 - Incomplete Break Scheduling

### Problem Description

The normal academic workload scenario required a 15-minute break after each study hour.

The generated schedule did not explicitly include breaks after the final study sessions on Tuesday and Wednesday.

### Potential Cause

The LLM may not have consistently applied the break constraint when generating the schedule.

### Resolution

A corrective prompt was submitted requesting the LLM to preserve the original study durations, deadlines and availability while explicitly including every required 15-minute break.

### Verification

The corrected response included all nine required 15-minute breaks, including the previously missing Tuesday and Wednesday final breaks.

The nine required study hours were preserved without exceeding the available study periods. The corrected simulation allocated 2 hours 15 minutes to breaks, 45 minutes to additional review and four hours to unused Thursday availability.

### Status

Resolved in the corrected simulated LLM response. The retest concerns the generated schedule, not a working scheduling engine.

Automated break validation remains a proposed requirement for future software development.

## 5. ISSUE-04 - Potential Academic Schedule Conflicts

### Problem Description

The database quiz and group presentation times fall within the stated lecture periods.

The generated response did not adequately distinguish between study schedule conflicts and potential conflicts between fixed academic events.

### Potential Cause

The response appears to have focused primarily on study availability and assignment preparation deadlines.

### Resolution Approach

The corrective prompt explicitly instructed the LLM to identify conflicts between fixed academic commitments and request clarification instead of assuming that academic events replaced scheduled lectures.

### Verification

The corrected response identified the following potential conflicts:

- Thursday database quiz at 10:00 AM.
- Friday group presentation at 9:00 AM.

Both events potentially overlap the stated lecture periods of 9:00 AM to 12:00 PM.

The LLM requested clarification and retained the proposed schedule as an unapproved draft. The later Schedule Review mock-up also visually disables approval while these conflicts remain unresolved.

### Status

Conflict identification and clarification behaviour improved through retesting.

The underlying timetable conflicts remain unresolved because additional information is required.

## 6. ISSUE-05 - Inconsistent Navigation Indicator

### Problem Description

During the visual prototype development, the AI Planning Assistant screen incorrectly highlighted the Tasks navigation item instead of the AI Planner navigation item.

### Expected Behaviour

The active navigation indicator should correspond to the interface screen currently displayed.

### Actual Behaviour

The generated Design Board 02 highlighted Tasks on both the Add New Task and AI Planning Assistant screens.

### Potential Cause

The image generation model may have reproduced navigation elements from the previous design reference without correctly adapting the selected navigation state.

### Resolution Approach

The subsequent image generation prompt explicitly specified the correct active navigation item for each interface screen.

### Verification

Design Board 03 correctly highlighted AI Planner on the Schedule Review screen and Tasks on the Task Overview screen.

### Status

The preventive prompting approach produced correct navigation indicators in Design Board 03.

The original inconsistency in Design Board 02 remains a minor visual issue requiring future correction.

### Learning Point

AI-generated interface designs require manual inspection to identify visual inconsistencies and ensure that interface components satisfy the intended requirements.

## 7. ISSUE-06 - LLM Context Window Limitation

### Problem Description

During the later stages of the product development activity, ChatGPT displayed a Context window full warning.

### Expected Behaviour

The conversation should retain sufficient context to support the remaining product development activities.

### Actual Behaviour

The conversation reached its context capacity after multiple detailed text-based interactions and visual prototype generation activities.

### Potential Cause

Large Language Models have a limited context window for processing conversation history and new input.

The accumulated prompts, lengthy responses and image generation activities may have contributed to reaching the available context capacity.

### Resolution

The activity was continued in a new conversation using a concise summary of the previous interactions, essential product requirements and all three prototype images as reference material.

### Verification

A continuation conversation was successfully created.

The product requirements, previous experimental findings and three prototype images were supplied for the final evaluation.

The LLM generated a structured evaluation covering all six prototype screens.

### Status

Resolved for the current activity.

The context window limitation was managed by continuing the activity in a new conversation with relevant context and supporting materials.

### Learning Point

Managing context length is an important consideration when using Large Language Models for extended product development activities.

Concise prompts and structured conversation summaries can help maintain continuity across conversations.

## 8. ISSUE-07 - Task Count Discrepancy

### Problem Description

The Home Dashboard displays three pending tasks and one completed task, while the Task Management screen shows three pending academic tasks under the All filter. The completed task is not visible, so the counts cannot be reconciled from the mock-ups alone.

### Potential Cause

The image generation model may have introduced additional demonstration data without showing the corresponding completed task. An alternative possibility is that the list has an unstated display scope.

### Proposed Resolution

Use consistent fictional task records across all screens or clearly explain whether the task list excludes completed activities.

### Status

Identified during final evaluation. Correction remains a future improvement.

## 9. ISSUE-08 - Incomplete Weekly Schedule Representation

### Problem Description

The Schedule Review screen displays a complete Monday schedule and a weekly workload summary.

However, the detailed schedules for the remaining days are not visible in the static mock-up.

### Potential Cause

The prototype uses daily navigation tabs to reduce the amount of information displayed on one screen.

### Proposed Resolution

Develop additional schedule views for Tuesday, Wednesday and Thursday.

Verify the total study duration, review periods and required breaks across the entire weekly schedule.

### Status

Partially represented. The weekly summary agrees with the simulated schedule, but only Monday’s detailed timetable is visible. Additional views or interactive navigation would be required to verify the entire week from the prototype.

## 10. ISSUE-09 - Limited Privacy Controls

### Problem Description

The prototype does not visibly demonstrate privacy notices, data retention information or data deletion controls.

### Proposed Resolution

Include privacy information and user-controlled data management options during future interface development.

### Status

Identified as a future product requirement.

## 11. ISSUE-10 - Mobile Readability

### Problem Description

Some academic schedule details and warning messages are displayed in relatively compact interface sections.

This may affect readability on smaller mobile screens.

### Proposed Resolution

Improve text sizing, spacing and information hierarchy.

Conduct accessibility and usability testing using different mobile screen sizes.

### Status

Potential usability issue. Formal accessibility testing has not been conducted.

## 12. Final Troubleshooting Observations

The development process identified limitations in LLM instruction following, scheduling accuracy, image generation consistency and context management.

Iterative prompting improved several outputs. However, manual inspection and independent software validation remain important for identifying errors that an LLM may overlook.

## 13. Supporting Evidence

- [Initial Problem Exploration](../screenshots/02_Problem_Exploration_Response.png)
- [Product Evaluation](../screenshots/04_Product_Ideation_Response.png)
- [Scenario Evaluation](../screenshots/10_User_Scenarios_Response.png)
- [Corrective Prompt](../screenshots/11_Error_Correction_and_Ethics_Prompt.png)
- [Retesting Results](../screenshots/12_Error_Correction_and_Ethics_Response.png)
- [Navigation Issue](../prototype/02_Task_Entry_and_AI_Assistant.png)
- [Correct Navigation Indicators](../prototype/03_Schedule_Review_and_Task_Overview.png)
- [Context Window Warning](../screenshots/20_Prototype_Board_03_Response.png)
- [Final Prototype Evaluation](../screenshots/22_Final_Prototype_Evaluation_Response.png)
