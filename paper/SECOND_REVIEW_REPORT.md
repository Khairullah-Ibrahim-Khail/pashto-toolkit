# Second review: correction report

Manuscript: *Pashto Faker: A Dependency-Free Synthetic Data Generator for the Pashto Language*, v0.1.0.
The revised PDF is `paper/Pashto_Faker_Synthetic_Data_Generator_for_Pashto.pdf` (28 pages). The page numbers below refer to that PDF.
The locale identifiers `ps_AF` and `en_AF` are unchanged.

## Deliverable 1: Correction report

| # | Page / section | Existing wording or issue | Correction made | Reason | Priority |
|---|---|---|---|---|---|
| 1 | p. 1, Abstract | "in Latin transliteration (en_AF)" | "in Latin script using common Afghan English spellings (en_AF)" | The Latin column is common spellings, not a formal transliteration scheme. | Major |
| 2 | p. 4, Contributions | "Latin transliteration (en_AF)" | "Latin script with common Afghan English spellings (en_AF)" | Same reason as item 1, so the wording is consistent. | Minor |
| 3 | p. 1, Abstract | "In a real browser, 500 generated records passed through a right-to-left form unchanged." | "In a headless browser test, all 500 generated records were read back unchanged after being entered into a right-to-left form." | Says exactly what E15 tested. | Major |
| 4 | p. 4, Contributions | "fourteen tests against independent validators, official data, … and a real browser" | Adds "the library's own tables"; "a headless browser" | E8 and some E11 rules use the library's own tables, so they are not independent. | Major |
| 5 | p. 13, Table 4 (experiments) | E12: "Validity and coherence across three versions" | "Do identifier and phone-number validity checks pass across three versions?" E11 now reads "(also across three versions)". E15 now reads "Are records read back unchanged from a right-to-left form?" (headless Chrome 157). | In the code, E12 (`probes.validate`) checks validity only; coherence across versions is E11. | Critical |
| 6 | p. 15, §4.2 | "E12 runs the twelve validity checks …" | "E12 is a validity test only: …; E11 and E12 were both run on three versions" | Makes the text agree with the table and with Fig. 2. | Major |
| 7 | p. 17, §4.4 Coverage | 1,354 codes and 377 areas given with no link to the 1,408 features of the source file | New paragraph explaining the counts (see note D below) | Review item D; every count comes from the data and the build script. | Major |
| 8 | p. 8, §2.2 "Synthetic, not guaranteed unused" | Reserved domains described only as "reserved for testing" | Adds: "Only these reserved example domains are intended for non-deliverable test addresses; generated names, phone numbers and other identifiers may still coincide with real-world values." | Avoids an absolute guarantee. | Major |
| 9 | p. 22, Limitations | "only the reserved test e-mail domains are guaranteed to reach no one" | "Only the reserved example domains are intended for non-deliverable test addresses. Generated names, phone numbers, addresses and other identifiers may still coincide with real-world values." | Same as item 8. | Critical |
| 10 | README | "… and can never reach a mailbox" | "… which are intended for non-deliverable test addresses. Names, phone numbers and other identifiers may still coincide with real-world values." | Keeps the documentation consistent with the paper. | Major |
| 11 | p. 20, §5 Impact | "… which removes the need to copy production data" | "This can reduce or avoid the need to copy production data in suitable development and testing workflows" | The original claim was too broad. | Major |
| 12 | p. 20, §5 Impact | "E15 shows one such use …" | "in E15, a headless-browser test of this kind found …" | Same as item 3. | Minor |
| 13 | p. 22, §7 Conclusion | "generated records survived a real right-to-left form unchanged" | "in a headless Chrome test, 500 generated records were read back unchanged from a right-to-left form", plus one sentence on what the results do not show | Removes the overstatement and any suggestion of universal compatibility. | Critical |
| 14 | p. 18, §4.5 E15 | No scope limit | Adds that a single-browser test does not establish compatibility across browsers, operating systems, fonts or devices | Review item 4C. | Major |
| 15 | p. 22, Limitations | No browser limitation | New item "Browser test": headless Chrome 157 on Linux, one form layout, one font (Noto Naskh Arabic, as set in `run_all.py`) | Review item 4C. | Major |
| 16 | p. 8, §2.3 Sources | Districts cited only to Wikipedia [39] | Wikipedia kept and called "a secondary source". New comparison with the official OCHA/AGCHO COD-AB dataset: 34 provinces, 457 districts; 383 of 409 library districts match by spelling (≥ 0.8); the other 26 are not yet reviewed. New reference `ocha2026codab`. | Review item 4A. The list really came from the compiled list, so the citation stays; the official dataset is added as a check, not as the source. | Major |
| 17 | p. 21, Limitations, Identity number | Card and 13-digit length cited only to Wikipedia [43] | The card and its ID number are now cited to Landinfo (Norwegian COI Centre, 2019). The 13-digit length stays with Wikipedia, stated as "reported only in a secondary source". | Review item 4A. No official source for the length was found. | Major |
| 18 | p. 10, §2.3 Places and villages | Village filtering described without counts | Counts for every filter step, from `geo_processing.py` (see note D2) | Review item 4D. | Minor |
| 19 | p. 11, new Table 2 | No concrete examples of the validation levels | Table of accepted and rejected letter forms, ye letters, he, ZWNJ, variant spellings, and what no rule can decide. Each "rejected" rule was checked against the tests (`test_data_hygiene.py`, `test_coherence.py`). | Review item 4B. | Minor |
| 20 | Data availability | Long line ran past the margin; GeoNames and COD-AB not mentioned | Line breaks fixed. Mentions `geo_processing.py` and that GeoNames and COD-AB change over time. | Reproducibility. | Minor |
| 21 | Layout | Three slightly over-wide lines in §2.1 | `\emergencystretch` added. One remaining warning is the architecture figure's bounding box; the figure prints correctly. | Layout. | Minor |

