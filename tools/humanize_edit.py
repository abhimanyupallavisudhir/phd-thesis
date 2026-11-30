#!/usr/bin/env python3
"""Helpers for changing text that has already been humanized and applied.

`tools/humanize.py` matches a unit to the .tex file by exact text, so an edit made
only in the .tex file makes the paragraph look new to `extract` (and loses its
record). Use these instead; they keep the file and `tools/humanize/units.json` in step.

    from humanize_edit import edit, run

    edit("chapters/x.tex", old, new)
        Replace a substring (prose, a display, a comment) in the file and in the
        `final` of the unit that contains it. The unit's Pangram score is cleared;
        run `python3 tools/humanize.py pangram-single` afterwards.

    run({unit_id: text_with_placeholders, ...})
        For reworking paragraphs that Pangram flagged. Each text uses the [[Xn]]
        placeholders of the unit's original (see humanize.protect). Every candidate is
        scored on Pangram; one that passes (< 0.5) is written to the file and to
        units.json, one that fails is left alone and its flagged windows are printed.

What passes: StealthGPT's own wording, repaired as little as needed. Sentences
written from scratch are flagged about as often as the originals. For a single
flagged sentence, send only that sentence through `humanize.stealth` a few times
and score each variant.
"""
import json
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import humanize as h  # noqa: E402


def _units():
    return json.loads(h.UNITS.read_text())


def _save(units):
    h.UNITS.write_text(json.dumps(units, indent=1, ensure_ascii=False))


def edit(file, old, new):
    p = h.ROOT / file
    s = p.read_text()
    assert s.count(old) == 1, (file, old[:60], s.count(old))
    units, hit = _units(), []
    for u in units:
        if u["file"] == file and u.get("final") and old in u["final"]:
            keep = h.plain(u["final"])
            u["final"] = u["final"].replace(old, new)
            u.setdefault("edits", []).append({"old": old, "new": new})
            if h.plain(u["final"]) != keep:  # the prose a detector sees has changed
                u.get("pangram_single", {}).pop("final", None)
                u.get("pangram_single", {}).pop("final_detail", None)
            hit.append(u["id"])
    p.write_text(s.replace(old, new))
    _save(units)
    print(file, "edited; units touched:", hit)
    return hit


def latex(uid, text):
    u = next(x for x in _units() if x["id"] == uid)
    out, err = h.unprotect(text, h.protect(u["original"])[1])
    assert not err, (uid, err)
    return out


def score(uid, text):
    r = h.pangram_call(h.plain(latex(uid, text)))
    wins = [(round(w["ai_assistance_score"], 3), w["text"][:60]) for w in r.get("windows", [])]
    sc = max((w["ai_assistance_score"] for w in r.get("windows", [])), default=r.get("fraction_ai"))
    return sc, wins, r


def commit(uid, text, sc, r):
    units = _units()
    u = next(x for x in units if x["id"] == uid)
    new = latex(uid, text)
    p = h.ROOT / u["file"]
    s = p.read_text()
    assert s.count(u["final"]) == 1, (uid, "current final is not in the file exactly once")
    p.write_text(s.replace(u["final"], new))
    u.setdefault("final_prev", []).append(u["final"])
    u["final"] = new
    ps = u.setdefault("pangram_single", {})
    if "final" in ps:
        ps.setdefault("history", []).append(ps["final"])
    ps["final"] = sc
    ps["final_detail"] = {k: r.get(k) for k in ("fraction_ai", "fraction_ai_assisted", "fraction_human", "prediction_short")}
    _save(units)


def run(cands, workers=6):
    lock, res = threading.Lock(), {}

    def work(item):
        uid, text = item
        sc, wins, r = score(uid, text)
        with lock:
            res[uid] = sc
            if (sc or 0) < 0.5:
                commit(uid, text, sc, r)
                print(uid, f"{sc:.3g}", "passed, written", flush=True)
            else:
                print(uid, f"{sc:.3g}", "flagged:", [w for w in wins if w[0] >= 0.5], flush=True)

    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(work, cands.items()))
    return res
