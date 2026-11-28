# LLM-Assisted Product Development Log

## Laboratory Information

- Module: PUSL3205
- Laboratory: Lab 02 - AI in Everyday Challenges
- Selected Challenge: Group 05 - The Busy Student
- Activity Type: Individual
- LLM Tool: ChatGPT
- Product: CampusFlow AI

This log records eight analytical interactions and three image-generation interactions. The input prompts are retained as interaction records, with formatting normalised. Response sections are summaries and evidence-based observations, not verbatim transcripts. All product capabilities described are conceptual unless explicitly identified as observed ChatGPT behaviour. The supporting evidence links use the PNG filenames in the local repository.

## 1. Prompt 01 - Problem Exploration

### Objective

The objective of the initial prompt was to explore the time-management challenges experienced by university students before developing a specific product concept.

### Prompt Engineering Techniques

- Context setting
- Role-based prompting
- Instruction prompting
- Scope restriction
- Structured output instructions

### Input Prompt

```text
I am working on a university practical activity for the module Large Language Models and Generative AI. My selected challenge is The Busy Student. University students often struggle to manage lectures, assignments, examinations, group projects, personal commitments and deadlines.

Act as a product development advisor and help me analyse this problem. Identify the main challenges, potential root causes, consequences and unmet user needs. Suggest realistic opportunities where artificial intelligence could support university students. Do not design the final product yet. Present your findings in a structured and understandable format.
```

### Response Overview

The LLM generated a structured problem analysis covering the challenges associated with managing academic and personal responsibilities.

The response explored potential causes, consequences, user needs and opportunities for AI-assisted solutions.

### Response Evaluation

The response provided a broad overview of the selected problem. However, further refinement is required to narrow the scope and identify realistic product concepts that can be compared systematically.

The next prompt will introduce specific requirements, constraints and evaluation criteria.

### Evidence-Based Observations

The initial response was broad and included visual elements. The later request for three comparable concepts, specific criteria, a word limit and no images addressed the need for a more focused output. The initial suggestions are exploratory and do not establish actual student preferences.

### Supporting Evidence

- [Prompt 01 Input](../screenshots/01_Problem_Exploration_Prompt.png)
- [Prompt 01 Response](../screenshots/02_Problem_Exploration_Response.png)

---

## 2. Prompt 02 - Product Ideation and Comparative Evaluation

### Objective

The objective of the second prompt was to generate multiple AI-assisted product concepts addressing the challenges identified during the initial problem exploration.

The prompt also aimed to compare the proposed concepts using consistent evaluation criteria.

### Prompt Engineering Techniques

- Contextual prompting
- Iterative prompt refinement
- Constraint-based prompting
- Structured output specification
- Comparative evaluation
- Response length control

### Input Prompt

```text
Based on your previous problem analysis of The Busy Student, propose three distinct and innovative AI-assisted product concepts that could help university students manage their academic and personal responsibilities.

Apply the following constraints:

1. The product must address realistic university student needs.
2. It should be affordable and accessible to students.
3. It should be suitable for use on smartphones or laptops.
4. It must include a meaningful application of a Large Language Model rather than simply using traditional reminders or calendars.
5. It should protect student privacy and allow users to review and modify AI-generated recommendations.
6. It should be feasible to demonstrate through a visual prototype.

For each product concept, provide:
- Proposed product name
- Core problem addressed
- Product description
- Five key features
- Role of the LLM
- Expected benefits
- Potential limitations

Compare the three concepts using innovation, usefulness, implementation feasibility, accessibility and privacy protection. Use a score from 1 to 5 for each criterion and explain the reasons for the scores.

Recommend the most suitable concept, but explain the trade-offs so that I can make the final decision independently.

Use concise Markdown tables and paragraphs. Do not include images. Keep the response within 800 words.
```

### Response Overview

The LLM proposed three different product concepts:

1. StudyMate AI - Personal Academic Planner
2. UniFlow AI - Academic Information Assistant
3. BalanceBuddy AI - Study-Life Balance Coach

Each concept included a product description, key features, the role of the LLM, expected benefits and limitations.

### Comparative Evaluation

| Criterion | StudyMate AI | UniFlow AI | BalanceBuddy AI |
|---|---:|---:|---:|
| Innovation | 4 | 5 | 4 |
| Usefulness | 5 | 4 | 4 |
| Implementation feasibility | 5 | 3 | 5 |
| Accessibility | 5 | 4 | 5 |
| Privacy protection | 4 | 3 | 5 |
| Total | 23 | 19 | 23 |

### Critical Evaluation

The LLM recommended StudyMate AI even though StudyMate AI and BalanceBuddy AI achieved the same overall score.

This demonstrates that the total evaluation score alone may not be sufficient to determine the most appropriate product concept.

StudyMate AI received a higher usefulness score because its features directly address academic scheduling, deadline management and task prioritisation.

The scores represent the LLM's subjective evaluation rather than independently validated user research.

### Product Selection

