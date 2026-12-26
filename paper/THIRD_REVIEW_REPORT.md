# Final review: correction report

Manuscript: *Pashto Faker: A Dependency-Free Synthetic Data Generator for the Pashto Language*, v0.1.0.
The PDF is `paper/Pashto_Faker_Synthetic_Data_Generator_for_Pashto.pdf` (30 pages). `ps_AF` and `en_AF` are unchanged.

## A. Revised manuscript

The revised manuscript is `paper/latex/paper.tex`; the PDF is built from it. The structure, all tables, all figures and the reference numbering are unchanged; [39] and [45] keep their numbers.

## B. Correction report

| Page / section | Original issue | Correction | Reason |
|---|---|---|---|
| p. 1, Abstract | "Independent validators accepted every generated check digit and identifier format" | "accepted all tested check digits and identifier formats …; for the identity number this confirms the library's own synthetic Luhn convention, not an official Tazkira format, and for IBANs only the check digits, since Afghanistan has no registered IBAN format" | Review item 4. This matches what E2 actually checks. |
| p. 24, Conclusion | "every address is a real place, from province to district, official postcode and village" | "its addresses follow a linked geographic structure, connecting provinces and districts to official postcodes and, where available, villages or streets" | Review item 3. Some addresses use streets, and 4 districts have no postcode. |
| p. 24, Conclusion | "accepted every generated … identifier format" | "accepted all tested … identifier formats (for the identity number, the library's own convention)" | Same reason as the abstract change. |
| p. 10, §2.3 Sources | "The other 26 were not matched automatically and have not yet been reviewed" | The 26 were checked by hand and sorted into six groups (see below). The list is in `paper/experiments/district_reconciliation.csv`. | Review item 5. |
| p. 22, Limitations, districts | No mention of the secondary-source district list | Adds that the list is from a secondary source; 6 districts are unresolved and 2 are in another province in COD-AB | Review items 5 and 6. |
| p. 12, §2.3 "What was validated" | "Four levels"; one level called "linguistic correctness" | Splits it into vocabulary correctness, grammatical correctness and natural usage, all needing a speaker | Review item 9. |
| p. 12, §2.3 | "The library's tests enforce the first three [including Unicode validation] on every data table" | **Confirmed error:** no test checked Unicode validity on every table. A test was added (NFC form; no unassigned, control or format characters except ZWNJ; no Arabic presentation forms). The text now says the test was added after v0.1.0 and that the v0.1.0 data pass it unchanged. | Correctness of a claim about the tests. |
| p. 22, Limitations, linguistic review | "cover letter forms and spelling rules, not whether each word is right" | "cover Unicode, letter forms and spelling rules, not vocabulary, grammar or natural usage" | Review item 9. |
| p. 15, §4 Evaluation | Results from commit `c6bee3f` | Results from the rerun at commit `871f7ac`. Its library code differs from v0.1.0 only in two docstrings (checked with `git diff v0.1.0 -- src`). | The full rerun replaced the results file; see the reproducibility section below. |
| p. 21, §4.6 and Fig. 8 | 2.8–3.9× (names), 4.6–7.5× (addresses), import 0.028 s vs 0.123 s | Chart and numbers updated to the new run: 2.1–3.7×, 4.4–7.0×, 0.027 s vs 0.118 s. The earlier ratio is mentioned to show the variation between runs. | Your request ("update the record on page 21") and an honest account of timing variance. |
| p. 25, AI declaration | "to audit the code and run the experiments" | "to audit the code, implement corrections, write the experiment and data-processing scripts, run the experiments, prepare figures, and help draft and revise the manuscript text. The author … takes full responsibility for the software, the results, their interpretation and the manuscript." | Review item 10: the declaration must describe the help actually given. You can adjust it after your own rewrite, but it should stay accurate. |
| p. 25, Data availability | No pointer to the district reconciliation | Adds `district_reconciliation.csv` | Reproducibility. |
| README, CHANGELOG, package docstrings | `en_AF` called "Latin transliteration" | "Latin script with common Afghan English spellings" | Review item 2. |

### The 26 districts not matched automatically

Checked against the COD-AB table (every province, plus its Pashto/Dari name column) and Wikipedia district articles:

