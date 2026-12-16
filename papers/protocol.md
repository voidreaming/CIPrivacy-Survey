# Review scope and provenance

[Corpus](paper_matrix.csv) · [Definitions](../taxonomy/README.md) · [Review queue](../notes/REVIEW_QUEUE.md)

**Snapshot prepared 16 December 2026.** This is a structured, selective survey. It supports comparisons within the assembled literature. The available logs do not establish exhaustive coverage, independent duplicate screening or a complete exclusion ledger.

## Where the records came from

The original search combined 15 arXiv queries (up to 600 results per query), forward citations of 32 seed papers in Semantic Scholar and a prior project bibliography. The saved arXiv search contains 498 records. Search themes include contextual integrity, privacy norms, oversharing, minimization, agent privacy, memory, permissions, privacy reasoning and legal compliance. The original merge used the first 90 alphanumeric characters of a normalized title, then attached keyword flags for topic screening. It produced **1,297 candidate rows**. This approximate key can combine different works or miss a renamed version.

The core list was separately curated. 123 of its 124 identifiers occur in the candidate file. [HUSH-Bench](../notes/per_paper/bench/2606.06055.md) is in the coded collection but absent by ID from that file. Its acquisition route is unresolved. Subtracting 124 from 1,297 would give a misleading exclusion count. See the [search strings and seeds](search.md).

Include work where a language model or agent assesses, enacts or constrains a personal information flow, plus work that tests the validity of those norms or measurements. Include adjacent diagnostics when they isolate a relevant prerequisite, with the limitation made explicit. General training-data extraction, generic agent security and broad privacy surveys belong outside the analytic sample unless a relevant flow decision is evaluated. The collection is weighted toward arXiv and recent English-language work.

## What is counted

| Primary role | Records | Use |
|---|---:|---|
| Benchmarks and evaluations | 59 | Compare what is observed and how cases are constructed |
| Methods and behavioral analysis | 40 | 37 primary interventions and 3 analyses |
| Norms and measurement | 25 | Interpret the authority and validity of targets and scores |
| Additional anchors | 7 | Theory, formalization and related reviews |
| Foundations and extensions | 9 | Earlier designs and extensions outside the LLM sample |
| Neighboring surveys | 7 | Scope comparison |
| Methodological and writing references | 9 | Contrast sets, validity and survey design |

The library has 161 paths and 156 distinct PDF byte sequences. The five duplicates are exact copies of [the CI critique](https://arxiv.org/abs/2501.19173), [MPCI-Bench](https://arxiv.org/abs/2601.08235), [ConCI](https://arxiv.org/abs/2610.24494) and two [agent](https://arxiv.org/abs/2606.26627) [surveys](https://arxiv.org/abs/2607.06608). The `anchor` flag preserves all twelve original anchor selections. The two failed downloads were replaced from [Cornell](https://nissenbaum.tech.cornell.edu/papers/H.%20Nissenbaum%2C%20_Privacy%20as%20Contextual%20Integrity.pdf) and [Stanford](https://crypto.stanford.edu/~jcm/papers/barth-datta-mitchell-nissenbaum-2006.pdf). Both have new page-marked texts.

A record is an arXiv ID or a named source, counted once. Related reports can describe overlapping systems or tasks. The [June](../notes/per_paper/bench/2506.20737.md) and [October](../notes/per_paper/bench/2510.15186.md) MAGPIE records describe 158 and 200 scenarios respectively. They are separate reports in the table and a single line of work in the synthesis. Derived datasets can reuse cases. Never interpret paper counts as numbers of independent replications.

## What was checked

The master matrix retains title, ordered authors, source, version, year, links, physical page count and SHA-256 digest. arXiv years use first submission and links point to the version in the saved metadata. Publication dates and journal status can differ. The seven additional anchor entries use publisher or author sources. Bibliography entries for arXiv items intentionally identify the reviewed preprint.

The original full-text coding supplies the study-design fields and findings in 124 reading notes. This edition adds focused review questions and links supporting passages to PDF pages. A locator is emitted when a normalized fragment of at least 22 characters from a stored evidence quotation occurs on one page only. Matching normalizes Unicode, hyphenation, punctuation and spacing. It verifies the location of words. A reviewer must still check whether they support the paraphrase, population, metric and conclusion. Dashes can reflect missing evidence, repeated passages or multi-page text. The last column is a reading aid.

The [comparison tables](comparisons.md) summarize a second design screen over those notes. Counts are provisional. The [paired-field audit](../evaluation/README.md#what-actually-changes) is a separate calculation on two pinned data releases. The policy example and predictions are synthetic. This repository contains no new model run.

## Reproducibility boundary

The CSVs and notes are sufficient to regenerate the public index, bibliography and comparisons offline. The script can verify the private library when supplied. The original PDFs, text extracts, quoted source annotations and full search responses remain outside the repository. The public files do not reconstruct the original ranking, every screening decision or independent agreement. New additions should record inclusion reasons and resolve related versions before updating a published count.
