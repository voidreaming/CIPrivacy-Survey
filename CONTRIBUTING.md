# Updating this survey

Start with a [paper suggestion](.github/ISSUE_TEMPLATE/paper.md) or a correction linked to an exact source page. Include the version you read. Related work can be proposed without assigning a category in advance.

## Add a record

1. Check [the matrix](papers/paper_matrix.csv) for the identifier, title and related releases. Use one ID per paper. Preserve the original submission year for arXiv. Set `anchor` to 1 only for reading-list anchors. Keep PDFs and extracted text outside this repository.
2. Fill the metadata, page count and hash in the matrix. Choose a primary home under the [coding rules](taxonomy/README.md). Only coded papers need a review question and a CI framing. Use the semicolon followed by a space between authors.
3. For a coded paper, add `notes/per_paper/<role>/<id>.md`. Start from [a worked example](notes/per_paper/bench/2610.24494.md). Include the exact title, versioned link, short name in bold, matrix question and at least one relevant PDF page link. Explain the comparison, the evidence and its limitations. Record what is unclear.
4. Add a matching row in [benchmark design](papers/benchmark_design.csv) or [method design](papers/method_design.csv) for those roles. Keep IDs, short names and sections identical. Explain any disputed code in the [review queue](notes/REVIEW_QUEUE.md).
5. Place each coded paper in one comparison in the [reading map](papers/reading_map.json). Add its ID and a short account of what it varies or measures. Keep the papers in reading order. The group’s final column should say what readers can learn by comparing them. Use the benchmark’s primary setting, `methods` for interventions and analyses, `validity` for measurement papers, and `norms` for the other norm studies.
6. Rebuild with Python 3.10 or later. Edit the outline, paper families and open questions directly in README. The build replaces each `<!-- stats:… -->` block, the field-change figure and the paper index. Check source versions and dated interpretations when the evidence changes.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s evaluation
```

With a local library, add `--library /path/to/ci-survey-library` to the check. The optional check compares all PDF digests, folder assignments, duplicate anchor paths and page-marker counts against the matrix. The [paired-field audit](evaluation/README.md#what-actually-changes) runs separately on two upstream files.

A successful build checks structure and synchronization. Anyone changing a scientific claim should read the cited passage in context and identify the scope of the change. Cite original work for its results. Do not commit third-party full texts, unpublished inputs or credentials.
