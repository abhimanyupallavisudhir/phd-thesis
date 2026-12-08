# Economic Theory for AI Alignment — PhD thesis

University of Warwick, Department of Computer Science. Author: Abhimanyu Pallavi Sudhir.

## Building

```bash
latexmk -pdf main.tex     # produces main.pdf (settings in ./latexmkrc)
```

`main.pdf` is committed so the current thesis can be read without building it. Rebuild and commit it together with any source change, so it never lags behind the sources.

After editing any `bib/<chapter>.bib`, regenerate the merged bibliography:

```bash
python3 tools/merge_bibs.py   # writes bib/thesis.bib (deduped by key, first wins)
```

## Structure

| Chapter file | Source | 
|---|---|
| `chapters/intro.tex` | y2 report intro, `alignment_summary.org`, `ways_to_think_alignment.org`, marketic-agents intro |
| Part I: Economic theory of agency | |
| `chapters/market-rl.tex` | "Market-based architectures in RL and beyond": the author's Blue Sky paper (unmarked) with the extended theory and experiments of marketic-agents-paper and -code, including the general-RL (entity-factored) results; rewritten for a general reader in Dec 2026 and draft-marked |
| `chapters/agency.tex` | marketgrad-theory articles ("Price recursion…", "Bregman divergences…"; incl. the alignment lemma from the research notes) + marketgrad library; plus the note "Why price recursion? A Dutch book for reward" as `agency:sec:dutchbook` (draft-marked; checks in marketgrad-theory `verify/price_recursion_is_coherent.py`) |
| Part II: Information asymmetry and scalable oversight | |
| `chapters/infonomy.tex` | "Extrapolating Volition with Recursive Information Markets" (infonomy-paper), revised Dec 2026 (marginal value mechanism, cost of defense, fee shifting, named price, limited reading, markets, experiments); draft-marked except the author's own introduction paragraphs and implementation text. The workshop version's optimality theorem is false and is not reproduced; `infonomy:sec:earlier` (an appendix) explains this and the other changes |
| `chapters/solib.tex` | First half: "A Benchmark for Scalable Oversight Mechanisms" (solib-paper). Second half (draft-marked): so-arena `docs/theory.md`, the library, and the working paper `docs/paper/main.tex` on conceptual reasoning (figures in `figs/solib/eic/`). The "Empirical incentive compatibility" framing at the start of that section is the author's own text and is not draft-marked |
| Part III: Eliciting beliefs on subjective questions | |
| `chapters/nonvf.tex` | The revised paper "Scoring agents for what is neither verifiable nor falsifiable" (nonvf-paper-succint), with the Garrabrant appendix of the long arXiv version. The long version's program market is not reproduced: its convergence claim cannot hold for a computable market, which `nonvf:sec:earlier` explains |
| `chapters/consistency.tex` | "Consistency Checks for Language Model Forecasters" (ICLR 2025), restructured: checks table + arbitrage/frequentist metric theory promoted from appendix into the main narrative |
| `chapters/arbitrage.tex` | New (unpublished), all draft-marked: marketgrad-theory "Markets are arbitrageurs" and "Trade is arbitrage" + lvpm `notes/latent-meaning.md`, including its sections on natural latents and on why to have a latent at all (numbers reproduced by those repos' scripts) |

`chapters/part{1,2,3}-intro.tex` are part-opening texts (no chapter heading). Each part then has a literature review, `chapters/litrev-{agency,oversight,subjective}.tex`, merged from the papers' related-work sections; `litrev/<paper>.tex` keeps verbatim copies of those sections for reference (not compiled).

Each chapter opens with a draft-marked "bridge" introduction, followed by the paper's own introduction trimmed to its contributions (passages duplicated by the thesis or part introductions are commented out, marked `[dup of ...]`), and ends its introduction with a `notation` table (`\notn{symbol}{meaning}`, defined in `preamble/thesis.tex`).

## Conventions

See `CONVENTIONS.md`. Key points:

- **All newly composed "glue" text is marked** with `\draft{...}` or `\begin{draftblock}...\end{draftblock}` — with `\draftfinalfalse` in `preamble/thesis.tex` it renders dark red with a `[draft]` margin tag. The submission build has `\draftfinaltrue`: draft text is typeset as normal text and the per-chapter `\chaptersource{}` notes are not printed (the provenance of each chapter is in the Declaration). The markers stay in the source because they define what `tools/humanize.py` treats as AI-written.
- Text lifted from the papers/reports is *not* marked.
- Research questions and contributions in the introduction use the `researchquestion` / `contribution` environments (preamble/thesis.tex): RQs are numbered RQ1, RQ2, …; a `contribution` box takes the number of the preceding RQ. Label RQs with `\label{rq:...}` and refer with `\cref`.
- Citations: always `\citep` (parenthetical) or `\citet` (textual); never bare `\cite`. New references that were previously `\href` links live in `bib/intro.bib`.
- Chapter-local macros live in `macros/<chapter>.tex`, loaded inside a group by `\thesischapter` so chapters can override shared macros (e.g. `\bools`, `\Prob`). They are also pre-loaded (tolerantly, last-wins) for the ToC/LoF/LoT pass — so any macro used in a caption or section heading must live in the macros file, not inline in the chapter, and the macro files must be safe to load twice (guard `\newcounter` etc.).

## Humanizing AI-written text (StealthGPT)

AI-written text is exactly the draft-marked text. `tools/humanize.py` rewrites it with StealthGPT, paragraph by paragraph, sending LaTeX only as opaque placeholders (`[[X3]]`) because StealthGPT edits text inside its own "preserved" spans. Every rewrite was then checked against its original for meaning; `tools/humanize/units.json` records original, StealthGPT output and the meaning-corrected `final` for each unit, and `tools/humanize/review.md` shows them side by side.

```
python3 tools/humanize.py extract      # collect draft paragraphs (>= 25 prose words) not yet done
python3 tools/humanize.py send         # StealthGPT (STEALTHGPT_API_KEY)
python3 tools/humanize.py review       # side-by-side review.md; correct "final" in units.json
python3 tools/humanize.py apply        # write finals into the .tex files (only units that have a checked "final")
python3 tools/humanize.py pangram final  # AI-detection check, one request per chapter (PANGRAM_API_KEY_ABHIMANYU, else PANGRAM_API_KEY)
python3 tools/humanize.py pangram-single # the same, one paragraph per request; this is the check every paragraph must pass
```

`tools/humanize_parallel.py` runs `send` (StealthGPT, or Slashy's Prose with `--engine prose`, which stores its rewrite in the field `prose`) and Pangram scoring in parallel, one paragraph per request.

`tools/humanize_correct.py` is for correcting rewrites against their originals: `prep` maps each rewrite onto its original's placeholders, `show` prints them side by side, and `set FILE.py` writes finals written as placeholder text and checks them.

To change a paragraph that has already been applied (a typo, a wide equation, removing a phrase), use `tools/humanize_edit.py`, which edits the `.tex` file and `units.json` together; it also has the loop for reworking paragraphs that Pangram flags. An edit made only in the `.tex` file makes the paragraph look new, and `extract` renumbers unit ids on every run.

New or edited draft text must go through the same loop: `extract` keeps results for unchanged paragraphs, including those whose humanized text has already been applied. Two things to know about StealthGPT:

- Sent in a batch, it sometimes blends the content of neighbouring paragraphs. If a rewrite looks garbled, clear that unit's `humanized` field and send again with `HUMANIZE_BATCH_WORDS=1`, which sends one paragraph per request.
- Send one paragraph per request (`HUMANIZE_BATCH_WORDS=1`) when in doubt; it is slower but each rewrite stays within its own paragraph.
- It leaves many sentences untouched and invents content in others. Every rewrite has to be read against its original; the correction goes in `final`, and `note` records what was wrong.

## Submission (Warwick "Guide to examinations for higher degrees by research")

The PDF is built in submission form (November 2026). Checked against the guide:

- title page wording and order; contents, lists of figures and tables, acknowledgements, declaration, abstract, abbreviations, in that order, all listed in the contents;
- abstract at most 300 words on one page (296); main text about 70,000 words excluding appendices, footnotes, tables and bibliography (limit 80,000); appendices (limit 5,000). Count with `python3 tools/wordcount.py PATH/TO/texcount.pl` (texcount from CTAN; excludes tables, figures, algorithms, footnotes and comments). Dec 2026: 79,522 main and 4,930 appendix words, so the margins are thin;
- 1.5 line spacing, A4, 40 mm binding margin, page numbers at least 1.5 cm into the page, all fonts embedded.

After any change, rebuild and look at the log for `Overfull \hbox` larger than about 20pt (text in the margin).

## Known TODOs (grep for `%% TODO`)

- Acknowledgements should be read once more by the author before submission.
- Pangram check (7 Dec 2026): all 449 humanized paragraphs score as human when checked one paragraph at a time (highest score 0.02; scores in `tools/humanize/units.json`, field `pangram_single`). Re-check any paragraph whose wording changes.
