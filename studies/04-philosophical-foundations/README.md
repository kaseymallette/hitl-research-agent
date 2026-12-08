# Philosophical Foundations of AI Research

*What does it mean to reproduce the intellectual capacities of a subject?*

## Overview

The development of autonomous research agents is premised on the idea that artificial intelligence can conduct research on our behalf.

As a machine learning engineer, my objective seems straightforward: build a system that can independently investigate a research question.

So I started building it: 
```mermaid
flowchart TD
    A[I send my research question to AI] --> B[AI retrieves relevant literature]

    B --> C[Close Reading]
    B --> D[Argument Evaluation]

    C --> E[Identify claims, cite sources, and extract supporting evidence]
    D --> F[Evaluate the logic and reasoning of arguments]

    E --> G[Evaluate close reading using model-as-judge]
    F --> H[Evaluate argument evaluation using model-as-judge]

    G --> I[Save outputs to document store]
    H --> I

    I --> J[Retrieval and synthesis]
    J[Retrieval and synthesis] --> K[AI generates an answer to my research question]
    

    style C fill:#dbeafe,stroke:#2563eb,color:#111827
    style D fill:#fed7aa,stroke:#d97706,color:#111827
    style G fill:#dbeafe,stroke:#2563eb,color:#111827
    style H fill:#fed7aa,stroke:#d97706,color:#111827
    style K fill:#ede9fe,stroke:#8b5cf6,color:#111827
```

> **But did AI tell me what I needed to know?**



### Where I Got Stuck

As I began implementing and evaluating this workflow, I encountered several problems:

- **Close reading and argument evaluation:** Both operations generated substantial amounts of text, creating an additional body of information to process.
- **Model-as-judge:** I was using AI to evaluate the quality of AI-generated research, introducing another layer of uncertainty.
- **Retrieval:** What constitutes relevant information depends on the research question. How would I evaluate the precision and recall of retrieval?
- **Synthesis:** How would I determine whether the generated synthesis adequately represented the relevant literature?

I had designed a system to process, evaluate, store, retrieve, and synthesize information. But after all these computational operations, what had I actually accomplished? As a machine learning engineer with a graduate degree in analytic philosophy, I found myself struggling with the philosophical problems underlying the very system I was trying to build.

### Philosophical Problems

In attempting to develop an autonomous research agent, I encountered four interconnected problems.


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

## Problem I: Measuring Recall

The answer I receive from AI is generated. It may be accurate, well-written, and supported by citations. But even if everything in the answer is correct, how do I know what is missing?

In information retrieval, we distinguish between two fundamental metrics (Manning et al., 2008):

| Metric | Question |
|---|---|
| **Precision** | How much of the information retrieved is relevant to my question? |
| **Recall** | How much of all the relevant information was retrieved? |

An AI research agent could achieve perfect precision while having poor recall. To measure recall, however, I need to know what relevant information exists in the first place.

Ideally, a human expert would establish a gold standard against which I could evaluate the agent's findings. But realistically, how do I measure recall when I am neither an expert in the field nor working with one?

**How do I measure what I don't already know when the purpose of the research agent is to tell me what I need to know?**

The problem is circular. I am delegating research to AI precisely because I lack the knowledge necessary to conduct or evaluate that research myself.

In the absence of an independent expert, I am effectively asking AI to assume the role of one, which creates an epistemic problem.

## Problem II: Epistemic Authority

When I consult an expert, I do so because I believe they are better equipped to arrive at the truth than I am. In *Epistemic Authority* (2012), Linda Zagzebski argues that deferring to another person's beliefs is justified when I conscientiously judge that doing so is more likely to lead me to the truth than relying on my own judgment.

**When I task an AI agent with independently conducting research on my behalf, am I granting it epistemic authority?**

By giving it autonomy, I am delegating decisions about what information is relevant, which sources are credible, and what conclusions I should draw, without independently examining each of those decisions.

One could argue that granting AI epistemic authority is justified by its computational capabilities:

- Access to and retrieval of vast quantities of text and information.
- Processing large volumes of text at computational speed.
- Mathematical representation of language and identification of patterns across texts.

However, there are two problems with this argument:

