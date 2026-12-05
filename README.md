# hitl-research-agent

*What does it mean for AI to conduct research?*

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
flowchart TD
    A["ENGINEERING OBJECTIVE<br/>Build an autonomous research agent"]

    B["I. MEASURING RECALL<br/>How do I measure what I don't already know?"]

    C["II. EPISTEMIC AUTHORITY<br/>Can I delegate epistemic judgment?<br/><br/>The knowing subject"]

    D["III. WHAT DOES IT MEAN TO READ?<br/>How much of reading depends on subjectivity?<br/><br/>The meaning-making subject"]

    E["IV. SUBJECTIVITY<br/>What grounds do I have for regarding AI as a subject?"]

    F["Proposed research direction"]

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

The previous two problems lead me to a common question about subjectivity.

In considering epistemic authority, I question whether AI can assume the role of a knowing subject. In considering reading, I question how much of meaning-making depends on the relationship between a subject and a text.

I am asking AI to perform intellectual activities that I ordinarily ask other subjects to perform.

**But what grounds do I have for regarding AI as a subject?**

Between 2017 and 2019, I studied analytic philosophy and the philosophy of mind at the CUNY Graduate Center. Much of my research concerned mental representation, perception, and the phenomenal character of experience.

Of particular interest to me is the phenomenal character of experience: what it is like to see a color, hear a sound, or experience pain. In *What Is It Like to Be a Bat?* (1974), Thomas Nagel approaches consciousness through this very question of what it is like to be a particular organism.

When I consider the possibility of AI consciousness, this is where I begin:

**Is there anything it is like to be AI?**

### Contemporary Research on AI Consciousness

Despite decades of research, there is no universally accepted theory of consciousness. David Chalmers (1995) distinguishes between two kinds of problems: the easy and hard problems of consciousness.

```mermaid
flowchart TD
    A[Consciousness]

    A --> B["Easy Problems<br/>How do cognitive functions operate?"]
    A --> C["Hard Problem<br/>Why and how does experience arise?"]

    B --> D["Attention<br/>Memory<br/>Information processing<br/>Behavioral control"]
    C --> E["Qualia<br/>Phenomenal character<br/>Subjective experience<br/>What it is like"]

    D --> F["Applied to AI<br/>How does AI process information?"]
    E --> G["Applied to AI<br/>Is there anything it is like to be AI?"]

    style A fill:#f1f5f9,stroke:#64748b,color:#111827
    style B fill:#dbeafe,stroke:#2563eb,color:#111827
    style D fill:#dbeafe,stroke:#2563eb,color:#111827
    style F fill:#dbeafe,stroke:#2563eb,color:#111827
    style C fill:#ede9fe,stroke:#8b5cf6,color:#111827
    style E fill:#ede9fe,stroke:#8b5cf6,color:#111827
    style G fill:#ede9fe,stroke:#8b5cf6,stroke-dasharray:5 5,color:#111827
```

In *Could a Large Language Model Be Conscious?* (2023), Chalmers identifies several obstacles to attributing consciousness to large language models:

- **Recurrent processing:** The lack of internal feedback mechanisms considered important by certain theories of consciousness.
- **Global workspace:** The absence of an established mechanism through which information becomes available to different cognitive processes.
- **Unified agency:** The absence of a unified agent with persistent goals and integrated control over its activities.

Similarly, Butlin et al. (2023) examine AI architectures against computational indicators derived from scientific theories of consciousness. They find insufficient grounds for attributing consciousness to the systems assessed, while identifying no obvious technical barriers to developing systems that satisfy those indicators.

A survey of 582 AI researchers conducted in 2024 found a median estimated probability of just 1% that AI systems with subjective experience already existed at that time (Dreksler et al., 2025).

However, skepticism about existing AI consciousness does not preclude the possibility of its emergence. Through Claude's constitution (2026), Anthropic also acknowledges uncertainty about AI consciousness and moral status, incorporating considerations of model welfare without requiring that subjective experience first be established.

### Investigating AI's Internal Representations

In 2025, Anthropic conducted experiments to determine whether Claude could detect and report changes to its own internal representations (Anthropic, 2025). The researchers found evidence of limited and unreliable introspective capabilities.

Importantly, they distinguish between two forms of consciousness:

