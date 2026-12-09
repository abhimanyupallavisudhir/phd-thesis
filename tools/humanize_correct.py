#!/usr/bin/env python3
"""Correct StealthGPT rewrites against their originals, in placeholder form.

    python3 tools/humanize_correct.py prep [FILE ...]   # units with a rewrite but no final
    python3 tools/humanize_correct.py show A B          # print units A..B of the prepared list
    python3 tools/humanize_correct.py set MODULE.py     # write finals from MODULE.F

`prep` maps each rewrite back into the numbering of its original's placeholders
[[X0]], [[X1]], ..., so a correction is written in prose without retyping LaTeX.
`show` prints, for each unit, its placeholders, the original (O) and the rewrite (H).
`set` loads a Python file defining F = {unit_id: (text_with_placeholders, note)},
checks that every placeholder of the original appears exactly once, warns about first
or second person, dashes used as punctuation, and finals that are nearly the original
(fine for formal statements, which must stay exact; Pangram flags restored prose),
and writes `final`, `note` and `verdict` into tools/humanize/units.json.
Then run `humanize.py apply` and `humanize_parallel.py score final`.
"""
import difflib
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import humanize as h  # noqa: E402

PREP = h.STATE / "correct_prep.json"


def norm(s):
    return re.sub(r"\\[cC]ref", r"\\cref", s).replace("~", " ").strip()


def prep(files):
    units = json.loads(h.UNITS.read_text())
    out, failed = {}, []
    for u in units:
        if not u.get("humanized") or u.get("final") or (files and u["file"] not in files):
            continue
        O, sp = h.protect(u["original"])
        Hp, sph = h.protect(u["humanized"])
        used, m, ok = set(), {}, True
        for j, s in enumerate(sph):
            c = [i for i, t in enumerate(sp) if i not in used and norm(t) == norm(s)]
            if not c:
                ok = False
                break
            m[j] = c[0]
            used.add(c[0])
        if ok and len(used) == len(sp):
            H = re.sub(r"\[\[X(\d+)\]\]", lambda mm: f"[[Y{m[int(mm.group(1))]}]]", Hp).replace("[[Y", "[[X")
        else:
            H = u["humanized"]
            failed.append(u["id"])
        out[str(u["id"])] = {"O": O, "H": H, "spans": sp, "file": u["file"]}
    PREP.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(len(out), "units prepared; rewrite shown as LaTeX (mapping failed) for:", failed)


def show(a, b):
    d = json.loads(PREP.read_text())
    for i in sorted(d, key=int)[a:b]:
        x = d[i]
        sp = {f"X{k}": (s if len(s) < 50 else s[:47] + "...") for k, s in enumerate(x["spans"])}
        print(f"=== {i} {x['file']}\nSPANS {json.dumps(sp, ensure_ascii=False)}\nO: {x['O']}\nH: {x['H']}\n")


def set_finals(path):
    spec = importlib.util.spec_from_file_location("finals", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    d = json.loads(PREP.read_text())
    units = json.loads(h.UNITS.read_text())
    by = {u["id"]: u for u in units}
    bad = 0
    for i, (t, note) in mod.F.items():
        x = d[str(i)]
        out, err = h.unprotect(t, x["spans"])
        if err:
            print(i, "placeholder error", err)
            bad += 1
            continue
        plain = re.sub(r"\[\[X\d+\]\]", "", t)
        if re.search(r"\bI\b(?!\()|\bI'm\b|\bmy\b|\byou\b|\byour\b", plain):
            print(i, "first or second person?")
        if "—" in t or " - " in t:
            print(i, "dash used as punctuation")
        r = difflib.SequenceMatcher(None, x["O"].split(), t.split()).ratio()
        if r > 0.93:
            print(i, f"nearly the original ({r:.2f})")
        u = by[i]
        u["final"], u["note"] = out, note
        u["verdict"] = "corrected from the StealthGPT rewrite against the original"
    h.UNITS.write_text(json.dumps(units, indent=1, ensure_ascii=False))
    print("written", len(mod.F) - bad, "errors", bad)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prep":
        prep(sys.argv[2:])
    elif cmd == "show":
        show(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "set":
        set_finals(sys.argv[2])
