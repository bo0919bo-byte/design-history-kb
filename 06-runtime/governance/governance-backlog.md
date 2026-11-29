# Governance Backlog

> Derived status signal; it is not a semantic decision or proof of publication readiness.
> Snapshot: 2026-11-29 17:27
> Structural health: 99/130
> Knowledge units: 144
> Maturity metrics: unscored_semantic_maturity

## System defects - P0

| ID | Issue | Scope | Status |
|---|---|---|---|
| P0-RULE-DRIFT | active rules differ from repository facts | 28 findings | open |

## System defects - P1

| ID | Issue | Scope | Status |
|---|---|---|---|
| P1-TRANSLATION-PERSONS-NAME_ORIGINAL | translation field coverage incomplete: persons.name_original | 48 missing | open |
| P1-TRANSLATION-PERSONS-LANGUAGE_ORIGINAL | translation field coverage incomplete: persons.language_original | 48 missing | open |
| P1-TRANSLATION-PERSONS-NAME_ZH | translation field coverage incomplete: persons.name_zh | 48 missing | open |
| P1-TRANSLATION-PERSONS-TRANSLATION_STATUS | translation field coverage incomplete: persons.translation_status | 48 missing | open |
| P1-TRANSLATION-INSTITUTIONS-NAME_ORIGINAL | translation field coverage incomplete: institutions.name_original | 15 missing | open |
| P1-TRANSLATION-INSTITUTIONS-NAME_ORIGINAL_LANGUAGE | translation field coverage incomplete: institutions.name_original_language | 15 missing | open |
| P1-TRANSLATION-INSTITUTIONS-NAME_ZH | translation field coverage incomplete: institutions.name_zh | 15 missing | open |
| P1-TRANSLATION-INSTITUTIONS-TRANSLATION_STATUS | translation field coverage incomplete: institutions.translation_status | 15 missing | open |
| P1-TRANSLATION-WORKS-TITLE_ORIGINAL | translation field coverage incomplete: works.title_original | 10 missing | open |
| P1-TRANSLATION-WORKS-TITLE_ORIGINAL_LANGUAGE | translation field coverage incomplete: works.title_original_language | 10 missing | open |
| P1-TRANSLATION-WORKS-TITLE_ZH | translation field coverage incomplete: works.title_zh | 10 missing | open |
| P1-TRANSLATION-PUBLICATIONS-TITLE_ORIGINAL | translation field coverage incomplete: publications.title_original | 18 missing | open |
| P1-TRANSLATION-PUBLICATIONS-TITLE_ORIGINAL_LANGUAGE | translation field coverage incomplete: publications.title_original_language | 18 missing | open |
| P1-TRANSLATION-PUBLICATIONS-TITLE_ZH | translation field coverage incomplete: publications.title_zh | 18 missing | open |
| P1-TRANSLATION-TERMS-TERM_ORIGINAL | translation field coverage incomplete: terms.term_original | 23 missing | open |
| P1-TRANSLATION-TERMS-TERM_ZH | translation field coverage incomplete: terms.term_zh | 23 missing | open |
| P1-TRANSLATION-TERMS-ACADEMIC_TRANSLATION_STATUS | translation field coverage incomplete: terms.academic_translation_status | 23 missing | open |
| P1-TRANSLATION-INDEX-DRIFT | translation index differs from eligible knowledge units | expected=114, indexed=110 | open |
| P1-DATAFLOW | source-to-processing dataflow is incomplete | 1 findings | open |
| P1-CONTENT-SECTIONS | required content sections missing | 23 files | open |

## System defects - P2

| ID | Issue | Scope | Status |
|---|---|---|---|
| P2-CONTENT-TITLE | title format issue | 35 findings | open |

## Research debt (not a system defect)

| ID | Issue | Scope | Status |
|---|---|---|---|
| RD-SINGLE_SOURCE_UNITS | knowledge units supported by one source | 144 | research_debt |
| RD-TENTATIVE_UNITS | knowledge units with tentative consensus | 144 | research_debt |
| RD-UNITS_MISSING_HIERARCHY_ASSIGNMENT | knowledge units missing complete hierarchy assignment | 10 | research_debt |

## Candidate opportunities (not accepted knowledge)

| ID | Issue | Scope | Status |
|---|---|---|---|
| OPP-ISOLATED | isolated units may warrant relation review | 6 | candidate_opportunity |

## Completed mechanical signals

| ID | Issue | Scope | Status |
|---|---|---|---|
| C-FM | required frontmatter coverage complete | 2026-11-29 | completed |
| C-VERIFY | verification state conflicts absent | 2026-11-29 | completed |
| C-SCHEMA | deprecated type drift absent | 2026-11-29 | completed |
