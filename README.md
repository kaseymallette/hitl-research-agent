# HITL Research Agent

**What does it mean for AI to conduct research?**

A hub for human-in-the-loop research investigating the epistemic capabilities of AI, the nature of meaning-making, and the development of a computational theory of mind.

## Overview

I began this project with an engineering objective: build an autonomous research agent that could independently investigate a research question. Developing it raised problems concerning recall, epistemic authority, reading and meaning-making, and subjectivity.

This project brings those engineering experiments and philosophical questions into a human-in-the-loop research program. I conduct research collaboratively with AI while examining what that assistance contributes and what judgments remain mine to make.

## Studies

### AI-Assisted Research

These studies examine how AI-assisted research works in practice: reading and evaluating articles, retrieving evidence, and answering research questions.

| Study | Question | Focus |
|---|---|---|
| [I. Water Research Pilot: Reading and Evaluation](studies/01-water-research-pilot/README.md) | Can AI produce accurate, useful article analyses, and how reliable are the judgments used to evaluate them? | Close readings, argument evaluations, model-as-judge comparisons, and the burden of verbose JSON outputs |
| [II. Retrieval for Research Questions](studies/02-retrieval-for-research-questions/README.md) | What changes when answers draw on source passages versus model-generated analyses? | Evidence retrieved across the water collection |
| [III. Answer Length and Coverage](studies/03-answer-length-and-coverage/README.md) | How do answer-length instructions affect recall, precision, and verbosity? | Six length conditions on a reading-research article |

### Philosophical Research

The initial experiments investigated how AI could support research through close reading, argument evaluation, retrieval, and synthesis. Developing and evaluating these workflows raised philosophical questions about epistemic authority, meaning-making, and subjectivity.

Those questions prompted a turn toward philosophical research and brought me back to my graduate work in philosophy of mind. The project now also provides an environment for developing that original research collaboratively with AI, while examining the implications of the collaboration.

| Study | Question | Focus |
|---|---|---|
| [IV. Philosophical Foundations of AI-Assisted Research](studies/04-philosophical-foundations/README.md) | What does it mean for AI to conduct research on behalf of a human subject? | Recall, epistemic authority, reading, meaning-making, and subjectivity |
| [V. Analytic Philosophy of Mind](studies/05-analytic-philosophy-of-mind/README.md) | How do representationalism, qualia, phenomenal character, intentionality, and consciousness relate? | Close reading, conceptual analysis, and philosophical arguments |
| [VI. Computational Theory of Mind](studies/06-computational-theory-of-mind/README.md) | Can mathematical algorithms explain relationships among representation, subjectivity, phenomenal character, qualia, and metacognition? | Mathematical formulations and a preliminary consciousness framework |

Philosophical Foundations examines what it means to delegate research to AI. Analytic Philosophy of Mind investigates the concepts and arguments themselves. Computational Theory of Mind develops their mathematical treatment, building on my master’s thesis work. Together, these studies provide an opportunity to examine AI-assisted research through the collaborative development of original philosophical work.

The theory concerns human consciousness independently of questions about AI. Its equations remain a working hypothesis; the mathematical objects, domains, operators, and functions are still to be established. Its development is not directed toward establishing AI consciousness.

## Research Methodology

AI may assist with retrieval, close reading, argument reconstruction, mathematical review, and candidate formulations. I retain authority over the interpretation of my own arguments, philosophical commitments, and research objectives.

The [research methodology](methodology/research-methodology.md) distinguishes source claims, AI interpretations, human arguments, mathematical assumptions, hypotheses, derivations, findings, and unresolved questions. Each study has one README, with its sources, prompts, analyses, results, and other research files organized within the study folder.

## Document Tools

The Python tools extract PDF text and tables, retain crops of difficult content, and render individual pages. They run locally without model calls. OCR is off; scanned pages and figures can be inspected as images.

```bash
uv sync --locked
uv run research-pdf prepare --pdf /path/to/article.pdf
uv run research-pdf page --pdf /path/to/article.pdf --page 2
```

Output is written to `outputs/preparation/<pdf-name>/`. Use `--output-root` to choose another location. The reader is also available in Python as `hitl_research_agent.pdf`.
