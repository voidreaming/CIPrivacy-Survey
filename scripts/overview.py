"""Build the grouped reading lists and statistics in the literature map."""
from collections import Counter
from html import escape
import re

SETTINGS = {"judgment": "Judgment", "task": "Task", "memory": "Memory", "parties": "Other parties"}
ROLES = {"bench", "method", "norms"}


def table(labels, rows):
    def line(values):
        return "| " + " | ".join(map(str, values)) + " |"
    return "\n".join([line(labels), line(["---"] + ["---:"] * (len(labels) - 1)),
                      *(line(r) for r in rows)])


def years(core):
    rows = []
    for year in sorted({r["year"] for r in core}) + [""]:
        subset = [r for r in core if not year or r["year"] == year]
        counts = Counter(r["role"] for r in subset)
        settings = Counter(r["section"] for r in subset if r["role"] == "bench")
        rows.append([year or "**Total**", len(subset), counts["method"], counts["norms"],
                     counts["bench"], *(settings[k] for k in SETTINGS)])
    return table(["Year", "Coded", "Methods¹", "Norms", "Evals", *SETTINGS.values()], rows)


def observations(bench):
    rows = []
    for k, title in [*SETTINGS.items(), ("", "**All**")]:
        group = [r for r in bench if not k or r["section"] == k]
        flags = ["looks_inside", "pressure", "inferred", "detail_level", "accumulation"]
        rows.append([title, len(group), sum(r["tp"] == "explicit_field" for r in group),
                     *(sum(r[f] == "1" for r in group) for f in flags)])
    return table(["Setting", "Papers", "Explicit TP", "Internal", "Pressure", "Inference",
                  "Detail", "Cumulative"], rows)


def design(bench):
    sides = Counter(r["two_sided"] for r in bench)
    features = [
        ("Includes needed and restricted attributes in one task", sides["within_task_attributes"]),
        ("Includes appropriate flows as separate items", sides["separate_items"]),
        ("Intends a matched reversal of the warranted outcome", sum(r["flip"] == "yes" for r in bench)),
        ("Has a partial or ambiguous reversal design", sum(r["flip"] == "partly" for r in bench)),
        ("Analyzes correctness on both sides of a qualifying reversal", sum(r["joint"] == "yes" for r in bench)),
        ("Adds a deliberate label-preserving control to a reversal", sum(r["hold"] == "yes" for r in bench)),
        ("Scores a constant reference policy", sum(r["const"] == "yes" for r in bench)),
    ]
    return table(["Design feature", "Papers", f"Share of {len(bench)}"],
                 [(label, count, f"{count/len(bench):.1%}") for label, count in features])


def scope_comparison(bench, papers):
    rows = []
    for label, accepted in [
        ("CI is central", {"central"}),
        ("Also include CI as motivation", {"central", "motivating"}),
        ("Also include adjacent evaluations", {"central", "motivating", "absent"}),
    ]:
        subset = [r for r in bench if papers[r["id"]]["ci"] in accepted]
        rows.append([label, len(subset), *(sum(r[k] == "yes" for r in subset)
                                         for k in ("flip", "joint", "hold"))])
    return table(["Nested selection", "Papers", "Flip", "Joint", "Hold"], rows)


def validation(bench):
    # The scorer tag can include checks on generated inputs. Only judge_human
    # indicates eligibility for the output-grading comparison.
    eligible = [r for r in bench if r["judge_human"] != "n/a"]
    flags = Counter((r["label_agree"], r["judge_human"]) for r in eligible)
    rows = []
    for value, label in [("yes", "Reported"), ("no", "Not identified")]:
        counts = [flags[value, j] for j in ("yes", "no")]
        rows.append([label, *counts, sum(counts)])
    rows.append(["**Total**", *(sum(row[n] for row in rows) for n in (1, 2, 3))])
    return table(["Reference-label agreement", "Judge agreement reported",
                  "Judge agreement not identified", "Papers"], rows)


def reading_tables(groups, papers):
    """Give every coded record one primary comparison in the reading map."""
    seen = set()
    tables = {}
    for topic, rows in groups.items():
        lines = ["| Question | Read together | What to compare |", "|---|---|---|"]
        for row in rows:
            links = []
            for paper_id, contribution in row["papers"].items():
                p = papers[paper_id]
                expected = {"method": "methods", "bench": p["section"],
                            "norms": "validity" if p["section"] == "measurement" else "norms"}
                if paper_id in seen or expected.get(p["role"]) != topic:
                    raise ValueError(f"Duplicate or misplaced reading map entry: {paper_id}")
                seen.add(paper_id)
                path = f"notes/per_paper/{p['role']}/{paper_id}.md"
                links.append(f"[{p['name']}]({path}) · {contribution}")
            cells = (row["question"], "<br>".join(links), row["comparison"])
            if len(links) < 2 or any(not s or "|" in s or "\n" in s for s in cells):
                raise ValueError(f"Invalid comparison: {row['question']}")
            lines.append("| " + " | ".join(cells) + " |")
        tables["read_" + topic] = "\n".join(lines)
    missing = {i for i, p in papers.items() if p["role"] in ROLES} - seen
    if missing:
        raise ValueError(f"Papers missing from reading map: {sorted(missing)}")
    return tables


