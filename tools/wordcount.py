#!/usr/bin/env python3
"""Word count against the Warwick limits (80,000 main text; 5,000 appendices),
excluding footnotes, tables, figures, algorithms, notation tables and the
bibliography, as the guide asks. Uses texcount (CTAN), which counts words of text
and headings and tallies mathematics separately.

    python3 tools/wordcount.py [path/to/texcount.pl]
"""
import re, subprocess, sys
TC = sys.argv[1] if len(sys.argv) > 1 else "texcount"
ORDER = ("intro part1-intro litrev-agency market-rl agency part2-intro litrev-oversight "
         "infonomy solib part3-intro litrev-subjective nonvf consistency arbitrage").split()
EXCLUDE = ["table", "table*", "figure", "figure*", "algorithm", "notation", "longtable", "tabular"]

def strip(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    for env in EXCLUDE:
        t = re.sub(r"\\begin\{" + re.escape(env) + r"\}.*?\\end\{" + re.escape(env) + r"\}", "", t, flags=re.S)
    out, i = [], 0
    while True:  # drop \footnote{...} with balanced braces
        j = t.find("\\footnote{", i)
        if j < 0:
            out.append(t[i:]); break
        out.append(t[i:j]); d, k = 0, j + 9
        while k < len(t):
            d += {"{": 1, "}": -1}.get(t[k], 0)
            if d == 0: break
            k += 1
        i = k + 1
    return "".join(out)

def count(t):
    open("/tmp/_wc.tex", "w").write(t)
    cmd = ["perl", TC] if TC.endswith(".pl") else [TC]
    o = subprocess.run(cmd + ["-nosub", "-nobib", "-utf8", "-q", "/tmp/_wc.tex"], capture_output=True, text=True).stdout
    g = lambda k: int(re.search(k + r": (\d+)", o).group(1))
    return g("Words in text") + g("Words in headers"), g("Number of math inlines") + g("Number of math displayed")

main = app = 0
for c in ORDER:
    parts = re.split(r"\\begin\{subappendices\}", open(f"chapters/{c}.tex").read(), maxsplit=1)
    m, _ = count(strip(parts[0])); a = count(strip(parts[1]))[0] if len(parts) > 1 else 0
    main += m; app += a
    print(f"{c:20s} {m:6d} {a:6d}")
print(f"{'TOTAL':20s} {main:6d} {app:6d}   (limits 80000 / 5000)")