| Group | Count | Districts |
|---|---|---|
| Identical Pashto spelling in COD-AB | 4 | Shiki = Shakai, Kishindih = Kushenda, Zhari = Zheray, Shamal = Shumul |
| Latin spelling variant of the same name | 5 | Farang wa Gharu, Archi, Zadran, Narang wa Badil, Yaftal-e Sufla |
| Part of a combined COD-AB unit (Khost) | 3 | Mandozai, Sabari, Tere Zayi |
| Alternative name documented on Wikipedia | 6 | Maimay = Darwaz, Nusay = Darwaz-e Bala, Reg = Khanshin, Khwaja Hijran = Jelgah, Khost = Matun, Nawa-e Barakzai = Nawa |
| Different province in COD-AB | 2 | Gizab (Uruzgan; Afghan Post: Daykundi), Khulm (Samangan; library: Balkh) |
| Unresolved | 6 | Baghlan-e Jadid, Chaghcharan, Shahid-e Hassas, Khenj, Khogyani (Ghazni), Kakar |

No district was changed in the library.

### Reproducibility check

On 2026-12-26 the whole `run_all.py` was run again. Every result of E1–E8 and E10–E15 was **identical** to the committed results. Only the E9 timings changed, which is expected. The geographic counts were reproduced by `geo_processing.py`.

**Verified against the code:**

| Item | Value |
|---|---|
| Formatters per locale | 288 |
| Hand-written / total lines | 5,342 / 23,558 |
| Tests | 385 in v0.1.0 (403 now, with the new Unicode test) |
| Runtime dependencies | none |
| Provinces / districts | 34 / 409 |
| Male / female / family names | 374 / 237 / 128 |
| Occupations | 135 |
| Colour names | 139 |
| Banks | 11 |
| Postcode features / codes kept | 1,408 / 977 + 377 = 1,354 |
| Villages / rural areas | 17,775 in 372 of 377 |
| Zenodo DOI | 10.5281/zenodo.25658401 (v0.1.0, published 2026-12-26) |
| GitHub release | v0.1.0 |

## C. Unverified items

1. **6 unresolved districts** (table above). Also unverified: the 6 alternative names, which rest on Wikipedia; Khulm's province; and why COD-AB lists 457 districts against the library's 409.
2. **The 13-digit length of the e-Tazkira number.** Only Wikipedia [45] gives it. Landinfo [44] describes the card and its ID number, but not the length.
3. **District list [39].** It is a secondary source. COD-AB [40] is used as a cross-check, not as the source.
4. **Khan (2024), Palatana:** volume, issue and pages are missing.
5. **Linguistic correctness** (vocabulary, grammar, natural usage) is not independently reviewed; the paper says so.
6. **E15** was run in one configuration only: headless Chrome 157, Linux, one font.
7. **E9 ratios** depend on the run and the machine.
8. **GeoNames and COD-AB** change over time, so a later download can change the counts.
9. **Novelty claim:** it rests on one documented search.

## D. Final academic assessment

- **Research contribution:** A clear and useful contribution: the first general-purpose fake-data library for Pashto that the author's documented search found, with a coherence model supported by measurements (E11, E14).
- **Technical methodology:** Sound. Formats are correct by construction, and validators are described only as proving what they check. One overstated claim about the tests was found and corrected.
- **Experimental design:** Strong for a software paper:
  - large samples;
  - independent validators where they exist;
  - three-version history;
  - internal references labelled honestly.
- **Reproducibility:** Demonstrated, not only claimed. A full rerun reproduced all non-timing results exactly.
- **Linguistic limitations:** Clearly stated. There has been no external review, and the automatic checks cannot establish vocabulary, grammar or usage.
- **Geographic data quality:** Good and traceable. Postcodes and villages come from official or open data, with every count explained. The district list is the weakest part: it comes from a secondary source, and six districts remain unresolved against COD-AB.
- **Academic writing:** Clear and precise. The author plans a final rewrite in their own words, which should keep all numbers, citations, tables and figures.
- **Suitability for submission:** Suitable for submission to SoftwareX once the author has reviewed the unverified items above. This assessment does not guarantee acceptance.

## Author decision on the remaining reference items (2026-12-26)

[41] (SWIFT IBAN Registry) and [45] (13-digit e-Tazkira) stay as they are. The library generates synthetic test data, and the paper already says that its IBANs have correct check digits only and that its identity number is the library's own convention, not the official Tazkira format. No claim in the paper depends on confirming either official format. [39] stays because it is the source the district list was built from. [42] was verified on Zenodo: the concept DOI is 10.5281/zenodo.25643188, and the v0.1.0 version DOI is 10.5281/zenodo.25643189.
