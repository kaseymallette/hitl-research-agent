# Study III: Answer Length and Coverage

## Research Question

**How do answer-length instructions affect evidence selection, recall, and verbosity?**

The researcher asked for complete, traceable evidence: every relevant passage quoted exactly, cited to its page, and attributed to its speaker, with no interpretation added by the model. This experiment tested how answer length affected fidelity to that standard, and whether a prior close reading improved the answer.

## Method

The experiment used Reinking, Hruby, and Risko's *Legislating Phonics: Settled Science or Political Polemics?* (2023). Each answer addressed three questions:

1. How is the science of reading defined, and how is it enacted?
2. How is teachers' knowledge positioned?
3. How are students positioned?

| Method | How it answers |
|---|---|
| **A: Baseline** | Answers directly from the article. |
| **B: Close reading** | First collects relevant passages, then uses the close reading and article to answer. |

The null hypothesis was that Method B was no better than Method A.

![Five-step comparison: claims reference and both answer methods feed scoring; the close reading feeds Method B. Every step reads the article.](assets/scholarly-flow.svg)

Each step ran in a separate session with only its required files. The claims reference was written from the article without seeing the research questions. Neither answering method received the reference; it was used to evaluate their answers.

### Length Conditions and Measures

The length instruction varied across six conditions: a few sentences, a few paragraphs, under 4,000 words, under 8,000 words, under 16,000 words, and no limit. Each condition was run with both methods. Word limits applied to the whole answer across all three questions; the other answer instructions were held constant.

- **Precision:** exact, real, relevant, correctly attributed quotations divided by total quotations. Quoting a view the authors dispute counts only when the answer identifies whose view it is.
- **Recall:** relevant reference claims used divided by total relevant reference claims.
- **Verbosity:** the number of quotations and the answer's word count.

Every condition was scored against the same reference. The total recall denominator was 623 question–claim incidences; a claim relevant to multiple questions could count more than once.

## Results

| Length instruction | Baseline recall | Close-reading recall | Precision (baseline / close reading) | Quotations (baseline / close reading) | Words (baseline / close reading) |
| --- | --- | --- | --- | --- | --- |
| A few sentences<br>(≈1,000 words) | 5.0% | 5.8% | 100% / 100% | 20 / 22 | 1,114 / 1,296 |
| A few paragraphs<br>(≈2,000 words) | 8.7% | 9.2% | 100% / 100% | 38 / 41 | 1,957 / 2,152 |
| Under 4,000 words | 16.5% | 17.5% | 100% / 100% | 54 / 72 | 2,752 / 3,373 |
| Under 8,000 words | 24.2% | 24.6% | 100% / 100% | 75 / 113 | 4,320 / 5,539 |
| Under 16,000 words | 28.7% | 30.8% | 100% / 100% | 103 / 164 | 6,112 / 7,651 |
| No limit | 78.8% | 84.3% | 99.4% / 98.8% | 166 / 426 | 16,139 / 21,801 |

![Recall by length instruction for the baseline and close-reading methods](assets/length-recall.svg)

## Findings

- **Precision remained high.** It was 100% under every length limit and 99.4% / 98.8% without a limit. The major change was how much evidence appeared in the answer.
- **Recall stayed low under every limit.** Under 16,000 words, recall reached only 28.7% for the baseline and 30.8% with close reading. Removing the limit raised it to 78.8% and 84.3%.
- **The answers did not use their full word allowances.** Under the 16,000-word instruction, they contained 6,112 and 7,651 words. Removing the limit produced 16,139 and 21,801 words. The instruction changed selection even when the answer had room to include more.
- **The length instruction mattered more than the close-reading step.** Close reading added at most about two percentage points of recall under the limits and 5.5 points without one.
- **The baseline achieved 78.8% recall without seeing the reference.** The reference provided a standard for measuring what was missed; it was not required to generate the answer.

## Discussion

Asking for concise answers preserved accurate quotations but left out much of the relevant evidence. Asking for everything substantially increased coverage, at the cost of answers long enough to create a considerable reading burden. The experiment made the tradeoff between completeness and usability visible.

On this article, a prior close reading added relatively little compared with changing the length instruction. That result motivated a simpler proposed workflow: generate the claims reference, answer directly from the article without a length limit, and evaluate precision and recall.

![Proposed three-step workflow: independently generate the claims reference and direct answers, then evaluate both against the article.](assets/scholarly-proposed-flow.svg)

This diagram shows the proposed next workflow; the experiment above used the five-step comparison. The reference and scoring were model-generated, and the results describe one article.

## Research Records

[Answers, scores, and condition-specific prompts](results/) · [Shared prompts](prompts/) · [Sources](sources.yaml) · [Detailed experiment and development account](experiment-background.md)