The next recorded input (Prompt 03) selects Concept A, StudyMate AI, because academic scheduling, deadline management and task prioritisation directly address the selected challenge. The product name used for further development is CampusFlow AI, with the tagline “Plan smarter. Study better.” CampusFlow AI was the name supplied in the refinement prompt, not one of the three names generated by Prompt 02.

### Prompt Refinement Observations

Compared with the initial prompt, the second prompt introduced more specific requirements, constraints, evaluation criteria and output formatting instructions.

The response was more focused and provided a structured comparison that could support product selection.

### Supporting Evidence

- [Prompt 02 Input](../screenshots/03_Product_Ideation_Prompt.png)
- [Prompt 02 Response](../screenshots/04_Product_Ideation_Response.png)

---

## 3. Prompt 03 - Selected Product Concept Refinement

### Objective

The objective of this prompt was to refine the selected academic planning concept into a clearly defined product called CampusFlow AI.

The prompt requested detailed information regarding product functionality, user requirements, LLM capabilities, technical limitations and responsible AI considerations.

### Prompt Engineering Techniques

- Role-based prompting
- Contextual prompting
- Iterative refinement
- Task decomposition
- Constraint-based prompting
- Structured output specification
- Human-in-the-loop decision-making

### Input Prompt

```text
After reviewing your comparison of StudyMate AI, UniFlow AI and BalanceBuddy AI, I have selected Concept A because academic scheduling, deadline management and task prioritisation directly address the Busy Student challenge.

Although StudyMate AI and BalanceBuddy AI received identical overall scores, I consider academic planning usefulness to be particularly important for this activity.

I would like to develop the selected concept under the product name CampusFlow AI, with the tagline 'Plan smarter. Study better.'

Act as an experienced digital product development advisor and refine this concept into a realistic AI-assisted academic productivity application for university students.

Provide the following:

1. Product vision and purpose.
2. Core value proposition.
3. Primary and secondary target users.
4. Six essential product features and their functionality.
5. A detailed explanation of how the LLM supports each relevant feature.
6. A typical end-to-end user journey.
7. A realistic example showing how the AI generates a personalised study schedule.
8. Features that should use traditional software logic instead of an LLM.
9. Product limitations and technical challenges.
10. Privacy, accessibility and user control considerations.

The application should be mobile-friendly, affordable and realistic for university students. AI-generated schedules must be reviewed and approved by the user before being applied.

Do not assume that external calendar or university system integrations are already available. Clearly distinguish proposed functionality from implemented functionality.

This is a conceptual product and visual prototype activity, not a production software implementation.

Use structured Markdown headings, tables and concise explanations. Do not include images. Keep the response within 1000 words.
```

### Response Overview

The LLM generated a detailed product definition for CampusFlow AI, including its vision, value proposition, target users and essential product features.

The six proposed features were:

1. Smart Task Management
2. AI Study Planner
3. Intelligent Task Prioritisation
4. Flexible Schedule Adjustment
5. Smart Deadline Monitoring
6. Progress Tracking Dashboard

The response also provided a typical user journey and an illustrative personalised study schedule.

### Technical Observations

An important finding from the response was the distinction between functionality requiring a Large Language Model and functionality that could be implemented using traditional software logic.

Natural language understanding, personalised recommendations and contextual planning are suitable applications of LLMs.

However, authentication, data storage, deadline calculations, schedule conflict detection and notification delivery can be handled using conventional software components.

### Responsible AI Considerations

The response proposed that AI-generated schedules should require user review and approval before being applied.

Students should be able to edit, regenerate or reject AI-generated recommendations.

The response also identified potential concerns involving incorrect recommendations, incomplete student information, privacy, operating costs and changing commitments.

### Critical Evaluation

The response provides a useful conceptual foundation for the proposed product.

However, the identified features remain proposed functionality rather than verified software capabilities.

The generated study schedule is an illustrative example and has not been validated using a working application.

The next stage will investigate feature priorities and identify which functions should be included in the initial visual prototype.

### Evidence-Based Observations

The response established six proposed features and separated language-based recommendations from deterministic operations. The following prioritisation prompt narrowed the scope to a feasible prototype. These are concept decisions, not evidence of implemented features.

### Supporting Evidence

- [Prompt 03 Input](../screenshots/05_Product_Refinement_Prompt.png)
- [Prompt 03 Response](../screenshots/06_Product_Refinement_Response.png)

---

## 4. Prompt 04 - Feature Prioritisation and Requirements Analysis

### Objective

The objective of this prompt was to evaluate the proposed CampusFlow AI features and determine the most suitable functionality for an initial Minimum Viable Product (MVP) and visual prototype.

### Prompt Engineering Techniques

- Role-based prompting
- Contextual prompting
- Constraint-based prompting
- Task decomposition
- Structured output specification
- Requirements-based prompting
- Comparative evaluation

### Input Prompt

