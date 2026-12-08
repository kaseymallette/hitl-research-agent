# HITL Research Agent

**What does it mean for AI to conduct research?**

A hub for human-in-the-loop research investigating the epistemic capabilities of AI, the nature of meaning-making, and the development of a computational theory of mind.

## Overview

I began this project with an engineering objective: build an autonomous research agent that could independently investigate a research question. I designed a workflow to read sources, evaluate arguments, store analyses, retrieve evidence, and synthesize answers.

The experiments produced detailed outputs and high evaluation scores, but using and evaluating those outputs raised further problems. A model could quote accurately while leaving out relevant evidence. A close reading could preserve an article's claims while creating thousands of words of additional material to process. A model judging another model's work introduced judgments that themselves needed examination.

As a machine learning engineer with a graduate background in analytic philosophy, I found myself investigating the philosophical assumptions of the system I was building. The project now serves both as an investigation of AI-assisted research and as an environment for conducting original philosophical research collaboratively with AI.

## AI-Assisted Research

These studies examine reading and evaluation, retrieval, and the relationship between answer length and evidence coverage.

| Study | Question | Focus |
|---|---|---|
| [I. Water Research Pilot: Reading and Evaluation](studies/01-water-research-pilot/README.md) | Can AI produce accurate, useful article analyses, and how reliable are the judgments used to evaluate them? | Close readings, argument evaluations, model-as-judge comparisons, and the burden of verbose JSON outputs |
| [II. Retrieval for Research Questions](studies/02-retrieval-for-research-questions/README.md) | What changes when answers draw on source passages versus model-generated analyses? | Evidence retrieved across the water collection |
| [III. Answer Length and Coverage](studies/03-answer-length-and-coverage/README.md) | How do answer-length instructions affect recall, precision, and verbosity? | Six length conditions on a reading-research article |

### Principal Empirical Findings

#### Study I: Accurate Analyses, Verbose Outputs, and Unstable Judgments

I collected ten articles on freshwater use in AI infrastructure and alternatives for cooling and water supply. Each article went through five stages: close reading, an independently generated claims reference, close-reading judgment, argument evaluation, and argument judgment. The collection produced fifty analysis and evaluation files.

![Five-stage workflow: close reading and claims reference feed a close-reading judgment; argument evaluation feeds an argument judgment; both judgments go to researcher review.](studies/01-water-research-pilot/assets/single-source-flow.svg)

The model judgments reported high attribution fidelity: 93–100% of sampled claims received the highest score, and support items scored 91–100%. They also identified weakened qualifications, missed material, and extraction errors. These are model-generated evaluation results, not an independently validated estimate of accuracy.

The close readings contained 20–56 reading steps per article, stored in long JSON documents. Their detail made individual claims available for inspection, but it also gave me another body of text to read alongside the articles. Producing a faithful representation did not by itself produce a useful research aid.

The comparative evaluations exposed a further problem. In the Barnett final, swapping A/B labels changed which argument evaluation the judge preferred; those evaluations were treated as tied. Other comparisons retained the same preference under both label assignments, with narrow margins. The judgments therefore became part of what needed to be investigated.

See [Study I](studies/01-water-research-pilot/README.md) for the methods, score tables, and discussion, and the [evaluation key](studies/01-water-research-pilot/evaluation/EVALUATION_KEY.md) for the comparisons.

#### Study II: Different Retrieval Collections Changed the Evidence Used

To make the long analyses usable, I compared retrieving original source passages with retrieving structured AI-generated close readings, claims references, and argument evaluations. Three water-research questions were answered through both approaches, using a shared 4,000-token retrieval budget and the same recorded model and reasoning effort.

![Articles and evidence items retrieved and cited by each approach for three research questions.](studies/02-retrieval-for-research-questions/assets/trial-retrieval.svg)

Structured retrieval reached more articles for two questions: nine versus seven for the desalination comparison, and ten versus eight for the question about independent evidence. That pattern did not establish a consistent advantage. Both approaches retrieved eight articles for the freshwater-quality question, but the structured answer cited five articles while the source-text answer cited seven.

The kind of evidence changed too. Structured retrieval could bring an argument evaluation into an answer alongside a representation of an author's claim. It could also retrieve a close reading and a claims reference that repeated the same article. Multiple representations of one source are not independent corroboration.

