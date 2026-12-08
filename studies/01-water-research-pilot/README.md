# Study I: Water Research Pilot

## Research Question

**Why does AI infrastructure use freshwater, and under what conditions could alternative cooling methods or water supplies, including desalination, reduce pressure on local freshwater resources?**

I collected ten articles to investigate this question. The study distinguishes freshwater, drinking-quality water, and water suitable for a particular cooling process, and examines desalination as a possible supply option.

This pilot examines the accuracy and usefulness of AI-generated close readings and argument evaluations, including the model judgments used to assess them. The water question provides the subject matter.

## Method

Each article went through five separate calls:

1. **Close reading:** follow the article from beginning to end, recording its claims, supporting evidence, and argument structure.
2. **Claims reference:** independently list the article's claims from the article alone.
3. **Close-reading judgment:** check the reading against the article and claims reference.
4. **Argument evaluation:** evaluate the argument using the article and close reading.
5. **Argument judgment:** check the evaluation against the article.

![Close reading and claims reference feed the close-reading judgment; argument evaluation feeds the argument judgment; both judgments go to researcher review.](assets/single-source-flow.svg)

The close reading and argument evaluation were separated because asking for both in one prompt caused evaluation to crowd out the authors' claims. The readings distinguish the authors' claims from the model's interpretations and retain qualifications, units, and scope conditions.

### Input and Configuration

The collection used GPT-6.1 Sol at medium effort with PDF input. Before choosing this setup, the Barnett experiment compared three model configurations, each reading the PDF and prepared text with image crops, using the same prompts.

The PDF close reading won the final under both A/B label assignments. The argument-evaluation comparison was treated as tied because its preference followed the label. Prepared text had required manual fixes, so the comparison supported using the PDF directly for this pilot. The [evaluation key](evaluation/EVALUATION_KEY.md) records the configuration comparisons and decisions.

## Results

All ten articles were analyzed and judged, producing fifty analysis files. Their evaluation scores are recorded in [results.yaml](results.yaml).

The [rubric](RUBRIC.md) scores below are for the accepted version of each reading.

**Close reading**, from 03. A1 is the share of sampled claims, and of their
support items, scored 2. A2 counts reference items missed or partial, A3 is
out of 2, and A4 counts mechanical failures.

| Article | A1 claims | A1 support | A2 missed | A3 | A4 failures |
| --- | ---: | ---: | ---: | ---: | ---: |
| Alissa et al. 2025 | 100% | 100% | 0 | 2 | 0 |
| Alston et al. 2026 | 97% | 100% | 0 | 2 | 0 |
| Barnett-Itzhaki 2026 | 97% | 100% | 0 | 2 | 0 |
| Ceres 2026 | 93% | 100% | 0 | 1 | 0 |
| CRS 2026 | 97% | 100% | 0 | 1 | 0 |
| Herrera et al. 2025 | 93% | 100% | 0 | 1 | 6 |
| Kanbur et al. 2020 | 100% | 100% | 0 | 2 | 0 |
| Katakam et al. 2027 | 93% | 91% | 0 | 1 | 0 |
| Lei et al. 2025 | 97% | 100% | 1 | 1 | 0 |
| Li et al. 2025 | 97% | 100% | 0 | 1 | 0 |

**Argument evaluation**, from 05. B1–B5 are out of 2. B6 gives the problems
the evaluation raised that the judge confirmed, and its factual errors.

| Article | B1 | B2 | B3 | B4 | B5 | B6 confirmed | B6 errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Alissa et al. 2025 | 2 | 2 | 2 | 2 | 2 | 8/8 | 0 |
| Alston et al. 2026 | 2 | 2 | 2 | 2 | 2 | 13/13 | 0 |
| Barnett-Itzhaki 2026 | 2 | 1 | 2 | 2 | 2 | 11/13 | 0 |
| Ceres 2026 | 2 | 1 | 2 | 2 | 2 | 10/12 | 0 |
| CRS 2026 | 2 | 2 | 2 | 1 | 2 | 16/16 | 0 |
| Herrera et al. 2025 | 2 | 1 | 2 | 2 | 2 | 15/17 | 0 |
| Kanbur et al. 2020 | 2 | 1 | 2 | 2 | 2 | 13/13 | 0 |
| Katakam et al. 2027 | 2 | 2 | 2 | 2 | 2 | 11/11 | 0 |
| Lei et al. 2025 | 2 | 1 | 2 | 2 | 2 | 13/16 | 0 |
| Li et al. 2025 | 2 | 1 | 2 | 2 | 2 | 14/17 | 0 |

The close-reading judgments reported high attribution fidelity, while identifying some weakened qualifications, missed material, and extraction errors. The argument judgments confirmed many criticisms while finding others only partly supported.

### Model-as-Judge Comparisons

The evaluations also tested the judge. Runs were compared without configuration names, and later comparisons swapped the A/B labels between separate sessions.

In Barnett Experiments 1–4, the close-reading comparisons all favored A and the argument-evaluation comparisons all favored B. In the Barnett final, swapping labels changed which argument evaluation was preferred; those evaluations were treated as tied. The Kanbur final favored the same underlying run under both label assignments, although the margins were narrow. The [evaluation key](evaluation/EVALUATION_KEY.md) records the comparisons and decisions.

## Discussion

The workflow produced accurate results, but the close readings were long and verbose. Each article generated a substantial JSON document recording the reading step by step, including claims, supporting evidence, citations, and interpretations of the argument. Across the ten articles, these documents contained between 20 and 56 reading steps each.

For me, this created another body of text to read and process alongside the articles themselves. The structured format made individual claims available for inspection, but the volume of detail made the close readings cumbersome to use. Accuracy alone did not make the output useful: the system could represent an article faithfully while still leaving me with a long JSON document to work through. Producing a detailed analysis and helping me understand the research were different accomplishments.

The judge comparisons exposed another problem: a favorable verdict could depend on the A/B label. Evaluating the readings therefore required examining the reliability of the evaluation itself. A high score alone did not resolve either the judgment problem or the verbosity problem.

## Research Records

[Sources](sources.yaml) · [Results](results.yaml) · [Prompts](prompts) · [Article analyses and judgments](analyses) · [Comparison runs](runs/) · [Prepared inputs](inputs/preparation/) · [Comparative judgments](judgments/) · [Evaluation key](evaluation/EVALUATION_KEY.md)
