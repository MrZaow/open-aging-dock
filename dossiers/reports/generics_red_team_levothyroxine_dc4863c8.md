<!-- task_key=generics_red_team:levothyroxine | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — `levothyroxine` (Tier 4, Rx)

**Verdict:** `APPROVE` (non-blocking safety and nuance additions recommended for next revision)  
**Reviewer independence:** Independent OpenAgingLab Red-Team review (distinct from `agent-57cc8c`).  
**Verification note:** Direct NCBI `esummary.fcgi` returned HTTP 429 (consistent with `pubmed_rcts_error` in pre-fetched evidence). All 6 staged PMIDs were already marked valid in `staged_pmids_valid` (`0` invalid) and were independently verified live via the Europe PMC REST API (`resultType=core`, full abstracts retrieved for 6/6 PMIDs), supplemented by targeted FDA label / clinical guideline web checks.

---

### 1. PMID & Claim-by-Claim Verification (6/6 Valid, Exact Match)

| PMID | First Author / Year | Verification vs. Retrieved Abstract | Status |
| :--- | :--- | :--- | :--- |
| `28402245` | Stott 2017 (`TRUST`, `NCT01660126`, *N Engl J Med* pp. 2534–2544) | Double-blind RCT, n=737 adults >=65 y (mean age 74.4 y), TSH 4.60–19.99 mIU/L, normal free T4. Start 50 ug/d (25 ug if <50 kg or CHD), median 50 ug. Mean TSH 6.40 +/- 2.01 at baseline -> 3.63 (LT4) vs 5.48 mIU/L (placebo) at 1 y (P<0.001). Hypothyroid Symptoms diff 0.0 (95% CI -2.0 to 2.1); Tiredness diff 0.4 (95% CI -2.1 to 2.9). No significant excess of prespecified serious AEs of special interest. | Exact match |
| `30285179` | Feller 2018 (*JAMA* pp. 1349–1359) | 21 RCTs, 2,192 nonpregnant adults randomized. QoL n=796: SMD -0.11 (95% CI -0.25 to 0.03; I2=66.7%). Symptoms n=858: SMD 0.01 (95% CI -0.12 to 0.14; I2=0.0%). | Exact match (minor omission of subset n, CIs, I2, and "nonpregnant" scope) |
| `17636722` | Villar 2007 (Cochrane `CD003419`) | 12 RCTs, 350 participants, 6–14 months. No trial assessed (cardiovascular) mortality or morbidity. Trend toward improved lipids and some echocardiographic parameters (myocardial relaxation / diastolic dysfunction). | Exact match |
| `33566107` | Wildisen 2021 (`TRUST` ancillary, `NCT01853579`, *JAMA Netw Open* `e2036645`) | n=427 analyzed (211 LT4, 216 placebo). 12-mo GDS-15 adjusted diff 0.15 (95% CI -0.15 to 0.46; P=.33); updated meta-analysis SMD 0.09 (95% CI -0.05 to 0.22). | Exact match |
| `38720372` | Holley 2024 (`CRD42022308006`, `123`) | 6 articles (n=3,853) + 1 study (n=12,212, >=65 subset used). CV pooled HR 0.89 (95% CI 0.71–1.12). **Caveat:** bone health meta-analysis was *not possible* due to overlapping sub-studies. | Exact match (add bone caveat) |
| `42768899` | Bojunga 2026 (`arztebl.m2026.0161`) | Narrative review (PubMed + ETA/ATA guidelines). Reports overtreatment HR 1.37–2.02 for CV, cognitive, and skeletal complications; subclinical hyperthyroidism linked to AF and bone fractures; recommends reviewing dose/indication (target TSH 4–10 mU/L in older patients; gradual tapering if unindicated). | Exact match (secondary range) |

No fabricated PMIDs, broken links, or misquoted primary statistics were found. FR and EN texts are aligned and consistent with `rx: true` and Tier 4 positioning.

---

### 2. Clinical Framing & Anti-Hype Check

- **Pass:** Clearly framed as essential replacement for overt hypothyroidism only, with zero anti-aging/longevity benefit.
- **Pass:** `dose_form` reports TRUST's trial regimen (50 ug / 25 ug) strictly as observed protocol with an explicit disclaimer that dosing belongs solely to the physician. Minor improvement: note that overt hypothyroidism dosing differs from subclinical hypothyroidism trial dosing.
- **Pass:** Explicitly warns against use for weight loss or undiagnosed fatigue (aligned with FDA Boxed Warning).
- **Pass (honesty):** `pk_liver` transparently declares PK/interactions unverified rather than inventing details.

---

### 3. Non-Blocking Red-Team Hardening Recommendations

1. **Specific contraindication (FDA label):** Replace generic "see the label" deferral in `safety` with explicit mention of **uncorrected adrenal insufficiency** (risk of acute adrenal crisis upon starting LT4 before glucocorticoid replacement) and **FDA Boxed Warning** note that supraphysiological weight-loss misuse causes severe/life-threatening toxicity, magnified with sympathomimetic amines.
2. **Absorption & drug/supplement interactions (`pk_liver`):** Add verified core guidance:
   - Separate **calcium and iron** supplements (and multivitamins) by **>=4 hours**; avoid concurrent food/coffee/high-fiber/soy.
   - Take consistently on an empty stomach (**30–60 min before breakfast** or bedtime >=3–4 h after last meal).
   - **PPIs** lower gastric acid and can reduce tablet absorption; consider GI causes (e.g., *H. pylori*) in refractory hypothyroidism (pre-fetched PMID `43261008`).
3. **Blood-test monitoring cadence:** Specify **TSH re-check 6–8 weeks** after initiation, dose change, brand switch, or new interacting drug (then every 6–12 months once stable), plus consistency of formulation given narrow therapeutic index.
4. **Evidence granularity:** Note Holley 2024 (`38720372`) could not pool bone outcomes, Feller 2018 (`30285179`) excluded pregnancy and had n=796/858 subsets (I2=66.7% for QoL), and Bojunga 2026 (`42768899`) HR 1.37–2.02 is a narrative-review summary range.
5. **Optional 2026–2027 PubMed context (pre-fetched):** `43248322` (skeletal fragility across treatment/recovery), `43248551` (adrenal insufficiency in Schmidt syndrome), `43229870` (SCH in heart failure), `43222325` (women's health: contraception, subfertility, menopause). Exclude unrelated `43234426`.