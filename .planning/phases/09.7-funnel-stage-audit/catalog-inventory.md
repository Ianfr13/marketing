# Phase 9.7-04: Catalog Inventory + Gap Analysis

## Stage coverage matrix

| Stage | Total primary | With brief | With HERO_SCENE | With both | Smoke-eligible |
| --- | --- | --- | --- | --- | --- |
| TOFU | 124 | 9 | 10 | 7 | NO (<10) |
| MOFU | 75 | 5 | 2 | 2 | NO (<10) |
| BOFU | 177 | 13 | 34 | 11 | YES (10+) |

## Headline finding

MOFU coverage is structurally insufficient for a 30-PNG diversity-respecting smoke. Only 2 MOFU formats have brief + HERO_SCENE simultaneously.

## MOFU formats with brief but missing HERO_SCENE (HERO_SCENE injection candidates)

| ID | Name | Subcategory |
| --- | --- | --- |
| F125 | UGC Screenshot Collage | Social Proof |
| F151 | Problem-Agitation-Solution (PAS) Card | Copy Framework Visual |
| F156 | Before/After Workflow | Transformacao de Processo |

## Top MOFU formats without brief (auto-curate candidates, by confidence)

| ID | Conf | Name | Subcategory |
| --- | --- | --- | --- |
| F413 | 1.00 | Apadrinhamento / Indique e Ganhe BR | Referral & Growth Loop |
| F239 | 1.00 | Ingredient Spotlight Card | Product Education & Authority |
| C67 | 1.00 | Roadmap / Timeline Carousel | Planning Carousel |
| F188 | 1.00 | Tutorial / How-to-Use Card | Onboarding & Education |
| F198 | 1.00 | Achievement / Leaderboard Card | Gamification & Status |
| F516 | 1.00 | Benchmark / Comparison Tool | Self-Benchmarking |
| F175 | 1.00 | Partner / Channel Card | Integration & Ecosystem |
| F492 | 1.00 | Corporate Partnership | B2B Partnership & Sponsorship |
| F515 | 1.00 | Data / Research Report | Data-Driven Lead Magnet |
| F181 | 1.00 | App Store Badge / Rating Card | App Install & Rating Showcase |
| F238 | 1.00 | Tutorial / How-to-Apply | Education & Onboarding |
| F398 | 1.00 | Influencer BR / Digital Creator | Influencer Marketing / UGC-Like |
| F159 | 0.86 | Customer Quote / Testimonial B2B | Social Proof & Testimonials |
| I01 | 0.75 | Two Doors | Illustrated Scene |
| C57 | 0.75 | Infographic / Data Visualization | Dados & Visualização |

## Top TOFU formats without brief (auto-curate candidates, by confidence)

| ID | Conf | Name | Subcategory |
| --- | --- | --- | --- |
| F523 | 1.00 | Generator / Name-Logo-Idea | Interactive Tool |
| G02 | 1.00 | Visual Metaphor | Visual World |
| F247 | 1.00 | Runway / Lookbook Card | Beauty, Fashion & Luxury — Editorial |
| F299 | 1.00 | Financial Goal / Dream Tracker | Personal Finance & Goals |
| F371 | 1.00 | Curiosity Gap / Information Gap | Curiosity & Open Loops |
| G11 | 1.00 | Shareable Meme | Connection-Based |
| M05 | 1.00 | Gru's Plan (Cartoon) | Pain-Avoidance Meme |
| F491 | 1.00 | Tribute / In Memory Of | Memorial & Tribute Giving |
| M06 | 1.00 | This Is Fine (Cartoon) | Denial-Pain Meme |
| F275 | 1.00 | Mental Health / Therapy App | Mental Health & Therapy Apps |

## Recommendation: Phase 9.8 scope

1. Auto-curate ≥8 MOFU briefs from top-confidence MOFU formats (above) to expand smoke coverage
2. Migrate template body of MOFU brief-having formats to add `{HERO_SCENE}` placeholder
3. Run the originally-specced 30-PNG visual smoke (10/stage) once coverage is sufficient
4. Reuse existing 28 designer briefs and 21 brief+HERO formats; only the gap needs work

## Architectural validation already proven (Plan 9.7-03 + Plan 9.7-04 router smoke)

- 24/24 hook×stage cells resolve consistently (0 bugs).
- Every router-source resolution returns a format whose `funnel_stage_primary` matches the requested filter exactly.
- This is the proof that the 9.6 misclassification problem (8/10 BOFU formats picked when MOFU requested) is now structurally impossible.
