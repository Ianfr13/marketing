# Phase 9.7-04: Router Stage-Filter Integration Smoke

Formats dir: `/root/projects/marketing/plugins/nanobanana/skills/generate-ad/references/formats`

| Hook | Stage filter | Resolved | Source | Resolved Primary | OK? |
| --- | --- | --- | --- | --- | --- |
| before-after | tofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| before-after | mofu | F156 | router | mofu | OK |
| before-after | bofu | F121 | fallback | bofu | fallback (F121 BOFU primary == filter) |
| comparison | tofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| comparison | mofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| comparison | bofu | F135 | router | bofu | OK |
| curiosity-gap | tofu | F361 | router | tofu | OK |
| curiosity-gap | mofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| curiosity-gap | bofu | F121 | fallback | bofu | fallback (F121 BOFU primary == filter) |
| curiosity-question | tofu | F361 | router | tofu | OK |
| curiosity-question | mofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| curiosity-question | bofu | F121 | fallback | bofu | fallback (F121 BOFU primary == filter) |
| pas | tofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| pas | mofu | F151 | router | mofu | OK |
| pas | bofu | F121 | fallback | bofu | fallback (F121 BOFU primary == filter) |
| social-proof | tofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| social-proof | mofu | F131 | router | mofu | OK |
| social-proof | bofu | F121 | fallback | bofu | fallback (F121 BOFU primary == filter) |
| testimonial | tofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| testimonial | mofu | F122 | router | mofu | OK |
| testimonial | bofu | F121 | fallback | bofu | fallback (F121 BOFU primary == filter) |
| us-vs-them | tofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| us-vs-them | mofu | F121 | fallback | bofu | fallback (no router candidate matches) |
| us-vs-them | bofu | F135 | router | bofu | OK |

**Total cells:** 24  
**Architectural bugs (router source + stage mismatch):** 0