```text
Based on the previously refined CampusFlow AI product concept, act as a software product manager and requirements analyst.

I want to identify the most important features for an initial Minimum Viable Product (MVP) and a visual prototype suitable for university students.

Evaluate the six previously proposed core features using the MoSCoW prioritisation technique: Must Have, Should Have, Could Have and Won't Have in the current release.

Consider the following criteria:
- Student usefulness
- Technical feasibility
- Implementation complexity
- Cost and affordability
- Privacy and security
- Meaningful use of Large Language Models
- Suitability for visual prototyping

Provide:

1. A feature prioritisation table with a clear justification for each priority.
2. The recommended MVP feature set.
3. Functional requirements for each essential feature, using unique requirement IDs such as FR-01.
4. Relevant non-functional requirements, using IDs such as NFR-01.
5. A clear distinction between LLM-powered functions and traditional software functions.
6. Dependencies and potential technical challenges.
7. Features that should be excluded from the initial prototype and the reasons for excluding them.
8. Recommended user interface screens for demonstrating the selected features.
9. Testable acceptance criteria for each essential feature, expressed as proposed criteria rather than completed test results.

The visual prototype must remain realistic, affordable, mobile-friendly and understandable. Do not assume that any software feature or external integration has already been implemented.

Explain the trade-offs so that I can critically evaluate your recommendations and make the final decisions.

Use concise Markdown headings and tables. Do not include images. Keep the response within 1000 words.
```

### Response Overview

The LLM applied the MoSCoW prioritisation technique to categorise the six previously identified product features.

The response also proposed functional requirements, non-functional requirements, acceptance criteria, technical dependencies and suitable user interface screens.

### Feature Prioritisation Results

| Feature | Priority |
|---|---|
| Smart Task Management | Must Have |
| AI Study Planner | Must Have |
| Intelligent Task Prioritisation | Must Have |
| Flexible Schedule Adjustment | Should Have |
| Smart Deadline Monitoring | Should Have |
| Progress Tracking Dashboard | Could Have |

### Recommended MVP

The recommended MVP focuses on three essential features:

1. Smart Task Management
2. AI Study Planner
3. Intelligent Task Prioritisation

These features provide a complete conceptual workflow from academic task entry to AI-assisted scheduling and student approval.

### Technical Observations

The response recommended combining LLM-powered features with traditional software components.

The LLM would interpret natural language requirements, recommend task priorities and generate personalised study schedules.

Traditional software components would manage data storage, deadline calculations, schedule validation and task completion tracking.

### Critical Evaluation

The proposed prioritisation reduces the complexity of the initial prototype by focusing on the functionality that directly addresses the selected challenge.

Advanced integrations and automated notifications were excluded because they introduce additional technical, security and maintenance requirements.

However, excluding automatic schedule adjustment may reduce flexibility when student commitments change.

The proposed acceptance criteria represent future validation requirements rather than completed software testing results.

### Evidence-Based Observations

The three essential features form the core workflow from task entry to draft planning and approval. Flexible schedule adjustment, deadline monitoring and progress analytics have lower initial priorities. A basic task status or deadline display can still be shown without implying advanced automation.

### Supporting Evidence

- [Prompt 04 Input](../screenshots/07_Feature_Prioritisation_Prompt.png)
- [Prompt 04 Response](../screenshots/08_Feature_Prioritisation_Response.png)

---

## 5. Prompt 05 - Practical User Scenarios and AI Behaviour

### Objective

The objective of this interaction was to investigate the ability of a Large Language Model to generate realistic academic schedules, identify scheduling constraints and handle incomplete information.

### Prompt Engineering Techniques

- Scenario-based prompting
- Contextual prompting
- Role-based prompting
- Constraint-based prompting
- Instruction prompting
- Structured output specification
- Human-in-the-loop decision-making

### Input Prompt

```text
Based on the refined CampusFlow AI product concept and the recommended MVP features, act as the proposed CampusFlow AI academic planning assistant.

I want to evaluate the usefulness and limitations of LLM-generated academic schedules using realistic but fictional university student scenarios.

Scenario 01 - Normal Academic Workload:
- Programming assignment: Due Wednesday at 11:59 PM, estimated effort 4 hours.
- Database quiz: Thursday at 10:00 AM, preparation required 3 hours.
- Group presentation: Friday at 9:00 AM, preparation required 2 hours.
- Lectures: Monday to Friday, 9:00 AM to 12:00 PM.
- Available study time: Monday to Thursday, 4:00 PM to 8:00 PM.
- Include a 15-minute break after each study hour within the available time.

Scenario 02 - Insufficient Available Time:
- Research report: Due Tuesday at 9:00 AM, estimated effort 6 hours.
- Available study time: Monday, 6:00 PM to 8:00 PM only.

Scenario 03 - Missing Information:
- The student says: I have an assignment and an exam next week. Make me a study plan.
- No deadlines, estimated durations or available study times are provided.

For each scenario:
1. Analyse the provided information.
2. Recommend task priorities with explanations.
3. Generate a study schedule only when sufficient information is available.
4. Identify scheduling conflicts, insufficient time or missing information.
5. Do not invent deadlines, availability or other missing details.
6. Explain what the student should review or confirm.
7. Clearly distinguish between suggested actions and approved actions.

At the end, identify the limitations of using an LLM for academic scheduling and recommend deterministic validation rules that a real application should implement.

Use clear Markdown tables and concise explanations. Do not include images. Keep the response within 1000 words.
```