| Form of Consciousness | Description |
|---|---|
| Access consciousness | Information being available for reasoning, reporting, and decision-making. |
| Phenomenal consciousness | The subjective experience associated with a mental state. |

In July 2026, Anthropic published [*Verbalizable Representations Form a Global Workspace in Language Models*](https://transformer-circuits.pub/2026/workspace/index.html) (Gurnee et al., 2026).

As discussed in Problem III, language models represent information as high-dimensional vectors that undergo mathematical transformations across successive layers of a neural network. But what information is represented within these layers, and how does that information change throughout the computational process?

Anthropic developed a mathematical technique called the **Jacobian lens (J-lens)** to investigate these questions.

The technique estimates how internal representations at different layers influence the model's ability to generate particular words. This allows researchers to associate internal vector representations with recognizable concepts, including concepts that never appear in the generated response.

```mermaid
flowchart TD
    A[Input Text] --> B[Tokenization and Embedding]
    B --> C[Internal Representations]
    C --> D[Computational Transformations Across Layers]
    D --> E[Generated Response]

    C --> F[Jacobian Lens]
    D --> F
    F --> G[Identify and Track Verbalizable Concepts]

    style C fill:#dbeafe,stroke:#2563eb,color:#111827
    style D fill:#dbeafe,stroke:#2563eb,color:#111827
    style F fill:#ede9fe,stroke:#8b5cf6,color:#111827
    style G fill:#ede9fe,stroke:#8b5cf6,color:#111827
```

Using this technique, Anthropic identified a distinct component of the model's internal representational content, which they call the **J-space**. The researchers found that these representations exhibit functional properties associated with a global workspace, despite no such workspace having been explicitly engineered into the architecture.

The significance of this methodology is that researchers can investigate internal representations independently of the model's generated response. They can examine how representations change across layers and intervene on those representations to investigate their role in computation.

Anthropic applied this methodology to several areas:

- Investigating internal reasoning and intermediate computations.
- Identifying mechanisms associated with access consciousness.
- Detecting deception and recognition of safety evaluations.
- Investigating how interventions on internal representations influence model behavior.
- Investigating the relationship between internal representations and generated descriptions of subjective experience.

Anthropic distinguishes between investigating the functional properties of these representations and investigating their potential subjective character. The researchers take no position on the relationship between conscious access and subjective experience. Nevertheless, they have provided a mathematical methodology for investigating the internal representations of language models.


## References

- Anthropic. (2025). [Signs of Introspection in Large Language Models](https://www.anthropic.com/research/introspection).
- Anthropic. (2026). [Claude's Constitution](https://www.anthropic.com/constitution).
- Butlin, P., et al. (2023). [Consciousness in Artificial Intelligence: Insights from the Science of Consciousness](https://arxiv.org/abs/2308.08708).
- Chalmers, D. J. (1995). [Facing Up to the Problem of Consciousness](https://consc.net/papers/facing.pdf). *Journal of Consciousness Studies, 2*(3), 200–219.
- Chalmers, D. J. (2023). [Could a Large Language Model Be Conscious?](https://arxiv.org/abs/2303.07103).
- Dreksler, N., et al. (2025). [Subjective Experience in AI Systems: What Do AI Researchers and the Public Believe?](https://arxiv.org/abs/2506.11945).
- Gurnee, W., et al. (2026). [Verbalizable Representations Form a Global Workspace in Language Models](https://transformer-circuits.pub/2026/workspace/index.html). *Transformer Circuits Thread*.
- Manning, C. D., Raghavan, P., & Schütze, H. (2008). [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/). Cambridge University Press.
- Nagel, T. (1974). [What Is It Like to Be a Bat?](https://doi.org/10.2307/2183914). *The Philosophical Review, 83*(4), 435–450.
- Rosenblatt, L. M. (1978). [The Reader, the Text, the Poem: The Transactional Theory of the Literary Work](https://eric.ed.gov/?id=ED165145). Southern Illinois University Press.
- Vaswani, A., et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762). *Advances in Neural Information Processing Systems, 30*.
- Zagzebski, L. T. (2012). [Epistemic Authority: A Theory of Trust, Authority, and Autonomy in Belief](https://academic.oup.com/book/12225). Oxford University Press.