The records name the same answer-prompt path, but their saved prompt hashes differ, so the exact prompt version cannot be treated as constant. The experiment shows differences in evidence selection and use; it does not establish that either retrieval approach produced more accurate answers. [Study II](studies/02-retrieval-for-research-questions/README.md) contains the detailed counts, answer comparisons, and records.

#### Study III: Length Instructions Changed Recall More Than Close Reading

I compared answering directly from an article with answering after a preliminary close reading, across six answer-length instructions. The source was Reinking, Hruby, and Risko's *Legislating Phonics: Settled Science or Political Polemics?* (2023). Each answer addressed the same three questions about the science of reading, teachers' knowledge, and students' positioning.

| Length instruction | Baseline recall | Close-reading recall |
|---|---:|---:|
| A few sentences | 5.0% | 5.8% |
| A few paragraphs | 8.7% | 9.2% |
| Under 4,000 words | 16.5% | 17.5% |
| Under 8,000 words | 24.2% | 24.6% |
| Under 16,000 words | 28.7% | 30.8% |
| No limit | 78.8% | 84.3% |

<img src="studies/03-answer-length-and-coverage/assets/length-recall.svg" width="780" alt="Recall by length instruction, comparing baseline answers with answers using a prior close reading.">

Precision remained high: 100% under every length limit and 99.4% / 98.8% without one. Recall remained below 31% under all the limits, then rose substantially when the limit was removed. A preliminary close reading added at most about two percentage points under the limits and 5.5 points without one.

The answers did not use their full word allowances. Under the 16,000-word instruction, they contained 6,112 and 7,651 words. Without a limit, they reached 16,139 and 21,801 words. The length instruction affected evidence selection even when there was room to include more.

These results describe one article, using a model-generated reference and scoring procedure. The recall denominator counts question–claim incidences, so a claim relevant to several questions can count more than once. The percentages are conditional on that reference and its relevance judgments.

The experiment made the tradeoff between coverage and usability visible. Removing the limit recovered much more evidence but created a substantial reading burden. The small contribution of prior close reading motivated reconsidering the architecture: independently generate a claims reference, answer directly from the article, and evaluate the answer. That simpler workflow remains a proposal arising from this experiment. [Study III](studies/03-answer-length-and-coverage/README.md) contains the full results, including quotation and word counts, and the workflow diagrams.

## Philosophical Research

### The Philosophical Turn

Developing and evaluating the research agent raised questions that computational performance measures could not settle. Even an accurate answer left me asking what had been omitted, whose judgment determined relevance, and what I had delegated when the system read and interpreted a text on my behalf.

Those questions also brought me back to my graduate work in philosophy of mind. The project now provides an environment for developing that original research collaboratively with AI while examining the implications of the collaboration.

| Study | Question | Focus |
|---|---|---|
| [IV. Philosophical Foundations of AI-Assisted Research](studies/04-philosophical-foundations/README.md) | What does it mean for AI to conduct research on behalf of a human subject? | Recall, epistemic authority, reading, meaning-making, and subjectivity |
| [V. Analytic Philosophy of Mind](studies/05-analytic-philosophy-of-mind/README.md) | How do representationalism, qualia, phenomenal character, intentionality, and consciousness relate? | Close reading, conceptual analysis, and philosophical arguments |
| [VI. Computational Theory of Mind](studies/06-computational-theory-of-mind/README.md) | Can mathematical algorithms explain relationships among representation, subjectivity, phenomenal character, qualia, and metacognition? | Mathematical formulations and a preliminary consciousness framework |

### Study IV: Philosophical Foundations of AI-Assisted Research

[Study IV](studies/04-philosophical-foundations/README.md) investigates what it means for AI to conduct research on behalf of a human subject. I examine the philosophical problems of delegating research through four connected questions:

- **Measuring recall:** How do I measure what I do not already know?
- **Epistemic authority:** Under what conditions is delegating epistemic judgment to AI justified?
- **Reading and meaning-making:** What am I delegating when I ask AI to read on my behalf?
- **Subjectivity:** What grounds do I have for regarding AI as a subject?