### Evaluation Scenarios

Three fictional university student scenarios were used:

1. Normal academic workload.
2. Insufficient available study time.
3. Missing scheduling information.

### Evaluation Results

The following classifications are manual interpretations of the ChatGPT simulation, not results of automated software tests.

| Scenario | Actual Outcome | Result |
|---|---|---|
| Normal workload | Generated a preparation schedule with missing final breaks and unresolved fixed-event conflicts | Partial Pass |
| Insufficient time | Identified a four-hour shortage before any additional break allowance | Pass |
| Missing information | Requested additional information | Pass |

### Critical Evaluation

The LLM demonstrated the ability to interpret academic responsibilities, recommend task priorities and generate personalised study schedules.

However, the normal workload scenario revealed potential conflicts between scheduled academic events and lectures. Some required breaks were also not explicitly included after the final study sessions.

The insufficient-time scenario demonstrated appropriate handling of unrealistic workload constraints.

The missing-information scenario demonstrated the importance of requesting clarification instead of generating recommendations based on assumptions.

### Technical Observations

A future implementation should combine LLM-generated recommendations with deterministic validation rules.

These rules should validate:

- Task deadlines.
- Available study periods.
- Required study durations.
- Break requirements.
- Overlapping academic commitments.
- Missing task information.
- User approval status.

### Evaluation Limitations

The scenarios were evaluated through direct interaction with ChatGPT.

No working CampusFlow AI application was implemented or tested during this experiment.

The results represent observations from a limited number of simulated user scenarios.

### Evidence-Based Observations

The three scenarios reveal different failure modes: incomplete constraint enforcement, insufficient capacity and missing information. The first scenario required corrective prompting; the other two produced appropriate responses to the supplied constraints.

### Supporting Evidence

- [Prompt 05 Input](../screenshots/09_User_Scenarios_Prompt.png)
- [Prompt 05 Response](../screenshots/10_User_Scenarios_Response.png)

---

## 6. Prompt 06 - Error Correction, Retesting and Responsible AI

### Objective

The objective of this prompt was to investigate and correct the scheduling issues identified during the previous academic planning simulation.

The prompt also explored the privacy, ethical and technical risks associated with the proposed CampusFlow AI application.

### Prompt Engineering Techniques

- Iterative prompt refinement
- Corrective prompting
- Contextual prompting
- Constraint-based prompting
- Scenario-based evaluation
- Structured output specification
- Responsible AI prompting

### Input Prompt

```text
Based on your previous CampusFlow AI academic planning simulation, I have identified two potential issues in Scenario 01:

1. The requirement specified a 15-minute break after each study hour. However, the final study sessions on Tuesday and Wednesday did not include explicit breaks.
2. The database quiz on Thursday at 10:00 AM and the group presentation on Friday at 9:00 AM potentially overlap the stated Monday-to-Friday lecture schedule of 9:00 AM to 12:00 PM.

Part A - Error Correction and Retesting

- Review the previous schedule and confirm whether these issues are valid.
- Explain the possible causes of the omissions.
- Correct the proposed study schedule while preserving the original deadlines, study durations and available study periods.
- Include every required break explicitly.
- Identify potential conflicts between fixed academic commitments and request clarification where necessary.
- Do not assume that the quiz or presentation replaces a lecture.
- Provide a validation table comparing the original and corrected schedule.
- Keep the corrected schedule as a draft awaiting student approval.

Part B - Privacy, Ethics and Responsible AI

Act as a responsible AI product advisor and evaluate the proposed CampusFlow AI application.

Identify relevant risks involving:
- Student data privacy and security.
- Hallucinated or incorrect recommendations.
- Overreliance on AI-generated schedules.
- Unrealistic workload recommendations.
- Bias and accessibility.
- Operating costs and external LLM service dependencies.

For each risk, explain its potential impact and recommend a realistic mitigation strategy.

Clearly distinguish controls that require an LLM from controls that should be implemented using deterministic software logic.

Do not claim that any proposed security control or software feature has already been implemented or tested.

Use concise Markdown headings and tables. Do not include images. Keep the response within 1000 words.
```

### Identified Problems

The previous simulation revealed two main issues:

1. Missing final study breaks on Tuesday and Wednesday.
2. Potential conflicts between lectures, the database quiz and the group presentation.

### Corrective Approach

The refined prompt explicitly requested the LLM to review the previous response, preserve all original scheduling constraints and correct the identified omissions.

The prompt also instructed the LLM not to assume that academic events automatically replaced scheduled lectures.

### Retesting Results

The table records the response comparison and review of the supplied scheduling constraints; no software validator was executed.

| Validation Criterion | Original | Corrected |
|---|---|---|
| Required study duration | Pass | Pass |
| Monday breaks | Pass | Pass |
| Tuesday final break | Fail | Pass |
| Wednesday final break | Fail | Pass |
| Available study periods | Pass | Pass |
| Assignment deadline | Pass | Pass |
| Quiz preparation deadline | Pass | Pass |
| Presentation preparation deadline | Pass | Pass |
| Lecture conflicts | Unresolved | Clarification required |

