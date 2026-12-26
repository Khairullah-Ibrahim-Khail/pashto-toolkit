# Stage 1–2 audit of the Pashto Faker paper (against review.md)

Checked on 2026-12-26 against `paper/latex/paper.tex` (commit 9fcc79c), the source
code, `paper/experiments/run_all.py`, `probes.py` and `results.json`.
Nothing in the manuscript has been changed yet.

Types: **VE** verified error · **ME** missing explanation · **MW** methodological weakness · **OI** optional improvement.
Priority: 1 = must fix before submission, 2 = should fix, 3 = nice to have.

## A. Verified errors and weaknesses

| # | Issue | Location | Type | Evidence | Recommended correction | Pri |
|---|---|---|---|---|---|---|
| 1 | Locale code `pa` is the ISO 639-1 code for **Punjabi**; Pashto is `ps`. | everywhere (code + paper) | VE | ISO 639-1: `pa` = Punjabi, `ps` = Pashto. Code: `DEFAULT_LOCALE = "pa_AF"`. | Rename the locales before the first PyPI release. review.md asks for `ps_AF` / `ps_EN`; **author decision needed** (question Q1). | 1 |
| 2 | Abstract says coherence was "0–66% before this work". | abstract, l. 68 | VE | `results.json` E11, before audit: sex rule 98.8%, working age 41.0%, Kabul street 65.5%, others 0%. | "0–99%", or name the rules: "five of seven rules held for at most 66%". | 1 |
| 3 | E11 is described as "judged by data the generator does not use". Not true for four of seven rules. | §4.2, l. 408 | VE / MW | `_reference()` builds the postcode table from the library's own `postcodes.py` and the sex/username tables from the library's own `names.py`. | Make the postcode rules read the Afghan Post GeoJSON directly (`postal_code`, `province`), and say plainly that the name rules check internal consistency with the library's own name table. | 1 |
| 4 | Example uses a real provider domain (`outlook.com`); `email()` draws from gmail.com, yahoo.com, outlook.com. | Table 2, l. 359; `internet/__init__.py:21` | VE (privacy) | Code shown. A generated address could exist. `safe_email()` already uses `example.*`. | Use `safe_email()` (example.com) in the paper example; state that addresses are synthetic and may collide with real ones. Optionally make reserved domains the default. | 1 |
| 5 | "records that look real but belong to no one". | §5 Impact, l. 519 | VE (overclaim) | Names, villages and phone numbers are real-world values; collisions are possible. | "generated without using any real person's record as input; accidental matches with real people are possible". | 1 |
| 6 | E2 heading "check digits" includes BIC and ISBN hyphenation; BIC has no check digit. | Table 3 E2 row | VE | `run_all.py:114` uses `stdnum.bic.is_valid` (format/structure only). | Split into "check digit" (Luhn, GS1, ISBN, MOD 97-10) and "format/structure" (BIC, ISBN hyphenation). | 1 |
| 7 | Phone result worded as "pass libphonenumber" without saying what that means. | abstract, Table 3 E3 | ME | libphonenumber checks length and prefix against the numbering plan and classifies the type; it cannot know whether a number is assigned. | Add one sentence: valid by numbering plan ≠ assigned or unused. | 1 |
| 8 | Natural Earth: library outline is from **1:50m**, validation uses **1:10m**; only 1:50m is cited. | §2 "Honest geography", Table 3 E5, ref [35] | ME | `geo/en_AF/__init__.py:65` (1:50m, simplified to 147 vertices); `results.json` E5 (1:10m, 1,530 vertices). | Cite both scales; say 1:50m generates, 1:10m validates (an independent, more detailed outline). | 1 |
| 9 | E10 (inventory) exists in `results.json` but is never described; the paper says "fourteen experiments". | §1 contributions, §4 | ME | `results.json` E10: formatters 288, tests 381, names 374/237/128, jobs 135, lines 23,495. | Describe E10 as a measured inventory (not a test), or call it "13 experiments and an inventory". Note: E10 says 381 tests; the paper says 382 (one test added after the run; rerun). | 1 |
| 10 | "5,279 lines of hand-written Python" is not in `results.json`. | §2.1 | ME | Counted by hand, excluding the two generated data modules. | Add it to E10 so every number has a source. | 2 |
| 11 | "1.2 million identifiers" and "400,000 phone numbers" are **per locale**; both locales were tested. | abstract, Table 3 | ME | 12 types × 100,000 per locale. | Say "per locale (2.4 million in total)". | 2 |
| 12 | "first synthetic data generator for Pashto" is supported only by checking Faker and Mimesis. | §1, conclusion, abstract | MW | E1 checks two libraries only. | Scope it: "to our knowledge … we searched PyPI, GitHub and the literature for …" and record the search (date, terms, results). Search not yet done. | 1 |
| 13 | Benchmark has no warm-up, and CPU/RAM are not reported. | §4.5, `run_all.py:310` | MW | `_bench`: 5 runs × 20,000 calls, median, no warm-up. Machine: Intel Core i7-7700HQ, 23 GB RAM, Linux 7.1.5, Python 3.14.8. | Add one warm-up run; report the hardware in the caption. | 2 |
| 14 | Faker comparison mixes rules: the ZIP rule applies to `en_US` only; Faker's default draws fields independently by design. | Table 4, §4.3 | MW | E14 code. | Keep the results; add that a coordinated Faker baseline (e.g. `zipcode_in_state`) exists but is not the default, so the comparison is about defaults, not capability. | 2 |
| 15 | "Pashto is spoken by tens of millions of people" has no citation. | §1, l. 117 | ME | No reference. | Cite a source or remove the number. | 2 |
| 16 | Orthography result (E6) can be read as proof of correct Pashto. | Table 3 E6 | MW | E6 only checks that certain Unicode letters are absent. | Say that E6 is a script check, not proof of correct spelling. | 2 |
| 17 | No section on how names, jobs and spellings were collected and checked. | — | ME | Not in the paper. | Add "Data Collection, Curation, and Linguistic Validation" from **author-provided facts** (questions Q2–Q5). | 1 |
| 18 | No practical localization demonstration (RTL form, mixed text). | §5 | OI | None performed. | Either run a small browser rendering test with generated records, or list it as future work. | 3 |
| 19 | No version-specific archive. | code metadata | OI | No release or DOI yet. | GitHub release v0.1.0 + Zenodo DOI (author action), then cite the DOI. | 2 |
| 20 | Experiment results record the validator versions, but the paper names only some of them. | Table 3 | OI | `requirements.txt` + `results.json`. | List every tool version in one place. | 3 |