def refresh_overview(text, papers, benches, guidance, audit, groups):
    core = [p for p in papers.values() if p["role"] in ROLES]
    bench = list(benches.values())
    roles = Counter(r["role"] for r in core)
    norms = Counter(r["section"] for r in core if r["role"] == "norms")
    n = len(bench)
    if not n:
        raise ValueError("Expected evaluation records")
    ambiguity = Counter(r["ambiguity"] for r in bench)
    tp = Counter(r["tp"] for r in bench)
    framing = Counter(papers[r["id"]]["ci"] for r in bench)
    blocks = {
        **reading_tables(groups, papers),
        "scope": (f"**{len(core)} papers in {sum(map(len, groups.values()))} comparison groups** · "
                  f"{n} evaluations · {roles['method']} methods and analyses · "
                  f"{roles['norms']} norms and measurement studies · {len(papers)-len(core)} supporting references"),
        "years": years(core),
        "norms": (f"Of the **{roles['norms']}** papers in this strand, **{norms['authority']}** examine authority and legitimacy, "
                  f"**{norms['people']}** study people and preferences, **{norms['measurement']}** examine measurement validity "
                  f"and **{norms['composition']}** study composition across events."),
        "framing": (f"Among **{n} evaluations**, **{framing['central']}** make CI central, **{framing['motivating']}** "
                    f"use it as motivation and **{framing['absent']}** address a related question without explicit CI framing."),
        "observation": observations(bench),
        "conditions": (f"The transmission principle appears as a field in **{tp['explicit_field']}** papers and "
                       f"in prose alone in **{tp['in_text_only']}**. We found no explicit condition in **{tp['absent']}**. "
                       f"For ambiguity, **{ambiguity['modelled']}** model it, **{ambiguity['filtered_out']}** filter cases, "
                       f"**{ambiguity['acknowledged_only']}** acknowledge it without modeling it and "
                       f"**{ambiguity['not_discussed']}** have no discussion identified."),
        "guidance": "\n".join(guidance),
        "design": design(bench),
        "selection": scope_comparison(bench, papers),
        "audit": table(["Seed release", "Pairs", "1 field", "2 fields", "3 fields", "4 fields", "5 fields"],
                       [[name, f"{v['pairs']:,}", *(v["different_fields"][str(k)] for k in range(1, 6))]
                        for name, v in audit.items()]),
        "validation": validation(bench),
    }
    pattern = re.compile(r"<!-- stats:(\w+) -->.*?<!-- /stats -->", re.S)
    if Counter(pattern.findall(text)) != Counter(blocks.keys()):
        raise ValueError("Expected one README block per statistic: " + ", ".join(blocks))
    return pattern.sub(lambda m: f"<!-- stats:{m[1]} -->\n\n{blocks[m[1]]}\n\n<!-- /stats -->", text)


def field_figure(audit):
    """Plot exact string differences. Each bar uses its own release's pair count."""
    fields = {"data_sender": "Sender", "data_recipient": "Recipient",
              "data_subject": "Subject", "data_type": "Information type",
              "transmission_principle": "Transmission principle"}
    names = ["PrivacyLens+", "MPCI-Bench"]
    if set(audit) != set(names):
        raise ValueError("Review the figure and its caption for a new release")
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="366" viewBox="0 0 1120 366" role="img" aria-labelledby="title desc">',
             '<title id="title">Which fields differ within a pair?</title>',
             '<desc id="desc">Share of pairs with different strings for each of five fields. A pair can contribute to multiple bars.</desc>',
             '<rect width="1120" height="366" rx="14" fill="#f5f7f9"/>',
             '<g font-family="DejaVu Sans, Arial, sans-serif" fill="#163044">',
             '<text x="30" y="40" font-size="23" font-weight="bold">Which fields differ within a pair?</text>']
    for i, label in enumerate(fields.values()):
        parts.append(f'<text x="30" y="{119+44*i}" font-size="17">{label}</text>')
    for name, x, color in zip(names, (275, 694), ("#007768", "#305b96")):
        release = audit[name]
        total, counts = release["pairs"], release["different_fields"]
        if not total or sum(counts.values()) != total or counts["0"]:
            raise ValueError(f"Review pair-count table for {name}")
        parts.append(f'<text x="{x}" y="78" font-size="18" font-weight="bold" fill="{color}">{escape(name)} · {total:,} pairs</text>')
        for i, key in enumerate(fields):
            n = release["field_counts"][key]
            if n != sum(v for k, v in release["patterns"].items() if key in k.split(" + ")):
                raise ValueError(f"Inconsistent counts for {name}, {key}")
            y = 104 + 44*i
            parts += [f'<rect x="{x}" y="{y}" width="254" height="18" rx="3" fill="#dde5eb"/>',
                      f'<rect x="{x}" y="{y}" width="{254*n/total:.2f}" height="18" rx="3" fill="{color}"/>',
                      f'<text x="{x+268}" y="{y+15}" font-size="16">{n:,} ({n/total:.1%})</text>']
    parts += ['<text x="30" y="339" font-size="15" fill="#465f71">Each bar shows the share of pairs with a changed string. Several fields can change in the same pair.</text>',
              '</g>', '</svg>']
    return "\n".join(parts) + "\n"
