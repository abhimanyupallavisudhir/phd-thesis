#!/usr/bin/env python3
"""Parallel versions of `humanize.py send` and `pangram-single`, and a second
rewriting engine (Slashy's Prose) for comparison with StealthGPT.

    python3 tools/humanize_parallel.py send  [--engine stealth|prose] [--workers 8] [--ids 1,2,3]
    python3 tools/humanize_parallel.py score [FIELD] [--workers 6] [--ids 1,2,3]

`send` rewrites one paragraph per request, sending LaTeX only as [[Xn]]
placeholders (humanize.protect), and stores the result in the unit:
StealthGPT in `humanized` (as `humanize.py send` does), Prose in `prose`.
Only units that lack that field are sent, unless --ids is given.
A rewrite that loses or duplicates a placeholder is stored as `<field>_error`
with the raw reply in `<field>_raw`, and is not used.

`score` runs Pangram on one paragraph per request for FIELD (default `final`)
and stores the highest window score in `pangram_single[FIELD]`.

Keys: STEALTHGPT_API_KEY, SLASHY_API_KEY, PANGRAM_API_KEY(_ABHIMANYU).
Do not run two of these at once, or `humanize.py` alongside: each rewrites
the whole of tools/humanize/units.json after every unit.
"""
import json
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import humanize as h  # noqa: E402

PROSE_URL = "https://api.slashy.com/v1/chat/completions"
PROSE_INSTRUCTIONS = (
    "Rewrite the following paragraph from a PhD thesis in computer science and economics "
    "so that it reads as if a careful human academic wrote it. Keep every claim, number, "
    "qualifier, hypothesis and technical term exactly as it is; do not add, drop or "
    "soften anything. Keep the academic register: no first person singular, no "
    "questions, no exclamations. Placeholders such as [[X3]] stand for mathematics or "
    "citations: copy each one exactly once, in the position where it plays the same "
    "role. Return only the rewritten paragraph.\n\n"
)


def prose(prompt):
    body = {"model": "prose", "messages": [{"role": "user", "content": PROSE_INSTRUCTIONS + prompt}]}
    req = urllib.request.Request(
        PROSE_URL, data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + os.environ["SLASHY_API_KEY"],
                 "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=600))
            return {"result": r["choices"][0]["message"]["content"],
                    "finish_reason": r["choices"][0].get("finish_reason"), "usage": r.get("usage")}
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise RuntimeError(f"Prose HTTP {e.code}: {e.read()[:300]!r}")
    raise RuntimeError("Prose failed")


ENGINES = {
    "stealth": ("humanized", lambda p: h.stealth(p, "super")),
    "prose": ("prose", prose),
}


def _arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def _ids():
    v = _arg("--ids")
    return None if v is None else {int(i) for i in v.split(",")}


def send():
    engine = _arg("--engine", "stealth")
    field, call = ENGINES[engine]
    ids = _ids()
    units = json.loads(h.UNITS.read_text())
    todo = [u for u in units if (u["id"] in ids if ids is not None else not u.get(field))]
    lock, done = threading.Lock(), [0]

    def work(u):
        p, spans = h.protect(u["original"])
        try:
            r = call(p)
        except Exception as e:  # noqa: BLE001
            with lock:
                u[field + "_error"] = f"request failed: {e}"
                h.UNITS.write_text(json.dumps(units, indent=1, ensure_ascii=False))
            print(f"unit {u['id']}: request failed: {e}", flush=True)
            return
        out, err = h.unprotect(r["result"], spans)
        with lock:
            if err:
                u[field + "_error"], u[field + "_raw"] = err, r["result"]
            else:
                u.pop(field + "_error", None)
                u.pop(field + "_raw", None)
                u[field] = out
                u[field + "_engine"] = engine
            done[0] += 1
            h.UNITS.write_text(json.dumps(units, indent=1, ensure_ascii=False))
            extra = f"left {r.get('remainingCredits')}" if engine == "stealth" else f"finish {r.get('finish_reason')}"
            print(f"{done[0]}/{len(todo)} unit {u['id']} {'ERR ' + str(err) if err else 'ok'} {extra}", flush=True)

    with ThreadPoolExecutor(int(_arg("--workers", "8"))) as ex:
        list(ex.map(work, todo))
    print("errors:", [u["id"] for u in units if u.get(field + "_error")], flush=True)


def score():
    rest = [a for a in sys.argv[2:] if not a.startswith("--")]
    field = rest[0] if rest and not rest[0].isdigit() else "final"
    ids = _ids()
    units = json.loads(h.UNITS.read_text())
    todo = [u for u in units if u.get(field) and (
        u["id"] in ids if ids is not None else field not in u.get("pangram_single", {}))]
    lock, flagged = threading.Lock(), []

    def work(u):
        try:
            r = h.pangram_call(h.plain(u[field]))
        except Exception as e:  # noqa: BLE001
            print(f"unit {u['id']}: Pangram failed: {e}", flush=True)
            return
        s = max((w["ai_assistance_score"] for w in r.get("windows", [])), default=r.get("fraction_ai"))
        with lock:
            ps = u.setdefault("pangram_single", {})
            ps[field] = s
            ps[field + "_detail"] = {k: r.get(k) for k in (
                "fraction_ai", "fraction_ai_assisted", "fraction_human", "prediction_short")}
            if (s or 0) >= 0.5:
                flagged.append(u["id"])
            h.UNITS.write_text(json.dumps(units, indent=1, ensure_ascii=False))
            print(f"unit {u['id']}: {r.get('prediction_short')} {s:.3g}", flush=True)

    print(len(todo), "to score", flush=True)
    with ThreadPoolExecutor(int(_arg("--workers", "6"))) as ex:
        list(ex.map(work, todo))
    print(f"{field}: flagged (some window >= 0.5): {sorted(flagged)}", flush=True)


if __name__ == "__main__":
    {"send": send, "score": score}[sys.argv[1]]()