### Note D: why 1,408, 1,354 and 377 differ

These counts come from the Afghan Post GeoJSON and `tools/build_postcodes.py`. `paper/experiments/geo_processing.py` reproduces them.

- The file has **1,408 features**, and each has its own postcode: **no code is repeated** and no features were merged.
  - 977 are city codes (district digits 01–50).
  - 430 are rural codes (51–99).
  - 1 city code (171102, Balkh) also names a rural district, so the build script skips it.
- 8 Kabul features have no province; the script assigns them to Kabul by their prefix 10.
- The library keeps:
  - all **977** city codes;
  - the **377** rural codes whose district is one of the library's 371 linked non-capital districts.
  - Total: 977 + 377 = **1,354**.
- Each rural code is one rural postcode area, so there are **377 rural areas**. Villages fill 372 of them.
- The other **53** rural codes belong to official rural districts that are not linked to any library district.
- 405 linked districts = 34 capital districts + 371 rural districts.

### Note D2: village processing

Run on the GeoNames file used for the build:

| Step | Entries |
|---|---|
| GeoNames entries for Afghanistan | 75,843 |
| populated places (class P) | 32,574 |
| ordinary village code (PPL, PPLL, PPLF) | 30,639 |
| plain Latin name | 30,099 |
| has a standard Pashto spelling | 22,511 |
| consonants match the Latin name (≥ 0.7) | 22,392 |
| inside a linked rural postcode area | 18,810 (3,582 outside, left out) |
| after removing names repeated within one area | **17,775** (equals the shipped table) |

## Deliverable 2: Revised manuscript

- `paper/latex/paper.tex` and `paper/references.bib`; the PDF is `paper/Pashto_Faker_Synthetic_Data_Generator_for_Pashto.pdf`.
- Nothing was removed. Every table, figure, citation and number from the previous version is still there. The additions are:
  - one table;
  - two references (COD-AB, Landinfo);
  - one script (`paper/experiments/geo_processing.py`, with its output `geo_processing.json`).
- The paper grew from 26 to 28 pages, mostly because of the new table and the count explanations.

**Verified against the code or the results:**