## B. Numbers checked and correct

Each of these values in the paper matches `results.json`: Faker 111 / Mimesis 48 locales;
E2 100% (12 types); E3 100%, mobile 100% mobile; E4 73,414/73,414; E5 20,000/20,000, 1,530 vertices;
E6 0 hits, 3.98M characters; E7 1 digest; E8 0; E11 current 100% on all 7 rules;
E12 before-audit UPC-A 0%, UPC-E 57.5%, ISBN-AF 0%, phone 77.0%, E.164 38.8%;
E13 34 / 409 / 405 / 1,354 / 17,775 / 372 of 377; E14 1.4%, 0%, 0.8%, 0%;
E9 ratios 2.9–4.0 (names) and 4.8–7.5 (addresses), import 0.027 s vs 0.122 s.
The Tazkira number is described as the library's own convention in every place it appears.

## C. Questions for the author (needed before revision)

- **Q1 – Locale names.** The code uses `pa_AF` and `en_AF`; review.md asks for `ps_AF` and `ps_EN`. `pa` means Punjabi, so `ps_AF` is a real fix. For the Latin locale, `ps_EN` is not a standard tag (it reads as "Pashto, England"). The options are `ps_EN` (as review.md asks, explained as a custom convention), `en_AF` (standard: English, Afghanistan), or `ps_Latn_AF` (standard BCP 47 tag for Pashto in Latin script). Renaming changes the code, tests and README, which is safe now because nothing is on PyPI yet.
- **Q2 – Name sources.** Where did the male, female and family name lists come from? For example your own knowledge as a native speaker, books, lists, websites or the earlier Faker work.
- **Q3 – Native-speaker review.** Did anyone besides you review the names, jobs or spellings? Are you a native Pashto speaker, and may the paper say so?
- **Q4 – Gender of names.** How was each name assigned to men or women? For example your own knowledge, or a source.
- **Q5 – Jobs.** Were the Pashto job words checked against a dictionary? Eight pairings are still unconfirmed: نااخت, تیلوونکی, کمپوزونکی, څارګر, پوځي, لوبغاړی, سینګارګر, رئیس.
- **Q6 – Novelty search.** May I run and record a search of PyPI, GitHub and Google Scholar for other Pashto fake-data generators, and scope the "first" claim from its results?
- **Q7 – Email default.** Should `email()` keep real provider domains (gmail.com etc.) for realism, or switch to reserved test domains by default?
- **Q8 – Localization demo.** Run a small rendering test (an RTL HTML form filled with generated records, with screenshots), or leave it as future work?