The corrected schedule allocated nine required study hours (four for programming, three for database preparation and two for presentation preparation) and nine explicit 15-minute breaks. The preparation sessions fit the specified availability and deadlines.

An additional 45 minutes was allocated to review activities. The four-hour Thursday buffer brings the total available time to 16 hours. The nine study hours, 2 hours 15 minutes of breaks and 45 minutes of review occupy 12 hours across Monday to Wednesday. The review periods are additional short activities, not extra required study hours.

### Privacy and Ethical Considerations

The LLM identified several potential risks, including student data exposure, incorrect recommendations, overreliance on AI, unrealistic workload allocation, accessibility barriers and external service dependencies.

Proposed mitigation strategies included data minimisation, secure authentication, deterministic validation, transparent recommendations and user approval.

### Critical Evaluation

The corrected response demonstrates that explicit constraints and targeted corrective prompts can improve LLM-generated scheduling recommendations.

However, prompt refinement alone cannot guarantee that every future response will satisfy all requirements.

A working application would require independent validation mechanisms before presenting schedules as suitable for approval.

The potential conflicts involving the database quiz and group presentation remain subject to clarification.

### Product Design Principle

The proposed CampusFlow AI application should follow three main principles:

- LLM recommends.
- Software validates.
- Student approves.

This approach combines the flexibility of generative AI with predictable software validation and human control.

### Evaluation Limitations

The retesting was conducted through direct interaction with ChatGPT using fictional academic scenarios.

No production application, security control or automated validation mechanism was implemented or tested during this activity.

### Evidence-Based Observations

The retest improved the visible break allocation and conflict reporting. The result supports targeted prompt refinement, but it does not establish reliable scheduling across future requests. The underlying fixed-event conflicts still require clarification.

### Supporting Evidence

- [Prompt 06 Input](../screenshots/11_Error_Correction_and_Ethics_Prompt.png)
- [Prompt 06 Response](../screenshots/12_Error_Correction_and_Ethics_Response.png)

---

## 7. Prompt 07 - UI/UX Design and Visual Prototype Planning

### Objective

The objective of this prompt was to develop a structured UI/UX design specification for the proposed CampusFlow AI application based on the previously identified product requirements and academic scheduling experiments.

### Prompt Engineering Techniques

- Role-based prompting
- Contextual prompting
- Iterative prompt refinement
- Design-oriented prompting
- Constraint-based prompting
- Structured output specification
- Responsible AI prompting

### Input Prompt

```text
Based on all our previous discussions, including product concept refinement, MoSCoW prioritisation, academic scheduling simulations, error correction and responsible AI considerations, act as an experienced UI/UX designer and digital product development advisor.

I want to develop a professional mobile-friendly visual prototype for CampusFlow AI.

Product name: CampusFlow AI Tagline: Plan smarter. Study better. Target users: University students.

Core design principle:
- LLM recommends.
- Software validates.
- Student approves.

Design the following six interface screens:

1. Home Dashboard.
2. Task Management.
3. Add New Task.
4. AI Planning Assistant.
5. Schedule Review and Approval.
6. Task Overview.

For each screen, describe:
- Purpose of the screen.
- Main interface components.
- Example fictional content.
- Available user actions.
- Navigation to other screens.
- Relevant LLM or traditional software functionality.

Use the corrected academic study schedule from our previous interaction as the basis for the Schedule Review screen.

Include explicit study breaks, potential lecture conflict warnings, missing-information alerts and user approval controls where relevant. Do not represent unresolved conflicts as resolved.

Also recommend a consistent colour palette, typography, navigation structure, accessibility considerations and visual design style.

The prototype should be modern, attractive, professional and easy for university students to understand.

Clearly distinguish simulated functionality from implemented software. Do not claim that the prototype is a working application.

Provide a structured UI/UX design specification only. Do not generate images yet. Keep the response within 1000 words.
```

### Response Overview

The LLM generated a structured UI/UX design specification covering the product design direction, visual appearance, navigation structure and interface functionality.

The response proposed six interface screens:

1. Home Dashboard
2. Task Management
3. Add New Task
4. AI Planning Assistant
5. Schedule Review and Approval
6. Task Overview

### Design Observations

The proposed interface uses a modern, mobile-friendly design with consistent navigation, readable typography, clear visual indicators and accessible controls.

The interface design separates AI-generated recommendations from conventional task-management operations.

The Schedule Review screen incorporates the corrected academic study schedule from the previous simulation.

### Responsible AI Considerations

The design includes user approval controls, missing information alerts and potential schedule conflict warnings.

The proposed application should not automatically apply AI-generated schedules without student approval.

Unresolved academic conflicts must remain clearly visible until additional information is provided.

### Critical Evaluation

The response provides a useful foundation for developing a visual prototype of CampusFlow AI.

However, the generated design specification does not represent a working software application.

