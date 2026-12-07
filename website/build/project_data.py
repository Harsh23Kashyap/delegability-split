"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")

# Factor rows come from claims C8 and C9, whose display_values list, per factor:
# personal ours, personal paper, expert ours, expert paper.
FACTORS = [
    ("t_machine_ability", "Machine ability", "C8", 0),
    ("t_values", "Value alignment", "C8", 4),
    ("s_social_skills", "Social skills", "C9", 0),
    ("s_creativity", "Creativity", "C9", 4),
]


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def factors(claims, table2):
    out = []
    for key, name, cid, at in FACTORS:
        v = claims[cid]["display_values"][at:at + 4]
        row = {"key": key, "name": name, "claim": cid,
               "personal": {"ours": v[0], "paper": v[1]}, "expert": {"ours": v[2], "paper": v[3]}}
        for survey in ("personal", "expert"):
            measured = f"{table2[survey][key]['r']:.3f}"
            assert measured == row[survey]["ours"], f"{key} {survey}: claims say {row[survey]['ours']}, eval.json gives {measured}"
        out.append(row)
    return out


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    by_id = {c["id"]: c for c in claims}
    ev = json.load(open(os.path.join(PKG, "results", "eval", "eval.json")))
    data = {"schema": 1, "package_version": "1.0.0",
            "claims": [{k: c[k] for k in ("id", "text", "display_values", "label", "evidence")} for c in claims],
            "factors": factors(by_id, ev["table2"]),
            "verdict": ev["verdict"]}
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