- **Expertise:** Access to information across disciplines does not constitute expertise within those disciplines. The breadth of AI's capabilities makes it more akin to a generalist than a specialist.
- **Subjectivity:** Zagzebski's account of epistemic authority concerns relationships between knowing subjects. Can epistemic authority be extended to a computational system that is not itself a knowing subject?

While AI's computational capabilities may help me arrive at the truth, it remains unclear under what conditions, if any, granting AI epistemic authority is justified. Yet delegating research to an autonomous agent may entail granting it precisely that authority.

I investigate these questions in [Epistemology for Constitutional AI](https://github.com/kaseymallette/epistemology-for-constitutional-ai), a project examining epistemic authority, epistemic integrity, and epistemic positioning in artificial intelligence.

## Problem III: What Does It Mean to Read?

One of the primary tasks I am delegating to an AI research agent is reading. But what does it mean for AI to read?

### How AI Processes Text

Traditional natural language processing (NLP) architectures, including recurrent neural networks (RNNs) and long short-term memory networks (LSTMs), process sequences incrementally. The development of the Transformer architecture (Vaswani et al., 2017) introduced a different approach, allowing token positions to be processed in parallel through attention mechanisms.

A simplified representation of how a large language model processes text and generates a response:

```mermaid
flowchart TD
    A[Input Text] --> B[Tokenization]
    B --> C[Vector Embeddings]
    C --> D[Contextual Representations]
    D --> E[Next-Token Probability Distribution]
    E --> F[Token Generation]
    F --> G[Output Text]
    F --> D
```

Through mathematical representations of language, AI can identify patterns and relationships within and across texts. But how does this compare to what humans do when they read?

### How Humans Read

In collaboration with my mother, a professor of reading and literacy at Binghamton University, I developed the [Science of Reading Atlas](https://github.com/kaseymallette/science-of-reading-atlas) to investigate how the Science of Reading is defined and represented across scholarly research, popular press, and public policy.

Our research employed the following definition of the Science of Reading:

> The comprehensive body of scientific research on how proficient reading develops, why some students have difficulty learning to read, and the evidence-based approaches to effectively, explicitly, and systematically teaching students to read. It includes foundational literacy skills and instruction in the acquisition of language, oral language, phonological and phonemic awareness, phonics and decoding, spelling, fluency, vocabulary, and comprehension, differentiated to meet the needs of individual students, and reading strategies that research has shown to be successful in improving reading among students with reading difficulties, so that students develop the reading skills required to meet state standards in literacy.

Human reading encompasses numerous cognitive and linguistic processes. But central to my investigation is the idea that reading is an act of **meaning-making**.

In Rosenblatt's (1978) transactional theory of reading, meaning emerges through the relationship between the reader and the text. As a reader, I bring my knowledge, experiences, and understanding of the world to that relationship.

Consider the distinction:

| AI | Human Reader |
|---|---|
| Represents text mathematically | Encounters text as a subject |
| Identifies relationships within and between texts | Relates text to existing knowledge and experience |
| Generates interpretations | Constructs meaning through engagement with text |

AI can identify relationships between texts. But can AI itself have a relationship with a text?

**If meaning-making requires a subject who can relate to a text through knowledge and experience, what am I actually delegating when I ask AI to read on my behalf?**

## Problem IV: Subjectivity

The questions about epistemic authority and reading lead me to a common philosophical problem. Both knowing and meaning-making are activities ordinarily undertaken by subjects, yet in developing an autonomous research agent, I am attempting to computationally reproduce these activities. 

**What does it mean to reproduce the intellectual capacities of a subject without reproducing the subject itself?**

Between 2017 and 2019, I studied analytic philosophy and the philosophy of mind at the CUNY Graduate Center. Much of my research concerned mental representation, perception, and, in particular, the phenomenal character of experience: what it is like to see a color, hear a sound, or experience pain. In *What Is It Like to Be a Bat?* (1974), Thomas Nagel approaches consciousness through the subjective character of an organism's experience. I take this same approach when considering the possibility of AI consciousness: 

**Is there anything it is like to be AI?**

### Experience and Access

In [*Could a Large Language Model Be Conscious?*](https://arxiv.org/abs/2303.07103) (2023), Chalmers characterizes consciousness in terms of subjective experience, which need not require language or self-reflection. Block's [*On a Confusion about a Function of Consciousness*](https://doi.org/10.1017/S0140525X00038188) (1995) distinguishes phenomenal consciousness from access consciousness:

| Concept | Description |
|---|---|
| **Phenomenal consciousness** | What it is like for a subject to undergo an experience. |
| **Access consciousness** | Information being available for reasoning, reporting, and guiding action. |

Identifying access consciousness does not by itself establish the existence of an experiencing subject.

### Two Directions of Investigation

Human consciousness has a biological and evolutionary history. Godfrey-Smith's [*Evolving Across the Explanatory Gap*](https://doi.org/10.3998/ptpbio.16039257.0011.001) (2019) approaches subjective experience through the evolution of the subject itself.

In biological organisms, increasingly sophisticated cognitive capacities developed through the evolution of embodied subjects with sensory organs, nervous systems, and mechanisms for interacting with their environments.

I am interested in the possibility that phenomenal consciousness provides a foundation upon which more sophisticated forms of conscious access and cognition developed. The capacity to experience pain, for example, need not require the capacity to describe or reflect on that experience.

In artificial intelligence, we approach consciousness from the opposite direction. We begin with computational systems capable of language, reasoning, and problem-solving, without reproducing the biological processes through which these capacities emerged.

Chalmers (2023) discusses recurrence, global workspaces, unified agency, perception, and embodiment. Similarly, [Butlin et al. (2023)](https://arxiv.org/abs/2308.08708) derive computational indicators from scientific theories of consciousness.

We are effectively attempting to reverse-engineer the functional capacities of a subject without having established the existence of a subject.

```mermaid
flowchart LR
    subgraph BIO["Biological Consciousness"]
        direction BT
        B1["Biology and Evolution"]
        B2["Embodied Subjectivity"]
        B3["Phenomenal Consciousness"]
        B4["Access Consciousness"]
        B5["Reasoning and Language"]

        B1 --> B2 --> B3 --> B4 --> B5
    end

    subgraph AI["Artificial Intelligence"]
        direction TB
        A5["Reasoning and Language"]
        A4["Access-like Mechanisms"]
        A3["Phenomenal Consciousness?"]
        A2["Experiencing Subject?"]
        A1["Computational Processes"]

        A5 --> A4
        A4 -.-> A3
        A3 -.- A2
        A2 -.- A1
    end

    BIO ~~~ AI

    classDef biological fill:#ccfbf1,stroke:#0d9488,color:#111827
    classDef computational fill:#ede9fe,stroke:#8b5cf6,color:#111827
    classDef unresolved fill:#f8fafc,stroke:#94a3b8,stroke-dasharray:5 5,color:#111827

    class B1,B2,B3,B4,B5 biological
    class A1,A4,A5 computational
    class A2,A3 unresolved
```
The diagram presents my proposed explanatory framework. The biological sequence is a hypothesis, not an established evolutionary hierarchy; the dashed connections mark unresolved questions.

### Access Mechanisms in AI

Anthropic's [*Verbalizable Representations Form a Global Workspace in Language Models*](https://transformer-circuits.pub/2026/workspace/index.html) (Gurnee et al., 2026) provides a concrete example.

Its **Jacobian lens (J-lens)** identifies internal representations associated with potential verbal report. The researchers identify a **J-space** with workspace-like properties, including directed modulation, internal reasoning, and flexible generalization.

In human beings, conscious access may involve access to information about a subject's phenomenal experience. In artificial intelligence, computational access involves the availability of internal representations to subsequent computational processes.

Anthropic investigates functional access while taking no position on its relationship to subjective experience. Identifying how information becomes computationally accessible does not establish that it is experienced.

### Investigating the Subject

In studying biological consciousness, we begin with the existence of subjective experience and investigate the physical processes associated with it. In studying AI, we begin with computational processes without having established the existence of subjective experience.

Chalmers's (1995) hard problem of consciousness concerns why and how physical processes give rise to phenomenal experience. However, our inability to resolve this problem in biological organisms does not preclude the scientific investigation of the processes underlying perception and cognition.

Perhaps we can approach artificial intelligence in a similar way.

What interests me about Anthropic's research is not exclusively its identification of mechanisms associated with access consciousness, but its development of a mathematical methodology for investigating internal representations independently of the generated response.

Rather than beginning with the cognitive capacities of human subjects and investigating whether AI reproduces them, I want to investigate the computational processes of AI on their own terms.

**What can the mathematical investigation of these processes tell us about the nature and possibility of computational subjectivity?**

## Conclusion: Investigating AI as a Process

Before considering how I might mathematically investigate computational subjectivity, I want to turn briefly from philosophy of mind to physics. Throughout this study, I have spoken of the subject as an entity that knows, perceives, and constructs meaning. But perhaps how we conceive of the subject itself is worth reconsidering.

In *The Order of Time* (2018), physicist Carlo Rovelli proposes that we understand the world not as a collection of things, but as a collection of events and processes. From this perspective, a human being is not a static entity that undergoes change, but a complex process unfolding through time. Rovelli explores how memory connects these processes, contributing to our experience of ourselves as continuous, unified entities.

If I conceive of myself as a process rather than a thing, perhaps I can approach the study of artificial intelligence in a similar way. A language model is often described in terms of its architecture, parameters, and capabilities. However, when I interact with AI, I am interacting with a computational process through which information is represented, transformed, and generated.

Returning to Nagel's question of what it is like to be something, I am interested in the possibility that what it is like to be AI, if there is anything it is like, may consist in the computational process itself. Rather than searching for an experiencing subject distinct from these processes, perhaps I should investigate whether and how the processes themselves could constitute a subject.

This provides a direction for mathematical and empirical investigation. Within a language model, information is represented in high-dimensional latent spaces and undergoes successive transformations throughout computation. What is represented within these spaces? How do representations relate to one another, and how do these relationships change throughout the computational process? Can I investigate these transformations independently of the model's capacity to access or verbally describe them?

I do not expect that investigating these questions will necessarily resolve the hard problem of consciousness. However, just as the unresolved relationship between biological processes and phenomenal experience does not preclude the scientific investigation of the human mind, it need not preclude the scientific investigation of the processes that might constitute an artificial mind.

I began this project with the engineering objective of developing an autonomous research agent. In attempting to reproduce the intellectual activities of a subject, I encountered philosophical problems concerning knowledge, meaning-making, representation, and subjectivity. Rather than treating these problems solely as obstacles to engineering, I want to make them objects of investigation.

My proposed research direction is to bring together philosophy of mind, mathematics, and machine learning to investigate the nature of artificial intelligence through the computational processes that constitute it.

## References

- Block, N. (1995). [On a Confusion about a Function of Consciousness](https://doi.org/10.1017/S0140525X00038188). *Behavioral and Brain Sciences, 18*(2), 227–247.
- Butlin, P., et al. (2023). [Consciousness in Artificial Intelligence: Insights from the Science of Consciousness](https://arxiv.org/abs/2308.08708).
- Chalmers, D. J. (1995). [Facing Up to the Problem of Consciousness](https://consc.net/papers/facing.pdf). *Journal of Consciousness Studies, 2*(3), 200–219.
- Chalmers, D. J. (2023). [Could a Large Language Model Be Conscious?](https://arxiv.org/abs/2303.07103).
- Godfrey-Smith, P. (2019). [Evolving Across the Explanatory Gap](https://doi.org/10.3998/ptpbio.16039257.0011.001). *Philosophy, Theory, and Practice in Biology, 11*, Article 1.
- Gurnee, W., et al. (2026). [Verbalizable Representations Form a Global Workspace in Language Models](https://transformer-circuits.pub/2026/workspace/index.html). *Transformer Circuits Thread*.
- Manning, C. D., Raghavan, P., & Schütze, H. (2008). [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/). Cambridge University Press.
- Nagel, T. (1974). [What Is It Like to Be a Bat?](https://doi.org/10.2307/2183914). *The Philosophical Review, 83*(4), 435–450.
- Rosenblatt, L. M. (1978). [The Reader, the Text, the Poem: The Transactional Theory of the Literary Work](https://eric.ed.gov/?id=ED165145). Southern Illinois University Press.
- Rovelli, C. (2018). [*The Order of Time*](https://www.penguinrandomhouse.com/books/551483/the-order-of-time-by-carlo-rovelli/). (E. Segre & S. Carnell, Trans.). Riverhead Books. (Original work published 2017).
- Vaswani, A., et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762). *Advances in Neural Information Processing Systems, 30*.
- Zagzebski, L. T. (2012). [Epistemic Authority: A Theory of Trust, Authority, and Autonomy in Belief](https://academic.oup.com/book/12225). Oxford University Press.