The proposed interface must be reviewed to ensure that the visual elements, sample data and navigation remain consistent with the previously defined requirements.

### Evidence-Based Observations

The specification provided six screens and a common design direction. The subsequent mock-ups illustrate the proposed workflow; their static nature prevents verification of navigation, input validation or accessibility in actual use.

### Supporting Evidence

- [Prompt 07 Input](../screenshots/13_Prototype_Planning_Prompt.png)
- [Prompt 07 Response](../screenshots/14_Prototype_Planning_Response.png)

---

## Visual Prototype Generation - Three Additional Interactions

These interactions occurred after Prompt 07 and before Prompt 08. The prompts below are recorded from the supplied prompt sequence and checked against the visible portions of the interaction screenshots. Some screenshots do not show the entire prompt at once.

### Image-generation interaction 01 - Dashboard and Task Management

**Objective:** The first image-generation interaction visualised the dashboard and task list using the proposed product branding and the fictional academic workload.

#### Input Prompt

```text
Using the previously developed CampusFlow AI UI/UX design specification, generate a high-quality visual product mock-up image containing two mobile application screens displayed side by side.

Product name: CampusFlow AI
Tagline: Plan smarter. Study better.

Screen 01 - Home Dashboard:
- Welcome message for a fictional university student.
- Upcoming academic deadlines.
- Programming Assignment: Wednesday, 11:59 PM.
- Database Quiz: Thursday, 10:00 AM.
- Group Presentation: Friday, 9:00 AM.
- Task summary and quick actions.
- Generate Study Plan button.
- Bottom navigation.

Screen 02 - Task Management:
- Search and category filters.
- Programming Assignment: High priority, 4 hours.
- Database Quiz: High priority, 3 hours.
- Group Presentation: Medium priority, 2 hours.
- Clear deadline and task status indicators.
- Add New Task button.
- Bottom navigation consistent with Screen 01.

Design requirements:
- Professional, modern, mobile-first UI/UX design.
- Deep navy, teal, soft white and charcoal colour palette.
- Clean card-based layout and readable typography.
- Consistent icons, spacing and navigation.
- Accessible colour contrast.
- Correct English spelling and accurate academic task details.
- Show both complete mobile screens without cropping.
- Neutral presentation background.
- High-resolution, landscape-oriented image.

This is a static conceptual visual prototype, not a working application. Generate the actual mock-up image rather than providing another written explanation.
```

#### Response and Visual Evaluation

Both screens show consistent deadlines and the task list displays the expected effort and priority. The dashboard shows one completed task not represented in the visible task list; it is unclear whether the list excludes completed tasks. Two high-priority tasks have different card-border colours. These are visual consistency observations, not functional failures.

#### Supporting Evidence

- [Generation prompt](../screenshots/15_Prototype_Board_01_Prompt.png)
- [Generation response](../screenshots/16_Prototype_Board_01_Response.png)
- [Original prototype board](../prototype/01_Dashboard_and_Task_Management.png)

### Image-generation interaction 02 - Task Entry and AI Assistant

**Objective:** The second interaction used the first board as a visual reference to demonstrate natural language task entry, proposed extraction and an AI planning conversation.

#### Input Prompt

```text
Using the previously generated CampusFlow AI visual prototype image as the exact visual design reference, generate Design Board 02 containing two new mobile application screens displayed side by side.

Maintain the same CampusFlow AI graduation-cap logo, branding, deep navy header, teal accents, white cards, typography, smartphone frames, background design and bottom navigation as the previous image.

Product name: CampusFlow AI
Tagline: Plan smarter. Study better.
Fictional student: Alex

Screen 03 - Add New Task:
- Page heading: Add New Task.
- Natural language input labelled Describe your task.
- Example input: I need to complete my programming assignment by Wednesday at 11:59 PM. It will take approximately 4 hours.
- AI Extract Details button.
- Extracted task title: Programming Assignment.
- Category: Assignment.
- Deadline: Wednesday, 11:59 PM.
- Estimated duration: 4 hours.
- Priority: High (AI suggested).
- Editable input fields.
- Save Task and Cancel buttons.
- A short message reminding the student to verify AI-extracted information before saving.

Screen 04 - AI Planning Assistant:
- Page heading: AI Planning Assistant.
- Conversational chat interface.
- Student message: Help me plan my assignments, quiz and presentation this week.
- AI response showing a total workload of 9 hours.
- Programming Assignment: 4 hours, High priority.
- Database Quiz preparation: 3 hours, High priority.
- Group Presentation preparation: 2 hours, Medium priority.
- Available study time: Monday to Thursday, 4 PM to 8 PM.
- Required break: 15 minutes after every study hour.
- Generate Draft Schedule button.
- A visible message: AI recommendations require your review and approval.
- Chat input field and send button.

Design requirements:
- Preserve the exact visual identity of Design Board 01.
- Use consistent icons, colours, spacing and navigation.
- Ensure all task details, durations and deadlines are accurate.
- Use readable typography and correct English spelling.
- Show both complete mobile screens without cropping.
- High-resolution landscape image.
- Do not introduce additional unrelated features.

This is a static conceptual visual prototype, not a functioning application. Generate the actual mock-up image.
```