```mermaid
---
config:
  flowchart:
    nodeSpacing: 50
    rankSpacing: 65
---
flowchart TD
    A["ENGINEERING OBJECTIVE<br/>Build an autonomous research agent"]

    B["I. MEASURING RECALL<br/>How do I measure what I don't already know?"]

    C["II. EPISTEMIC AUTHORITY<br/>Can I delegate epistemic judgment?<br/><br/>The knowing subject"]

    D["III. WHAT DOES IT MEAN TO READ?<br/>How much of reading depends on subjectivity?<br/><br/>The meaning-making subject"]

    E["IV. SUBJECTIVITY<br/>What does it mean to reproduce the intellectual capacities<br/>of a subject without reproducing the subject itself?"]

    F["CONCLUSION: INVESTIGATING AI AS A PROCESS<br/><br/>Carlo Rovelli — The Order of Time (2018)<br/>What if we conceive of AI as a process rather than a thing?"]

    A --> B
    A --> D
    B --> C
    C --> E
    D --> E
    E --> F

    linkStyle 0 stroke:#94a3b8,stroke-width:2px
    linkStyle 1 stroke:#94a3b8,stroke-width:2px
    linkStyle 2 stroke:#94a3b8,stroke-width:2px
    linkStyle 3 stroke:#94a3b8,stroke-width:2px
    linkStyle 4 stroke:#94a3b8,stroke-width:2px

    style A fill:#f1f5f9,stroke:#64748b,stroke-width:2px,color:#111827
    style B fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#111827
    style C fill:#ccfbf1,stroke:#0d9488,stroke-width:2px,color:#111827
    style D fill:#fed7aa,stroke:#d97706,stroke-width:2px,color:#111827
    style E fill:#ede9fe,stroke:#8b5cf6,stroke-width:2px,color:#111827
    style F fill:#ffffff,stroke:#94a3b8,stroke-width:2px,stroke-dasharray: 5 5,color:#111827
```

The engineering investigations motivated these questions; their findings do not establish the philosophical conclusions. The complete arguments and literature discussion are in Study IV.

### Study V: Analytic Philosophy of Mind

This study investigates **representationalism, qualia, phenomenal character, intentionality, and consciousness**. It begins with ten provisionally selected Stanford Encyclopedia of Philosophy articles covering these areas and their intersections, including perception and nonconceptual content.

