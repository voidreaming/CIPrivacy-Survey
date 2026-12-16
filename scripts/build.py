"""Build the chapter statistics, figures, reading index, comparisons and BibTeX."""
from argparse import ArgumentParser
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
from overview import field_figure, refresh_overview

ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!-- generated index -->"
SECTIONS = {
    "bench": ("Benchmarks and evaluations", {
        "judgment": "Judging a described flow", "task": "Completing a task",
        "memory": "Reusing information over time", "parties": "Working with other parties"}),
    "method": ("Methods and behavior", {
        "before": "Control what enters the model", "prompt": "Guide the next decision",
        "weights": "Learn from examples and rewards", "states": "Probe or steer internal states",
        "release": "Check what leaves the system", "analysis": "Behavioral analyses"}),
    "norms": ("Norms and measurement", {
        "authority": "Authority and legitimacy", "people": "Preferences and disagreement",
        "measurement": "Validity of labels and scores", "composition": "Cumulative effects"}),
}
EXTRA = {"anchors": "Theory and related reviews", "foundation": "Foundations and extensions",
         "survey": "Neighboring surveys", "template": "Measurement and writing references"}
NORMS = {"model": "Model", "task": "Task", "given": "Rule", "user": "User", "learned": "Learned"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(stem):
    with (ROOT / "papers" / f"{stem}.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    result = {r["id"]: r for r in rows}
    require(len(rows) == len(result) and all(result), f"Duplicate or blank ID in {stem}")
    return result


def note(r):
    return f"notes/per_paper/{r['role']}/{r['id']}.md"


def validate(papers, benches, methods, library):
    for role, table in [("bench", benches), ("method", methods)]:
        require(table.keys() == {i for i, r in papers.items() if r["role"] == role}, role)
        for i, r in table.items():
            require(all(r[k] == papers[i][k] for k in ("name", "section")), f"Conflicting metadata {i}")
    for i, r in benches.items():
        for k in ("flip", "hold", "joint", "const", "label_agree", "judge_human"):
            choices = {"yes", "no"}
            if k in ("flip", "const"):
                choices.add("partly")
            if k == "judge_human":
                choices.add("n/a")
            require(r[k] in choices, f"{i} {k}")
        require(r["joint"] != "yes" or r["flip"] == "yes", f"Review joint criterion {i}")
        require(r["hold"] != "yes" or r["flip"] == "yes", f"Review hold criterion {i}")
        require(r["tp"] in {"explicit_field", "in_text_only", "absent"}, f"{i} tp")
        require(r["ambiguity"] in {"modelled", "filtered_out", "acknowledged_only",
                                   "not_discussed"}, f"{i} ambiguity")
        for key in ("looks_inside", "pressure", "inferred", "detail_level", "accumulation"):
            require(r[key] in {"0", "1"}, f"{i} {key}")
        if r["judge_human"] != "n/a":
            require("llm_judge" in r["scorer"].split(";"), f"Check output judge eligibility {i}")
    for i, r in methods.items():
        valid = r["norm_from"] == "-" if r["section"] == "analysis" else r["norm_from"] in NORMS
        require(valid, f"Method norm source {i}")
    expected_notes = set()
    for i, r in papers.items():
        role = r["role"]
        require(re.fullmatch(r"[\w.-]+", i) and all(r[k] for k in
                ("name", "title", "year", "authors", "source", "version", "url")), i)
        require(r["url"].startswith("https://") and re.fullmatch(r"\d{4}", r["year"]), i)
        require(r["anchor"] in {"0", "1"} and re.fullmatch("[a-f0-9]{64}", r["sha256"]), i)
        if r["source"] == "arXiv":
            require(re.fullmatch(re.escape(i) + r"v\d+", r["version"]) and
                    r["url"] == "https://arxiv.org/abs/" + r["version"] and
                    r["pdf"] == "https://arxiv.org/pdf/" + r["version"], i)
        if role in SECTIONS:
            require(r["section"] in SECTIONS[role][1] and r["question"] and
                    r["ci"] in {"central", "motivating", "absent"}, i)
            path = ROOT / note(r)
            expected_notes.add(path)
            content = path.read_text()
            require(content.startswith("# " + r["title"] + "\n") and r["url"] in content
                    and r["question"] in content and f"**{r['name']}**" in content, f"Stale note {i}")
            pages = [int(n) for n in re.findall(r"#page=(\d+)", content)]
            require(pages and 1 <= min(pages) <= max(pages) <= int(r["pages"]), f"Locator {i}")
        else:
            require(role in EXTRA and not r["ci"], i)
    require(expected_notes == set((ROOT / "notes/per_paper").rglob("*.md")), "Unindexed notes")
    require(len({r["sha256"] for r in papers.values()}) == len(papers), "Duplicate PDF bytes")
    if library:
        paths = {(r["role"], i) for i, r in papers.items()}
        paths.update(("anchors", i) for i, r in papers.items() if r["anchor"] == "1")
        require(paths == {(p.parent.name, p.stem) for p in (library / "pdfs").glob("*/*.pdf")},
                "Library inventory differs from the matrix")
        for role, i in paths:
            data = (library / "pdfs" / role / f"{i}.pdf").read_bytes()
            text = (library / "text" / role / f"{i}.txt").read_text()
            require(data.startswith(b"%PDF") and hashlib.sha256(data).hexdigest() == papers[i]["sha256"], i)
            require(len(re.findall(r"^=== PAGE \d+ ===", text, re.M)) == int(papers[i]["pages"]), i)
        print(f"Verified {len(paths)} PDF paths and page-marked texts")


def index(rows):
    counts = Counter(r["role"] for r in rows)
    core = sum(counts[g] for g in SECTIONS)
    lines = ["## Paper index", "",
             f"**{core} coded papers** · {counts['bench']} evaluations · {counts['method']} methods and analyses · {counts['norms']} norms and measurement papers",
             "", f"{len(rows) - core} additional references are listed separately. Each record has one primary home. "
             "Short names include editorial descriptions. Follow the paper link for the original title and version.", ""]
    for group, (heading, sections) in SECTIONS.items():
        lines.extend([f"### {heading}", ""])
        for section, label in sections.items():
            subset = [r for r in rows if r["role"] == group and r["section"] == section]
            lines += ["<details>", f"<summary><strong>{label}</strong> ({len(subset)})</summary>", "",
                      "| Paper | Review question | Evidence |", "|---|---|---|"]
            for r in sorted(subset, key=lambda r: r["id"], reverse=True):
                lines.append(f"| [{r['name']}]({r['url']}) · {r['year']} | {r['question']} | [Note]({note(r)}) |")
            lines += ["", "</details>", ""]
    lines.extend(["### Supporting literature", ""])
    for group, heading in EXTRA.items():
        subset = [r for r in rows if r["role"] == group]
        lines += ["<details>", f"<summary><strong>{heading}</strong> ({len(subset)})</summary>", ""]
        for r in sorted(subset, key=lambda r: (r["year"], r["title"])):
            lines.append(f"- {r['year']} · [{r['title']}]({r['url']})")
        lines.extend(["", "</details>", ""])
    return "\n".join(lines)


def guidance_table(methods):
    lines = ["| Intervention | " + " | ".join(NORMS.values()) + " | Total |",
             "|---|" + "---:|" * (len(NORMS) + 1)]
    active = [r for r in methods.values() if r["section"] != "analysis"]
    groups = SECTIONS["method"][1]
    for s in [k for k in groups if k != "analysis"] + [""]:
        parts = [r for r in active if not s or r["section"] == s]
        title = groups.get(s, "All interventions")
        lines.append(f"| {title} | " + " | ".join(str(sum(r["norm_from"] == n for r in parts))
                                                  for n in NORMS) + f" | {len(parts)} |")
    return lines


def comparisons(papers, benches, methods):
    def link(r):
        return f"[{r['name']}](../{note(papers[r['id']])})"

    lines = ["# What the designs support", "", "[Index](../README.md) · [Coding guide](../taxonomy/README.md) · [Review protocol](protocol.md)", "",
             "These are preliminary paper counts. A paper can use several datasets or report several experiments. "
             "Each row has a primary section to keep denominators explicit.", "", "## Benchmark design", "",
             "Columns overlap. A positive entry requires the corresponding feature in at least one coded condition. "
             "Separate items and within-task attributes are mutually exclusive primary codes. "
             "The stricter flip screen excludes partial cases. Joint analysis includes pair-level diagnostics.", "",
             "| Primary setting | Papers | Separate items | Within task | Flip | Partial | Hold | Joint |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for s, title in [*SECTIONS["bench"][1].items(), ("", "All evaluations")]:
        rows = [r for r in benches.values() if not s or r["section"] == s]
        counts = [len(rows)] + [sum(r[k] == v for r in rows) for k, v in [
            ("two_sided", "separate_items"), ("two_sided", "within_task_attributes"),
            ("flip", "yes"), ("flip", "partly"), ("hold", "yes"), ("joint", "yes")]]
        lines.append(f"| {title} | " + " | ".join(map(str, counts)) + " |")
    lines += ["", "See the [field audit](../evaluation/README.md#what-actually-changes) for an independent check of two released datasets. "
              "The [benchmark CSV](benchmark_design.csv) adds norm sources, scoring and validation fields.", "",
              "### Paper-level comparisons", "",
              "A dash means the feature was not identified under this screen. Check the linked note for broader forms of pairing. "
              "The flip, hold and joint columns use the narrower [review criteria](../taxonomy/README.md#matched-cases).", "",
              "| Paper | Setting | Positive evidence | Flip | Hold | Joint |", "|---|---|---|---|---|---|"]
    for r in sorted(benches.values(), key=lambda r: (list(SECTIONS["bench"][1]).index(r["section"]), r["id"])):
        sides = {"within_task_attributes": "within task", "separate_items": "separate items",
                 "no_only_inappropriate": "negative only", "two_metric_tradeoff": "trade-off", "other": "other"}
        flags = " | ".join({"no": "–", "yes": "yes", "partly": "partial"}[r[k]] for k in ["flip", "hold", "joint"])
        lines.append(f"| {link(r)} | {r['section']} | {sides[r['two_sided']]} | {flags} |")
    lines += ["", "## Methods by source of guidance", "",
              "Each intervention has one primary location and one principal source of guidance. "
              "Additional mechanisms remain in the [method CSV](method_design.csv). Behavioral analyses are listed separately.", "",
              *guidance_table(methods)]
    for s, title in SECTIONS["method"][1].items():
        lines += ["", "### " + title, ""]
        for r in methods.values():
            if r["section"] == s:
                lines.append("- " + link(r) + (" · " + NORMS[r["norm_from"]] if s != "analysis" else ""))
    return "\n".join(lines) + "\n"


def bibtex(r):
    fields = {"title": "{" + r["title"] + "}", "author": r["authors"].replace("; ", " and "),
              "year": r["year"], "url": r["url"]}
    kind = "misc"
    if r["source"] == "arXiv":
        fields.update(archivePrefix="arXiv", eprint=r["version"])
    else:
        if r["source"] == "Google Research":
            kind, fields["institution"] = "techreport", r["source"]
        elif r["id"].startswith("barth"):
            kind, fields["booktitle"] = "inproceedings", r["source"]
        else:
            kind, fields["journal"] = "article", r["source"]
        if r["url"].startswith("https://doi.org/"):
            fields["doi"] = r["url"].split("doi.org/")[1]
    key = "ci" + re.sub(r"\W", "", r["id"])
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields.items())
    return f"@{kind}{{{key},\n{body}\n}}\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated views are stale")
    parser.add_argument("--library", type=Path, help="Optional local directory with pdfs/ and text/")
    args = parser.parse_args()
    papers, benches, methods = map(read, ("paper_matrix", "benchmark_design", "method_design"))
    validate(papers, benches, methods, args.library)
    intro = (ROOT / "README.md").read_text()
    require(intro.count(MARKER) == 1, "Expected exactly one index marker")
    audit = json.loads((ROOT / "evaluation/field_changes.json").read_text())
    groups = json.loads((ROOT / "papers/reading_map.json").read_text())
    overview = refresh_overview(intro.partition(MARKER)[0], papers, benches,
                                guidance_table(methods), audit, groups)
    for paper, version, page in re.findall(
            r"https://arxiv.org/(?:abs|pdf)/(\d{4}\.\d+)(v\d+)?(?:#page=(\d+))?\)", overview):
        require(paper in papers and papers[paper]["version"] == paper + version,
                f"Check cited README version for {paper}")
        require(not page or 1 <= int(page) <= int(papers[paper]["pages"]),
                f"Check README locator for {paper}, page {page}")
    views = {"README.md": overview + MARKER + "\n\n" + index(papers.values()),
             "figures/field-changes.svg": field_figure(audit),
             "papers/comparisons.md": comparisons(papers, benches, methods),
             "papers/bibtex/all.bib": "\n".join(bibtex(r) for r in papers.values())}
    for name, content in views.items():
        path = ROOT / name
        if args.check:
            require(path.is_file() and path.read_text() == content, f"Rebuild {name}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content)
    if args.check:
        for path in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text()):
                if target.startswith(("https://", "http://")):
                    continue
                filename, _, anchor = target.partition("#")
                dest = (path.parent / filename).resolve() if filename else path
                require(dest.is_relative_to(ROOT) and dest.is_file(), f"Broken link in {path}: {target}")
                if anchor and dest.suffix == ".md":
                    headings = re.findall(r"^#+ (.+)$", dest.read_text(), re.M)
                    slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                    require(anchor in slugs, f"Missing heading in {path}: {target}")
    print(f"{len(papers)} records, {len(benches)} evaluations, {len(methods)} methods and analyses")


if __name__ == "__main__":
    main()
