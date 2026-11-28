# Product Features and Functionality

## 1. Introduction

CampusFlow AI is a proposed AI-assisted academic productivity application that helps university students organise academic responsibilities, prioritise tasks and develop personalised study schedules.

The MoSCoW technique was used during LLM-assisted product development to identify the essential features for the initial Minimum Viable Product (MVP).

## 2. Feature Prioritisation

| Feature | Priority |
|---|---|
| Smart Task Management | Must Have |
| AI Study Planner | Must Have |
| Intelligent Task Prioritisation | Must Have |
| Flexible Schedule Adjustment | Should Have |
| Smart Deadline Monitoring | Should Have |
| Progress Tracking Dashboard | Could Have |

## 3. Essential Product Features

### 3.1 Smart Task Management

This feature would allow students to create, organise, edit and remove academic tasks.

Task information may include the task title, description, category, deadline, estimated duration and completion status.

Natural language input would help students describe academic responsibilities without completing complex forms.

### 3.2 AI Study Planner

The AI Study Planner would generate personalised study schedules using information about student responsibilities, deadlines, estimated workload and available study time.

Students would be able to review and modify recommendations before approving the final schedule.

Conventional scheduling logic would validate the proposed time slots and identify potential conflicts.

### 3.3 Intelligent Task Prioritisation

This feature would recommend task priorities based on deadlines, estimated effort, academic importance and available study time.

The LLM would provide understandable explanations for its recommendations.

Students would retain the ability to modify task priorities.

## 4. Supporting Features

### 4.1 Flexible Schedule Adjustment

The proposed feature would recommend alternative schedules when academic commitments or available study time change.

### 4.2 Smart Deadline Monitoring

The application would display upcoming deadlines and identify tasks requiring immediate attention.

### 4.3 Progress Tracking Dashboard

The dashboard would provide an overview of pending and completed tasks.

Advanced progress analytics are outside the initial scope.

## 5. Proposed Functional Requirements

| ID | Functional Requirement |
|---|---|
| FR-01 | Allow students to create, edit and delete tasks. |
| FR-02 | Record deadlines, descriptions and estimated task durations. |
| FR-03 | Accept natural language task descriptions. |
| FR-04 | Categorise academic and personal activities. |
| FR-05 | Generate AI-assisted task prioritisation recommendations. |
| FR-06 | Generate personalised study schedules. |
| FR-07 | Explain AI-generated recommendations. |
| FR-08 | Detect conflicts involving study sessions and fixed commitments; validate deadlines, availability, study durations and required breaks before approval. |
| FR-09 | Allow users to edit, regenerate or reject schedules, and approve them only after validation and clarification of unresolved conflicts. |
| FR-10 | Save approved schedules and track task completion. |

These requirements consolidate the proposed functionality and the validation improvements identified during the later scheduling simulations. They are not a claim that a working application has been built.

## 6. Proposed Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Usability | Provide a simple and understandable interface. |
| NFR-02 | Responsiveness | Support smartphone, tablet and laptop screens. |
| NFR-03 | Performance | Provide timely feedback during AI operations. |
| NFR-04 | Privacy | Minimise the personal information collected. |
| NFR-05 | Security | Protect stored student information. |
| NFR-06 | Reliability | Validate AI-generated schedules before approval. |
| NFR-07 | Affordability | Minimise unnecessary LLM usage and operating costs. |
| NFR-08 | Transparency | Clearly identify AI-generated recommendations. |
| NFR-09 | Accessibility | Provide readable text and accessible navigation. |
| NFR-10 | User Control | Require approval before applying generated schedules. |

## 7. Role of Large Language Models

| LLM-Powered Function | Traditional Software Function |
|---|---|
| Interpret natural language input | Store and retrieve tasks |
| Understand assignment requirements | Calculate remaining time |
| Recommend task priorities | Validate dates and times |
| Generate study schedules | Detect overlapping activities |
| Explain recommendations | Save approved schedules |
| Interpret schedule change requests | Calculate task completion statistics |

## 8. Proposed Acceptance Criteria

| ID | Feature | Acceptance Criteria |
|---|---|---|
| AC-01 | Task Management | A student can enter a task with a title, deadline and estimated duration. |
| AC-02 | Task Management | An existing task can be edited or removed. |
| AC-03 | AI Study Planner | A draft schedule is generated when the required task and availability information is supplied; otherwise, clarification is requested. |
| AC-04 | AI Study Planner | Proposed study sessions do not overlap fixed commitments, exceed availability or miss deadlines; required durations and breaks are checked. Insufficient time is flagged rather than hidden. |
| AC-05 | Task Prioritisation | The system recommends task priorities with understandable explanations. |
| AC-06 | User Approval | The schedule remains a draft until validated and approved by the student; approval is blocked while academic conflicts require clarification. |
| AC-07 | User Control | The student can edit or reject a proposed schedule before approval. |

These acceptance criteria are intended for future validation. They do not represent completed software tests.

## 9. Features Excluded from Initial Scope

- Advanced automatic notifications
- Automatic schedule adjustment
- Advanced progress analytics
- Google Calendar integration
- University LMS integration
- Group project collaboration

These features may be considered during future development after evaluating the initial product concept.

## 10. Technical Dependencies and Challenges

A future working application would require an LLM service, a data storage mechanism, scheduling validation logic and a suitable user interface.

Potential challenges include incorrect AI recommendations, incomplete task information, response latency, operating costs and student data privacy.

## 11. Implementation Status

CampusFlow AI is a conceptual product represented by six static interface mock-ups across three design boards. The scheduling scenarios were evaluated separately through ChatGPT interactions.

The requirements and features described in this document represent proposed functionality rather than implemented software capabilities.

## 12. References and Evidence

- [Product Development](03_Product_Development.md)
- [Prompt Engineering Log](../prompts/Prompt_Engineering_Log.md)
- [Feature Prioritisation Response](../screenshots/08_Feature_Prioritisation_Response.png)
