# Study II: Retrieval for Research Questions

## Research Question

**Does retrieving from structured AI analyses help answer research questions better than retrieving directly from source text?**

[Study I](../01-water-research-pilot/README.md) produced detailed article analyses, but their length made them cumbersome to read. This experiment tested using those analyses as a retrieval collection: could their structure help select useful evidence and turn it into a manageable answer?

## Method

Three questions were asked of the same ten-article water collection:

- **Q1:** Why is freshwater, particularly drinking-quality water, used for cooling, and when could other supplies meet the same requirements?
- **Q5:** What does the collection establish about desalination compared with reclaimed water or lower-water cooling?
- **Q8:** Where does agreement reflect independent evidence, and where does it reflect shared estimates, datasets, or illustrative cases?

Each question was answered using two retrieval approaches:

| Approach | Material searched |
|---|---|
| Source-text RAG | Passages from the original articles |
| Structured-analysis RAG | AI-generated close readings, claims references, and argument evaluations |

Both approaches used a 4,000-token budget for retrieved item text and GPT-6.1 Sol at medium effort to write the answer. The source-text index contained 1,218 chunks; the analysis index contained 1,751. The answering instructions required citations to retrieved items, distinguished source claims from model judgments, and suggested 600–1,000 words.

The records name the same [answer prompt](prompts/06_answer.md), but their saved prompt hashes differ between approaches. The comparison therefore cannot be described as holding the exact prompt version constant.

## Results

The experiment produced six answers, ranging from 859 to 930 words. The retrieval records show which articles reached each answer and which retrieved items it cited.

| Question | Approach | Articles retrieved | Articles cited | Items cited / retrieved |
|---|---|---:|---:|---:|
| Q1 | Source text | 8 | 7 | 12 / 23 |
| Q1 | AI analyses | 8 | 5 | 12 / 20 |
| Q5 | Source text | 7 | 6 | 17 / 25 |
| Q5 | AI analyses | 9 | 9 | 19 / 21 |
| Q8 | Source text | 8 | 6 | 19 / 24 |
| Q8 | AI analyses | 10 | 9 | 22 / 30 |

An article counts once even when several of its items were retrieved or cited. Item counts represent distinct retrieved items cited at least once, rather than the total number of citation appearances. These counts measure selection and use, not answer accuracy.

![Articles and evidence items retrieved and cited by each approach](assets/trial-retrieval.svg)

### How the Answers Differed

**Q1: similar conclusions with different source use.** Both answers distinguish the water quality needed by cooling equipment from a universal requirement for drinking-quality water. Both approaches retrieved eight articles, but the source-text answer cited seven and the structured-analysis answer cited five. Retrieving an article did not guarantee that its evidence appeared in the answer.

**Q5: structured retrieval brought more evaluations into the answer.** The structured approach retrieved and cited nine articles, compared with seven retrieved and six cited for source text. Eight of its nineteen cited items were argument evaluations. For example, the source-text answer says its Kanbur passages do not provide performance results establishing the advantage of waste-heat integration; the structured answer uses an evaluation questioning the paper's thermodynamic and sustainability measures. The approaches supplied different kinds of support for their assessments.

**Q8: more articles did not mean independent corroboration.** Structured retrieval reached all ten articles and cited nine, compared with eight retrieved and six cited for source text. Its answer identifies repeated representations of the same source in a close reading and a claims reference. It also reports retrieving inventory instructions and section labels. A broader spread of retrieved articles therefore did not, by itself, establish a broader base of independent evidence.

## Discussion

Retrieval made the long analyses available through answers of roughly 900 words. The comparison shows that changing the retrieval collection changed both which articles were used and what kind of material supported the answer. Structured retrieval could surface an argument evaluation alongside a source claim, while source-text retrieval supplied passages from the article itself.

The structured approach reached more articles for Q5 and Q8, but that advantage did not hold for articles cited in Q1. Multiple representations of one article also created opportunities for repetition. More retrieved material or more citations did not necessarily mean a better answer.

The [codebook](CODEBOOK.md) sets out criteria for evaluating attribution, argument, and water-specific distinctions. The existing records show differences in evidence selection and use; they do not establish that either approach produced more accurate answers.

## Research Records

[Source-text answers and retrieval records](answers/rag/) · [Structured-analysis answers and retrieval records](answers/structured/) · [Answer prompt](prompts/06_answer.md) · [Codebook](CODEBOOK.md)