| Claim | Evidence |
|---|---|
| 288 formatters per locale | `formatters()` counted in both locales |
| 5,342 hand-written and 23,558 total lines; 73 files | E10 |
| 385 tests | `pytest`: 385 passed today |
| 34 provinces, 409 districts | E10 and COD-AB comparison |
| 374 / 237 / 128 names, 135 occupations, 139 colours, 11 banks | E10 |
| 1,354 postcodes, 17,775 villages, 372 / 377 areas | `geo_processing.py` |
| E1–E15 | All 15 are present in `results.json` |
| DOI 10.5281/zenodo.25658401 | Zenodo API and doi.org, checked earlier this session |
| GitHub release v0.1.0 | Exists |

## Deliverable 3: Unverified items

1. **26 districts** that do not match a COD-AB district name automatically (listed in `geo_processing.json`). Each one is a spelling variant, a district that COD-AB names or divides differently, or a real difference, and they have not been checked one by one. Why COD-AB lists 457 districts and the library 409 has also not been checked.
2. **The 13-digit e-Tazkira number.** It is supported only by Wikipedia. Landinfo, NRC and IRB Canada describe the card but do not give the number's length, and no NSIA document was found.
3. **Khan (2024), Palatana:** volume, issue and pages are still missing (the site blocks automated access).
4. **Linguistic correctness** of names, occupations and their sex assignment. This rests on the author alone, and no external review has been done; the paper says so.
5. **The GeoNames snapshot.** The village counts come from the GeoNames file downloaded on 2026-12-26. A new download may give slightly different counts; the paper says so.
6. **E15 in other environments.** Other browsers, operating systems, fonts and screen sizes were not tested.
7. **The novelty claim.** It rests on one documented search on one day.

## Deliverable 4: Final academic assessment

- **Originality and contribution:** Clear. To the author's documented search, this is the first general-purpose fake-data library for Pashto. The coherence model is a real design contribution, and E11 and E14 support it with measurements.
- **Technical correctness:** Every reported count agrees with the code and the results file. Validators are described only as proving what they check:
  - BIC: format only;
  - phone numbers: plan validity, not whether a number is in use;
  - Tazkira number: the library's own convention.
- **Experimental quality:** Good for a software paper:
  - large samples;
  - independent validators where they exist;
  - three-version comparison from the git history;
  - an honest split between independent and internal references.
  - Weakest points: E8 and two E11 rules rely on the library's own tables, and E15 covers one browser. Both are stated.
- **Linguistic contribution:**
  - Real: Kabul-standard orthography enforced by tests, paired scripts, ZWNJ handling, Pashto digits.
  - Limited by having no external linguistic review. This is now stated openly and shown with examples in Table 2.
- **Reproducibility:** Strong:
  - fixed seeds;
  - one script per result file;
  - tool versions recorded;
  - Zenodo DOI;
  - data downloaded by the scripts.
  - External datasets change over time, and this is stated.
- **Related work:** Adequate for SoftwareX. A documented search, with the closest related project cited.
- **Writing quality:** Clear and mostly concise.
  - The coverage and curation sections are now denser.
  - The author plans to rewrite the text in their own words; the numbers, citations, tables and figures should stay as they are.
- **Limitations:** Complete and honest.

**Recommendation:** The paper is ready for submission to SoftwareX after the author's own read-through and language pass. Only minor revisions remain:

- Khan (2024) details, if they can be found;
- optionally, a manual review of the 26 unmatched districts.

No major revision is needed.

## Addendum: figures

After the review, the author found that Fig. 1 (architecture) ran past the right margin of page 6. The following changes were made, and all 30 pages were checked visually.

| Figure | Change |
|---|---|
| Fig. 1, architecture | Redrawn with widths tied to `\textwidth`; it now fits the text block. Stored in `latex/figures/fig_arch.tex`. |
| Fig. 2 (new), record generation | Shows how `profile()` builds one record, following the code: name and user name; the `safe_mail` branch; capital in 1 of 3 cases or a district; city postcode and street (named streets only in Kabul) or rural postcode and village; address = residence; working age 18–65. |
| Fig. 3 (new), data pipeline | Sources → build steps and checks → shipped tables → generator → evaluation, with the verified counts (1,408 / 977 + 377 = 1,354; 75,843 → 17,775; 383 of 409 in COD-AB; 357 + 14 links). |

Later figures are renumbered automatically (Figs. 4–8), and page numbers have moved by up to two pages from those in the table above.
