# BH + Graveyard implementation — detailed explanation (owner request Dec-29)

## GRAVEYARD (tools/graveyard_check.py + 02_RESEARCH/hypothesis-graveyard.json)

**Data structure:** 30 entries, each with: id, status, hypothesis text, keyword fingerprint list, evidence string, failure_mode, surviving_variant (nullable).

**Mechanism:** when a new hypothesis is proposed, `check(text)` runs:
1. Tokenize the proposal: lowercase alphanumeric tokens, crudely stemmed (strip ing/ed/es/s suffixes).
2. For each graveyard entry, build the token set of its keyword fingerprint.
3. Compute overlap = |intersection| / |keywords|.
4. Flag if overlap >= 0.3 OR >= 2 keyword hits.

**What a flag means:** the new proposal is lexically similar to a killed hypothesis. It doesn't auto-block — it forces explicit confrontation: either the proposal is the same dead idea in new words (reject) or it differs in a specified dimension (document EXACTLY which dimension and why that dimension was untested in the original failure).

**Honest limitations:** (a) keyword overlap is lexical not semantic — paraphrases can evade it, and false positives possible; (b) I run it manually at registration time — it's a discipline gate not a hard autoblock; (c) 30 entries is thin coverage of hypothesis space. It catches exact-resurrection attempts, not clever variants. This is acknowledged in the design: the graveyard is a tripwire not a wall.

## MULTIPLE TESTING (tools/multiple_testing.py)

**Mechanism:** Benjamini-Hochberg FDR control at q=0.10:
1. Input: batch of tests each with t-statistic and n.
2. Convert to p-values via two-sided Student-t survival function (scipy).
3. Sort ascending by p. For rank i of m tests: critical threshold = q*i/m.
4. bh_adjusted_p computed monotone-backwards (step-up procedure).
5. A test passes if its raw p <= its rank's critical value.

**What it means operationally:** if I run 18 funding-family tests, BH tells me how many passes remain after paying the multiple-comparison tax. Current status: 0/18 pass strict BH q10 — meaning the entire funding-edge family could be noise. That's why funding is probe-only now.

**Honest limitations:** (a) BH controls false discovery RATE not probability — some false positives still expected; (b) the t-stat inputs depend on overlapping-window corrections done upstream — if those are wrong, BH output is wrong (garbage in); (c) tests are only as independent as the sampling design — non-overlapping episode requirement is enforced separately; (d) BH assumes the test batch is pre-specified — if I cherry-pick which tests to include post-hoc, the control breaks. Current practice: batches defined by family upfront (funding family was one batch).

## How they interact
Graveyard prevents RE-testing dead ideas (reduces effective m). BH corrects within live batches. Together they shrink but don't eliminate the overfitting surface. The third layer is forward-only registration (hypotheses frozen before outcomes) and the fourth is the weekly quota (max 2 new hypotheses/week) added today.

## n=30 clarification (owner correction)
n=30 = minimum examination threshold: below it, validation may not even be DISCUSSED. Crossing 30 is not proof — proof additionally needs forward-only data + control + BH + regime breakdown. There is no automatic proof at any sample size.