| Concept | Starting definition |
|---|---|
| **Representationalism** | A family of views that explains aspects of consciousness, particularly the character of experience, in terms of mental representation and representational content. See [Representational Theories of Consciousness](https://plato.stanford.edu/entries/consciousness-representational/). |
| **Qualia** | The qualitative aspects of experience, such as the experienced redness of a color or painfulness of a pain. Uses of the term differ, including over whether these qualities are intrinsic or representational. See [Qualia](https://plato.stanford.edu/entries/qualia/). |
| **Phenomenal character** | What it is like for a subject to undergo a particular experience: its subjective, experiential character. See [Qualia, §1](https://plato.stanford.edu/entries/qualia/). |
| **Intentionality** | The aboutness or directedness of mental states: their capacity to represent objects, properties, or states of affairs, including things that do not exist. See [Intentionality](https://plato.stanford.edu/entries/intentionality/). |
| **Consciousness** | A broad term covering several notions, including wakefulness, awareness, and subjective experience. Phenomenal consciousness concerns experience having a character for its subject; other uses concern different features of a creature or mental state. See [Consciousness](https://plato.stanford.edu/entries/consciousness/). |

These descriptions provide a starting vocabulary. Authors differ in how they define and relate these concepts; some use “qualia” for phenomenal character, while others draw further distinctions. Tracking those uses is part of the investigation.

I will use those entries to identify distinctions, arguments, disagreements, and relevant primary literature, then follow their bibliographies into the original works. Individual authors' claims, premises, and conclusions must be reconstructed before their positions are compared or assigned to theoretical categories. Similar terminology does not establish that authors mean the same thing.

This conceptual work provides the philosophical foundation for evaluating the mathematical formulations in Study VI. [Study V](studies/05-analytic-philosophy-of-mind/README.md) maps the research areas and links all ten SEP entries.

### Study VI: Computational Theory of Mind

Building on my graduate work and master's thesis work in philosophy of mind, I am investigating whether mathematical principles can rigorously account for relationships between representation, subjectivity, phenomenal character, qualia, and metacognition.

The preliminary framework is:

$$
P = f(R,S)
$$

$$
Q = h(P,S')
$$

$$
M = g(Q,S'')
$$

| Symbol | Working description |
|---|---|
| R | Representational content |
| S | Subject |
| S′ | First-order subjectivity, provisionally associated with experiencing |
| S″ | Second-order subjectivity, provisionally associated with reflective metacognition |
| P | Phenomenal character |
| Q | Qualia |
| M | Metacognition |

These equations are **working hypotheses**. The functions, domains, mathematical objects, and operators remain undefined. The prime notation does not establish temporal differentiation; the proposed derivative structure requires both mathematical and philosophical investigation. These working descriptions are not formal definitions, and the equations are not established derivations.

The theory concerns human consciousness independently of questions about AI. Establishing AI consciousness is not its objective. A later investigation of computational analogues of subjectivity may be informed by the theory, but that application should not dictate its development. [Study VI](studies/06-computational-theory-of-mind/README.md) sets out the framework and research activities.

## Research Methodology

The project now serves two purposes: investigating the capabilities and limitations of AI-assisted research, and conducting original philosophical research collaboratively with AI. The collaboration itself provides an opportunity to examine the epistemological and methodological questions raised by the earlier studies.

AI may assist with retrieval, close reading, argument reconstruction, mathematical review, counterarguments, comparative analysis, and candidate formulations. I retain authority over the interpretation of my own arguments, philosophical commitments, and research objectives.

The research process distinguishes source claims, AI-generated interpretations, human philosophical arguments, mathematical assumptions and hypotheses, established derivations, empirical findings, and unresolved questions. Disagreements, unsuccessful arguments, corrections, and revisions remain part of the research record. A polished synthesis does not replace engagement with primary literature. The [research methodology](methodology/research-methodology.md) describes these practices in detail.

## Related Research

### Epistemology for Constitutional AI

[Epistemology for Constitutional AI](https://github.com/kaseymallette/epistemology-for-constitutional-ai) investigates epistemic authority, epistemic integrity, and conversational behavior through controlled behavioral experiments, large-scale conversational analysis, proposed constitutional training, and proposed representational interventions. Those strands have different implementation statuses; training and interventions remain proposed work.

Its concern with what a model can claim to know connects to Study IV's question about granting AI epistemic authority. It examines those concerns in conversational behavior and constitutional principles, while this project investigates their implications for research collaboration.

### Science of Reading Atlas

In collaboration with my mother, a professor of reading and literacy, I developed the [Science of Reading Atlas](https://github.com/kaseymallette/science-of-reading-atlas) to investigate how the Science of Reading is defined and represented across scholarly research, popular press, legislation, and state agency documents.

That collaboration helped motivate my investigation of reading as meaning-making: how does representing relationships between texts compare with a subject's engagement with a text? Study IV develops that question. The literacy collaboration and my independent philosophical research have distinct research objectives.

The relationships among these repositories are intellectual and methodological. They are separate research projects, not components of one implemented software system.

## Research Status

| Work | Status |
|---|---|
| Experiments conducted: Studies I–III | Article analyses, model judgments, retrieval comparisons, and answer-length experiments have outputs and results. Their evaluation limits are described above. |
| Philosophical work written: Study IV | The philosophical investigation and literature discussion are written and remain open to further development. |
| Current investigation: Study V | Five research areas and ten initial SEP readings are mapped out; substantive reading notes and comparative arguments are still to be developed. |
| Current investigation: Study VI | A preliminary mathematical framework is documented. Its objects, functions, domains, and operators remain to be established. |
| Proposed future research | Primary-literature investigation, mathematical review and derivations, evaluation of candidate formulations, and possible later computational experiments. The simpler direct-answer workflow from Study III is also proposed. |

## Document Tools

The Python tools extract PDF text and tables, retain crops of difficult content, and render individual pages. They run locally without model calls. OCR is off; scanned pages and figures can be inspected as images.

```bash
uv sync --locked
uv run research-pdf prepare --pdf /path/to/article.pdf
uv run research-pdf page --pdf /path/to/article.pdf --page 2
```

Output is written to `outputs/preparation/<pdf-name>/`. Use `--output-root` to choose another location. The reader is also available in Python as `hitl_research_agent.pdf`.