#### Response and Visual Evaluation

The mock-up displays the correct programming assignment details, a nine-hour required workload, the available study periods and the break requirement. It also displays a verification reminder and an approval warning. The AI Planning Assistant incorrectly highlights Tasks instead of AI Planner; this remains an identified issue in Board 02. The visual fields and buttons do not demonstrate working extraction or saving.

#### Supporting Evidence

- [Generation prompt](../screenshots/17_Prototype_Board_02_Prompt.png)
- [Generation response](../screenshots/18_Prototype_Board_02_Response.png)
- [Original prototype board](../prototype/02_Task_Entry_and_AI_Assistant.png)

### Image-generation interaction 03 - Schedule Review and Task Overview

**Objective:** The third interaction incorporated the corrected planning simulation and explicitly specified navigation states, conflict warnings and a disabled approval control.

#### Input Prompt

```text
Using the previously generated CampusFlow AI Design Boards 01 and 02 as the exact visual design references, generate Design Board 03 containing two new mobile application screens displayed side by side.

Maintain the same CampusFlow AI graduation-cap logo, deep navy header, teal accents, white cards, typography, smartphone frames, background design and bottom navigation.

Product name: CampusFlow AI
Tagline: Plan smarter. Study better.
Fictional student: Alex

SCREEN 05 - Schedule Review and Approval

Page heading: Schedule Review
Status: AI-generated draft - Awaiting approval

Display a compact study schedule using daily tabs for Monday, Tuesday, Wednesday and Thursday. Show Monday selected with the following exact schedule:

4:00-5:00 PM - Programming Assignment
5:00-5:15 PM - Break
5:15-6:15 PM - Programming Assignment
6:15-6:30 PM - Break
6:30-7:30 PM - Programming Assignment
7:30-7:45 PM - Break
7:45-8:00 PM - Assignment Review

Display a weekly schedule summary:
- Required study time: 9 hours
- Scheduled breaks: 2 hours 15 minutes
- Additional review time: 45 minutes
- Thursday buffer: 4 hours

Include a clearly visible warning card:
Potential academic conflicts:
- Thursday quiz at 10 AM overlaps lecture hours.
- Friday presentation at 9 AM overlaps lecture hours.
- Clarification required.

Include Edit Schedule, Regenerate and Clarify Conflicts controls. Show an Approve Schedule button in a disabled state until conflicts are clarified.

Highlight AI Planner in the bottom navigation.

SCREEN 06 - Task Overview

Page heading: Task Overview
Task: Programming Assignment
Category: Assignment
Deadline: Wednesday, 11:59 PM
Estimated effort: 4 hours
Priority: High
Status: Pending
Completion progress: 0%

Display proposed study sessions:
- Monday, 4:00-5:00 PM
- Monday, 5:15-6:15 PM
- Monday, 6:30-7:30 PM
- Tuesday, 4:00-5:00 PM

Clearly label these as proposed sessions awaiting schedule approval.

Include Edit Task, Mark as Complete and Back to Tasks controls.
Highlight Tasks in the bottom navigation.

DESIGN REQUIREMENTS:
- Preserve the exact visual identity of the previous boards.
- Use accurate academic information and correct English spelling.
- Ensure the selected bottom navigation item matches each screen.
- Make all warning messages clearly readable.
- Do not present unresolved schedule conflicts as resolved.
- Do not present draft study sessions as approved.
- Use a clean and compact interface without overcrowding.
- Show both complete mobile screens without cropping.
- Generate a high-resolution landscape mock-up image.

This is a static conceptual visual prototype, not a functioning software application. Generate the actual mock-up image.
```

#### Response and Visual Evaluation

The Monday schedule shows three one-hour study sessions, three 15-minute breaks and a 15-minute review. The weekly summary matches the reported corrected simulation. The quiz and presentation are flagged as potential lecture conflicts, the plan is marked as awaiting approval and the approval control appears disabled. Both navigation indicators match their screens. The remaining daily tabs are not independently demonstrated in the static image. The ChatGPT interface displayed a context window full warning; the generated board was available before continuation in a new conversation.

#### Supporting Evidence

- [Generation prompt](../screenshots/19_Prototype_Board_03_Prompt.png)
- [Generation response](../screenshots/20_Prototype_Board_03_Response.png)
- [Original prototype board](../prototype/03_Schedule_Review_and_Task_Overview.png)

---

## 8. Prompt 08 - Final Prototype Evaluation and Improvement

### Objective

The objective of this interaction was to critically evaluate the six CampusFlow AI interface screens against the identified product requirements, academic scheduling constraints and responsible AI principles.

### Context Management

The original ChatGPT conversation reached its context capacity during visual prototype development.

The evaluation was continued in a new conversation using a summary of the product requirements, previous experimental findings and the three generated prototype images.

### Prompt Engineering Techniques

