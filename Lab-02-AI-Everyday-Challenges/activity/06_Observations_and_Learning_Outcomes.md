# Observations and Learning Outcomes

## 1. Practical Overview

This laboratory explored the use of Large Language Models as product-development partners for addressing everyday university student challenges.

CampusFlow AI was developed as a conceptual academic planning product through eight analytical prompts, iterative refinement, scheduling simulations and AI-assisted visual prototype generation.

## 2. Key Experimental Observations

### 2.1 Prompt Engineering

The first prompt produced a broad analysis with extensive explanations and visual elements. Later prompts introduced specific constraints, word limits, Markdown tables and instructions to omit unnecessary images. These changes made the subsequent responses more focused and easier to compare, although explicit instructions did not eliminate all errors.

### 2.2 Product Decision-Making

StudyMate AI and BalanceBuddy AI both received 23/25 in the LLM-generated comparison, while UniFlow AI received 19/25. The academic planning concept was selected because its higher usefulness rating and proposed features aligned more directly with scheduling, deadlines and task prioritisation. The scores were subjective suggestions, not results from independent user research. The selected concept was refined under the name CampusFlow AI.

### 2.3 Scheduling Accuracy

The initial normal-workload simulation allocated the required nine hours of study but omitted explicit final breaks on Tuesday and Wednesday and did not adequately flag potential overlaps between lectures and the quiz and presentation. The insufficient-time scenario identified a four-hour shortage, and the missing-information scenario requested clarification.

The corrective prompt produced a revised schedule with nine required study hours, nine 15-minute breaks, 45 minutes of additional review and four hours of unused Thursday availability. The two potential academic event conflicts were flagged but remain unresolved until further information is supplied. These outcomes show why independent validation and human approval are needed.

### 2.4 Context Window Management

The original ChatGPT conversation displayed a context window full warning during prototype development. A continuation conversation was opened with a summary of the product requirements, earlier findings and three prototype images. This enabled the final evaluation of all six screens without having to repeat the entire development process.

### 2.5 Visual Prototype Development

Three image-generation interactions produced six static interface mock-ups. The boards communicate the product concept, task-entry workflow, AI recommendations and approval controls in a consistent visual style. However, the AI Planning Assistant screen highlights Tasks rather than AI Planner, the dashboard task count requires clarification, and only Monday's detailed schedule is visible.

The final review also identified limited visibility of privacy controls and potential readability concerns. These are visual evaluation findings, not results from functional software or formal usability testing.

## 3. Limitations

- Limited number of fictional scheduling scenarios.
- Subjective LLM-generated product evaluation scores.
- No formal user interviews or usability studies.
- No functioning application implementation.
- No automated scheduling validation.
- No formal security or accessibility testing.

## 4. Future Improvements

- Correct the navigation and task-count inconsistencies.
- Develop complete weekly schedule views.
- Create an interactive prototype.
- Introduce deterministic scheduling validation.
- Develop privacy management controls.
- Conduct usability and accessibility testing.

## 5. Learning Outcomes

### 5.1 Understanding Large Language Models

The practical demonstrated how Large Language Models can support problem analysis, product development, natural language understanding and decision-support activities.

It also demonstrated that LLM-generated information requires evaluation because the responses may contain incorrect assumptions, inconsistencies or omissions.

### 5.2 Prompt Engineering

The activity demonstrated several prompt engineering techniques, including role-based prompting, contextual prompting, constraint-based prompting, scenario-based prompting and iterative refinement.

The interactions showed how providing clear instructions, specific constraints and structured output requirements can improve the relevance and usefulness of responses.

### 5.3 Product Development and Requirements Analysis

The product development process demonstrated the importance of identifying user needs, comparing alternative product concepts and defining realistic functional and non-functional requirements.

The MoSCoW prioritisation technique provided a structured approach to identifying essential product features and controlling the initial development scope.

### 5.4 Critical Evaluation of AI Responses

The academic planning simulations demonstrated that AI-generated recommendations should not be accepted without checking their accuracy.

Missing study breaks and potential academic scheduling conflicts highlighted the importance of independently validating LLM-generated outputs.

### 5.5 Troubleshooting and Iterative Improvement

The corrective prompting exercise demonstrated how identified problems can be addressed by refining instructions and repeating the evaluation.

The context window limitation also demonstrated the importance of managing conversation length and providing relevant summaries when continuing extended LLM activities.

### 5.6 Visual Prototype Development

The generation of six interface screens demonstrated how generative AI can support rapid visual prototyping and product concept communication.

However, the identified navigation and task-count inconsistencies showed that generated interface designs still require manual inspection and refinement.

### 5.7 Responsible AI

The activity highlighted the importance of protecting student information, maintaining transparency and allowing users to retain control over AI-generated recommendations.

The proposed design principle combines three important responsibilities:

- LLM recommends.
- Software validates.
- Student approves.

### 5.8 Technical and Documentation Skills

The practical involved structured Markdown documentation, systematic evidence collection, product requirements analysis, experimental evaluation and GitHub-based portfolio organisation.

These activities demonstrate the importance of recording the development process, including unsuccessful outputs and unresolved limitations, rather than presenting only the final product.

## 6. Conclusion

This laboratory investigated the use of Large Language Models as product development partners for addressing the everyday challenges experienced by busy university students.

CampusFlow AI was developed as a conceptual AI-assisted academic planning solution through eight analytical LLM interactions and three visual prototype generation activities.

The scheduling simulations demonstrated both the capabilities and limitations of LLM-generated recommendations.

Iterative prompt refinement improved the generated outputs, while critical evaluation identified areas requiring further development.

The final prototype demonstrates a potential approach to academic task management, intelligent prioritisation and personalised study planning.

However, further software implementation, independent validation and user testing would be necessary before the concept could be considered a reliable working application.

## 7. Assistance and References

### Learning Resources

- PUSL3205 - Large Language Models and Generative AI.
- Lab Sheet 02 - AI in Everyday Challenges.
- PUSL3205 lecture materials provided for the laboratory.

### AI and External Assistance

ChatGPT was used during problem exploration, product concept development, prompt engineering, academic planning simulations, visual prototype generation, critical evaluation, documentation preparation and presentation development.

External technical and documentation support was also received during practical portfolio preparation.

The original LLM interactions and generated outputs are documented in the Prompt Engineering Log and supporting evidence folders.

The official AI Declaration Form must accurately reflect the assistance received.

### Supporting Documentation

- [Prompt Engineering Log](../prompts/Prompt_Engineering_Log.md)
- [Challenges and Troubleshooting](05_Challenges_and_Troubleshooting.md)
- [Product Development](03_Product_Development.md)
- [Visual Prototype](../prototype/Prototype_Description.md)