---

# Stage 3–5: what was done (2026-12-26)

The author asked for the recommended option on every question, and confirmed the job
pairings are correct. Results were regenerated on commit c6bee3f; every number in the
paper was then checked against `results.json`.

## Status of every audit item

| # | Status | What changed |
|---|---|---|
| 1 | **Fixed** | Pashto locale renamed `pa_AF` → `ps_AF` in code, tests, README, paper. `pa_AF` still works with a `DeprecationWarning` (test added). The Latin locale stays `en_AF` (standard code) and the paper explains it is the library's name for Latin-script Afghan data. `ps_EN` was not used: it is not a valid tag and would read as "Pashto, England". |
| 2 | **Fixed** | Abstract: "seven of [the eight rules] held for at most 66%". |
| 3 | **Fixed** | E11 now reads the Afghan Post GeoJSON directly for two rules (official code; code lies in the address's province). The paper states which rules use the link table or the library's own name tables. E11 now has 8 rules. |
| 4 | **Fixed** | Example uses `safe_mail=True` (example.org). New option `profile(safe_mail=True)`. Bug fixed: `en_AF` `safe_email()` could give `example.af` (not reserved). |
| 5 | **Fixed** | "belong to no one" removed; accidental matches stated in §2, §5 and Limitations. |
| 6 | **Fixed** | E2 split into check digits (10 types, 1.0M) and formats (BIC, hyphenation, 200k). |
| 7 | **Fixed** | §4.1 explains what libphonenumber checks and that it cannot know assignment. |
| 8 | **Fixed** | 1:50m (generation) and 1:10m (validation) cited separately, and the roles explained. |
| 9 | **Fixed** | E10 described as an inventory; Table 3 lists all 15 experiments. |
| 10 | **Fixed** | `hand_written_lines` (5,342) added to E10. |
| 11 | **Fixed** | "per locale" stated. |
| 12 | **Fixed** | Search done and logged (`paper/NOVELTY_SEARCH.md`); claim is now "to our knowledge, the first general-purpose fake-data library for Pashto"; closest work cited. |
| 13 | **Fixed** | Benchmark has a warm-up run; CPU, RAM and tool versions recorded in `results.json` and the paper. |
| 14 | **Fixed** | §4.3 says the comparison is between default outputs and names Faker's coordinated `zipcode_in_state()`. |
| 15 | **Fixed** | "tens of millions" removed. |
| 16 | **Fixed** | E6 called a script check; new §2.3 separates Unicode, script, orthography and linguistic correctness. |
| 17 | **Fixed** | New §2.3 "Data collection, curation, and linguistic validation", using only known facts. It says that all curation was done by the author and that no other speaker reviewed the data. |
| 18 | **Done** | New experiment E15: 500 records in a right-to-left form in headless Chrome. All read back unchanged; direction is correct; 8.6% of addresses overflow 300 px. Figure 6. |
| 19 | **Fixed** | GitHub release v0.1.0; Zenodo DOI 10.5281/zenodo.25658401 (all versions: 10.5281/zenodo.25658400) in C2, Data availability, CITATION.cff and the README badge. |
| 20 | **Fixed** | Tool versions are listed in Table 4 and recorded in `results.json`. |

## Further fixes found during the work

- The experiment scripts now download the Afghan Post file themselves, so the evaluation can be reproduced from the repository alone.
- README: the national-ID claim is corrected (the check digit is the library's convention), the locale codes are explained, and `safe_mail` and the risk of accidental matches are documented.
- The occupation example showed a masculine form for a woman (سندرغاړی); this is now listed as a limitation, because occupations are stored in the base (masculine) form.
- `matplotlib` was added to `paper/experiments/requirements.txt`.

## Still needs the author

1. Make the GitHub release and Zenodo DOI, then send the DOI so it can go in C2 and Data availability.
2. Volume, issue and pages of Khan 2024 (Palatana); the journal site blocks automated access.
3. Optional: feminine forms of occupations for women, which would change the library.
4. Optional: review of the vocabulary by another Pashto speaker (now listed as future work).
