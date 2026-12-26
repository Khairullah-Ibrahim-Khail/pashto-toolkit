# Search for other Pashto synthetic-data generators (2026-12-26)

Done to scope the novelty claim of the Pashto Faker paper.

| Where | Query / check | Result |
|---|---|---|
| Faker 40.83.0 (installed) | locales containing `ps` or `_AF` | none (111 locales) |
| Mimesis 23.0.0 (installed) | locales containing `ps` or `AF` | none (48 locales) |
| faker-js (GitHub `src/locales`) | names starting `ps`, `pa` or containing `_AF` | none |
| faker-ruby (GitHub `lib/locales`) | same | none |
| PyPI | `pashto-faker`, `faker-pashto`, `pashto-fake`, `afghan-faker`, `faker-ps` | no such package (HTTP 404) |
| GitHub repository search | "pashto faker", "pashto fake data", "afghan faker", "pashto synthetic" | no fake-data library; fake-news detectors; `andmikey/Pashto-OCR` (synthetic images for OCR); `yuming-p/multilingual-form-dialogues-TTS` |
| Web search | "Pashto fake data generator synthetic names library"; "faker locale ps_AF Pashto Afghanistan" | only this project; `farsi-faker` (Persian names) |

Closest related work: **yuming-p/multilingual-form-dialogues-TTS** (created 2026-11-27,
work in progress). It generates synthetic households, with names in German, Arabic and Pashto,
to test assistants that fill in one German form. It is a task-specific test set, not a
general-purpose generator, and has no Afghan addresses, postcodes or identifiers.

Conclusion: no general-purpose fake-data library for Pashto was found. The paper says
"to our knowledge, the first general-purpose …", backed by this search.
