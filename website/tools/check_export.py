"""Check a factor-comparison export from the site against the built data.json and claims.json.

Usage, from the package folder: python3 website/tools/check_export.py <export.json>
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.abspath(os.path.join(HERE, "..", ".."))


def check(path):
    exp = json.load(open(path))
    data_path = os.path.join(PKG, "website", "dist", "data.json")
    if not os.path.exists(data_path):
        data_path = os.path.join(PKG, "website", "public", "data.json")
    data = json.load(open(data_path))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for key in ("schema", "package_version", "data_sha256", "claim_ids", "exported_at", "kind", "survey", "factors"):
        if key not in exp:
            problems.append(f"missing {key}")
    if problems:
        return problems
    if exp["kind"] != "factor-comparison":
        problems.append(f"unknown kind {exp['kind']}")
    if exp["data_sha256"] != data["data_sha256"] or exp["package_version"] != data["package_version"]:
        problems.append("provenance does not match the built data.json")
    if exp["survey"] not in ("personal", "expert", "both"):
        problems.append(f"unknown survey {exp['survey']}")
    known = {f["key"]: f for f in data["factors"]}
    if not 1 <= len(exp["factors"]) <= 2:
        problems.append("an export holds one or two factors")
    surveys = ["personal", "expert"] if exp["survey"] == "both" else [exp["survey"]]
    for f in exp["factors"]:
        src = known.get(f.get("key"))
        if not src:
            problems.append(f"unknown factor {f.get('key')}")
            continue
        if f.get("claim") not in exp["claim_ids"] or f.get("claim") not in claims:
            problems.append(f"{f['key']}: claim {f.get('claim')} not listed or not in claims.json")
        for s in surveys:
            for side in ("ours", "paper"):
                value = f.get(s, {}).get(side)
                if value != src[s][side]:
                    problems.append(f"{f['key']} {s} {side}: {value} differs from data.json {src[s][side]}")
                elif value not in claims[src["claim"]]["display_values"]:
                    problems.append(f"{f['key']} {s} {side}: {value} not a display value of {src['claim']}")
    return problems


if __name__ == "__main__":
    problems = check(sys.argv[1])
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)