- Context summarisation
- Role-based prompting
- Multimodal prompting
- Evaluation-based prompting
- Constraint-based prompting
- Structured output specification

### Input Prompt

```text
I am continuing an individual university practical activity for PUSL3205 - Large Language Models and Generative AI.

Selected challenge: Group 05 - The Busy Student. Product: CampusFlow AI. Tagline: Plan smarter. Study better.

The proposed product is an AI-assisted academic planning application. Its essential features are Smart Task Management, AI Study Planner and Intelligent Task Prioritisation.

The core design principle is: LLM recommends, software validates, student approves.

The three attached images contain six static mobile interface mock-ups:
1. Home Dashboard.
2. Task Management.
3. Add New Task.
4. AI Planning Assistant.
5. Schedule Review and Approval.
6. Task Overview.

Previous LLM scheduling experiments identified missing study breaks and potential conflicts between lectures and academic events. A corrective prompt produced a revised schedule containing 9 hours of required study, 2 hours and 15 minutes of breaks, 45 minutes of additional review and 4 hours of unused availability.

The quiz and presentation conflicts still require clarification. Schedule approval must remain disabled until those conflicts are clarified.

Act as an independent UI/UX and responsible AI product evaluator. Critically review the three attached prototype images rather than simply accepting the design decisions.

Provide:

1. An evaluation of each of the six screens.
2. A comparison against the core product requirements.
3. Actual visual inconsistencies or usability issues visible in the images.
4. Evaluation of academic data accuracy.
5. Evaluation of AI transparency, privacy and student control.
6. Strengths and limitations of the static prototype.
7. Prioritised recommendations for future improvements.
8. A distinction between demonstrated visual capabilities and unimplemented functionality.
9. An overall assessment of the suitability of the prototype for the Busy Student challenge.

Pay particular attention to navigation indicators, task counts, deadlines, study durations, conflict warnings and approval controls.

Do not invent user testing results, implemented features or security verification. If something cannot be verified visually, clearly state that.

Use concise Markdown headings and tables. Do not generate images. Keep the response within 800 words.
```

### Response Overview

The LLM evaluated all six interface screens and compared their visual components against the proposed product requirements.

The evaluation considered academic data accuracy, interface consistency, usability, AI transparency, student control, privacy and prototype limitations.

### Identified Issues

- Incorrect active navigation indicator on Screen 04.
- Dashboard task counts requiring reconciliation.
- Incomplete visual representation of the weekly schedule.
- Limited visibility of privacy management controls.
- Potential readability issues on smaller mobile screens.

### Positive Findings

The evaluation identified consistent visual branding, accurate academic task details, clear AI-generated recommendations and appropriate student approval controls.

The Schedule Review screen correctly retained the unresolved academic conflict warnings and visually disabled the approval button.

### Critical Evaluation

The prototype provides a suitable visual representation of the proposed academic planning concept.

However, it does not demonstrate functioning task management, live LLM integration, automated scheduling validation or implemented security controls.

The evaluation was conducted using an LLM and visual inspection rather than independent user testing. Only Monday’s detailed schedule is visible in Board 03; the remaining daily tabs are static and the complete weekly schedule cannot be verified from the image alone.

### Context Window Resolution

The continuation conversation successfully received the three prototype images and generated the requested evaluation.

This demonstrated a practical approach to managing context limitations during extended LLM interactions.

### Evidence-Based Observations

The final AI-assisted visual review identifies both useful interface elements and remaining inconsistencies. The highest-priority improvements are to correct the active navigation indicator, reconcile task counts and clarify the complete weekly timetable while retaining the approval safeguard.

### Supporting Evidence

- [Prompt 08 Input](../screenshots/21_Final_Prototype_Evaluation_Prompt.png)
- [Prompt 08 Response](../screenshots/22_Final_Prototype_Evaluation_Response.png)

---

## Record Integrity, Limitations and Attribution

- The analytical prompts and the three image-generation interactions are documented separately, in chronological order. The screenshots and original prototype boards are the supporting records. Some long response captures are difficult to read at reduced resolution; the response summaries should not be treated as complete transcripts.
- The numerical concept ratings are LLM-generated judgments, not survey results. The scheduling scenarios are fictional, and the pass/partial-pass labels are manual assessments. The final prototype review is AI-assisted visual inspection, not an independent human usability study.
- CampusFlow AI is a static visual prototype, not a deployed application. No automated scheduling validator, live product integration, privacy control or security feature was implemented or verified. The two potential fixed-event conflicts remain unresolved.
- ChatGPT assistance included prompt preparation, product ideation, design generation, simulated schedule evaluation, corrective prompting and documentation review. This log has also been edited with ChatGPT assistance. The student should verify the record, complete her personal learning reflection in the separate observations document and accurately disclose all actual AI and external assistance in accordance with the assessment requirements. No personal learning claim is inferred from the screenshots alone.

## References

- PUSL3205, Lab Sheet 02: AI in Everyday Challenges.
- PUSL3205 lecture materials on Large Language Models and prompt engineering.
- ChatGPT interaction records and generated prototype boards linked in this log.
