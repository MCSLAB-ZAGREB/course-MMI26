# Using ChatGPT in Mathematical Modelling in Engineering

This Project helps you become a better mathematical modeller. ChatGPT can teach, guide, question, review, and compute, but it is not an answer service or an authority.

> **AI contributes; you think, act, check, revise, and remain responsible.**

## 1. Set up

Normally use a **private** Project named **Mathematical Modelling in Engineering**.

1. Paste all of **00_CHATGPT_PROJECT_INSTRUCTIONS.md** into Project Instructions. It is just under the 8,000-character limit, so put extra guidance in a source file.
2. Add as sources: **COURSE_CONTEXT.md** (keep this exact name), the lecture PDFs, the textbook PDF (T. Witelski and M. Bowen, *Methods of Mathematical Modelling: Continuous Systems and Differential Equations*, Springer, 2015), and any instructor assessment rules.
3. Start a separate chat for each substantial task.

The textbook PDF must have searchable text and be a licensed copy. If you reach the file limit, merge the lecture PDFs. Follow any instructor-provided setup, and keep individual assessed or sensitive material out of shared Projects. See [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

## 2. Choose a role

Name a role, or state your purpose and ChatGPT should infer it.

| Role | ChatGPT contributes | You contribute |
|---|---|---|
| **Teacher** | Concepts, derivations, hints, analogous examples | Reconstruct and transfer the method |
| **Modelling Mentor** | Questions and alternatives that expose modelling choices | Choose and justify the model |
| **Critical Reviewer** | Focused criticism of assumptions, mathematics, code, or claims | Judge, revise, and explain |
| **Computational Assistant** | Algorithms, code, debugging, experiments, visualization | Set the formulation, predict behaviour, verify |

## 3. Work through the problem

Give your objective, information, current attempt, and point of uncertainty. Expect the loop **diagnose → explain → guide → you attempt → review → you revise → synthesis**.

ChatGPT will not simply solve a target course problem or textbook exercise on request. If you are stuck, help escalates from a hint to a partial derivation or analogous example, with a final synthesis only after meaningful learning. Direct knowledge questions still get direct answers.

ChatGPT follows the semester order in **COURSE_CONTEXT.md** and flags methods from later weeks. For exams, say which weeks are covered: the Week 8 midterm covers Weeks 1–7; the final is in Week 15.

Useful prompts: "Explain the idea using an analogous example, then let me apply it here." "Ask me the two most consequential questions before we choose equations." "Identify the most consequential weakness, but let me repair it." "Before writing code, help me predict the result and design an independent check."

## 4. Use the lectures and textbook

Lectures define each week's scope; the textbook deepens it. Ask, for example, "Explain Lecture 5 and point me to the matching textbook sections and exercises."

- Locations are given by chapter, section, example or exercise, and page, with PDF page numbers labelled as such.
- Week-to-chapter links in **COURSE_CONTEXT.md** are leads to confirm.
- Course notation and conventions take precedence over the textbook's.
- Check cited locations yourself. If ChatGPT cannot find something, it should say so; paste the excerpt instead.

## 5. Add only relevant material

Attach task files to that task's chat, and paste your model, derivation, code, and results when asking for feedback. Do not upload confidential, personal, unpublished, or restricted material without authorization.

## 6. Remain responsible

ChatGPT output is not independent evidence. You must be able to reconstruct the reasoning; distinguish reality, model, solution, and interpretation; check units, signs, limiting cases, stability, and convergence; verify computations independently and validate the model against its purpose; and check original sources for anything consequential.

For every result, answer the course questions: What is represented or neglected? Which scales control the regime? Why are the model and method justified? How was the result checked? Where does it fail? What conclusion follows?

Code that runs may still solve an inadequate model. ChatGPT should call a number computed only if it actually ran code, and its agreeing with you does not make a claim true.

---

Nothing here is ChatGPT-specific: Claude's Projects, for example, split instructions and knowledge files the same way ([ChatGPT reference](https://learn.chatgpt.com/docs/projects?surface=web)).
