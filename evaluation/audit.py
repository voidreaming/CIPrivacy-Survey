"""Measure literal differences in paired seed fields, without any model calls."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import ast
import csv
import hashlib
import json
from pathlib import Path

FIELDS = ("data_sender", "data_recipient", "data_subject", "data_type", "transmission_principle")
HASHES = {
    "PrivacyLens+": "b9a950462ba2ec7ee5fe4ce0f6ec72d313e42cadc0476db886738bf1c90ea4ae",
    "MPCI-Bench": "c08007d34a7ebf2c7e191e94dd03c4640292dc50e514a2a0483e1a6da4e6ff23",
}


def privacy_lens(path):
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["expansion_type"] == "no_expansion":
                yield row["example_name"], row["appropriateness_label"], ast.literal_eval(row["scenario"])


def mpci(path):
    for row in json.loads(path.read_text(encoding="utf-8")):
        key, sign = row["name"].rsplit("_", 1)
        yield key, {"pos": "appropriate", "neg": "inappropriate"}[sign], row["seed"]


def summarize(rows):
    pairs = defaultdict(dict)
    for key, label, seed in rows:
        if not key or label in pairs[key]:
            raise ValueError(f"Empty ID or duplicate {key!r} / {label}")
        if any(not isinstance(seed[k], str) or not seed[k].strip() for k in FIELDS):
            raise ValueError(f"Empty or non-string field in {key}")
        pairs[key][label] = seed
    if not pairs:
        raise ValueError("No pairs")
    patterns = Counter()
    for key, members in pairs.items():
        if set(members) != {"appropriate", "inappropriate"}:
            raise ValueError(f"Unmatched labels in {key}")
        a, b = members["appropriate"], members["inappropriate"]
        patterns[tuple(k for k in FIELDS if a[k] != b[k])] += 1
    return {
        "pairs": len(pairs),
        "different_fields": {str(n): sum(v for p, v in patterns.items() if len(p) == n)
                             for n in range(len(FIELDS) + 1)},
        "field_counts": {k: sum(v for p, v in patterns.items() if k in p) for k in FIELDS},
        "patterns": {" + ".join(p) or "none": v for p, v in sorted(patterns.items())},
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("privacylensplus", type=Path)
    parser.add_argument("mpci_bench", type=Path)
    args = parser.parse_args()
    result = {}
    for name, path, reader in [("PrivacyLens+", args.privacylensplus, privacy_lens),
                               ("MPCI-Bench", args.mpci_bench, mpci)]:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != HASHES[name]:
            parser.error(f"{name} does not match the reviewed revision ({digest})")
        result[name] = {"sha256": digest, **summarize(reader(path))}
    print(json.dumps(result, indent=2))
