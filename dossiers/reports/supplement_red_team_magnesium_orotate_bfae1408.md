<!-- task_key=supplement_red_team:magnesium_orotate | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (Retain Tier 4; Revise Copy Before Publication)

The proposed **Tier 4** rating and cautious clinical posture are scientifically justified: human evidence for magnesium orotate is weak, small, heavily confounded by multi-ingredient formulas, or methodologically suspect, and **EFSA (2025)** concluded safety cannot be established. However, the staged entry should be **revised before publication** because it retains raw drafting disclaimers (`"memory, not verified"`, `"LiverTox was not consulted"`), omits the NIH UL and magnesium drug interactions, and contains several factual/nuance inaccuracies.

---

### 1. PubMed Verification (6/6 Staged PMIDs Valid)
All staged PMIDs were verified live via NCBI E-utilities (`esummary`/`efetch`), with **0 invalid IDs**:

- **PMID `19367681` & `18281113` (MACH)** — *Int J Cardiol* 2009;134(1):145–7 and 2009;131(2):293–5. Numbers match (n=79 NYHA IV, 40 vs 39; 6,000 mg/day × 1 mo then 3,000 mg/day × ~11 mo; mean duration 364.1±14.7 vs 361.2±12.7 d; survival 75.7% vs 51.6%, p<0.05; symptoms improved 38.5% vs deteriorated 56.3% on placebo, p<0.001). **Nuance missed:** both records are indexed as **`Letter`** (not full original trial articles); `19367681` carries `ErratumIn` *Int J Cardiol* 2009 May 1;134(1):144, and `18281113` is tagged `Corrected and Republished Article` (PubMed receipt 2007/08, online 2008/02), reflecting an odd cross-link (`RepublishedFrom`/`RepublishedIn`) with `19367681`.
- **PMID `26281202` (Russian meta-analysis)** — *Ter Arkh* 2015;87:88–97. Core numbers match (19 RCTs, 603 vs 587, mean age 36±19 y, mean dose 1,878±823 mg/day, 50 outcomes, hypertension RR 0.32 [95% CI 0.17–0.58, p=0.0027], extreme p-values e.g. hypomagnesemia RR 0.06, p=2×10⁻⁴⁶). **Errors/omissions:**
  1. The entry calls it a *"Russian-language abstract"*, whereas PubMed lists `Language: rus` with **`English Abstract`** (the *full article* is in Russian, not the abstract).
  2. Omits **author overlap/product note**: senior author **A.I. Martynov** also co-authored MACH, and the abstract evaluates branded *magnerot* with an anomalous duration (`4.2 ± 29 months`).
- **PMID `39242786` (`PMC11379959`, MDD RCT)** — *Sci Rep* 2024;14:20841. n=120, 8-week intervention + 16-week follow-up, Medlab Clinical funding, LV former employee; full text confirms *NRGbiotic™* contained probiotics (2×10¹⁰ CFU) + **1,600 mg magnesium orotate** + **150 mg CoQ10**. **Nuances missed:**
  1. `profile_fr`/`profile_en` omits CoQ10 (inconsistent with `human_evidence`).
  2. ITT **major depressive episode diagnostic frequency** *was* significantly lower at week 8 (lost at follow-up), and secondary anxiety/stress improved—even though symptom *scores* only differed at week 4, not weeks 8 or 16.
- **PMID `28155119` (SSRIs pilot)** — *Inflammopharmacology* 2017;25(2):271–274. n=12 SSRI-resistant cohort, adjuvant probiotics/magnesium orotate, 8 weeks (p<0.001, relapse by week 16). Abstract does not literally state "open-label" (*ouverte*).
- **PMID `40642284` (`PMC12242050`, EFSA 2025)** — *EFSA J* 2025;23:e9528. Confirmed verbatim: 6,100 mg/day (~5,000 mg/day orotic acid, ~400 mg/day Mg); exceeds **250 mg/day** EFSA UL for supplemental Mg; ANS Panel (2009) derived **50 mg/kg bw/day** NOAEL for orotic acid from animal tumour-promotion studies; margin **0.7** (70 kg adult); no toxicological data provided (only an individual expert opinion recommending prescription-only/dose reduction); safety **cannot be established**; comparative bioavailability **not conducted**.
- **PMID `36214550`** — *Magnes Res* 2022;35:27–28. Verified abstract-less corrigendum to the 2019 PK article. Note also additional confounded RCT `20674497` (*Heart Lung Circ* 2010; n=117 cardiac surgery metabolic cocktail including magnesium orotate).

---

### 2. Safety, EFSA/NIH Upper Limits & LiverTox Check
- **EFSA UL (supplemental Mg):** `250 mg/day` (verified in `40642284`).
- **NIH/FNB UL (supplemental Mg, missing from draft):** **`350 mg/day`** for adolescents 9–18 and adults 19+ (NIH ODS Health Professional Fact Sheet). At `~400 mg/day` Mg, the EFSA novel food application exceeds *both* ULs.
- **GI, renal & drug interactions (remove `"memory, not verified"`):** NIH ODS confirms osmotic diarrhea/GI upset, hypermagnesemia risk in renal impairment/failure, and interactions with **oral bisphosphonates, tetracycline/quinolone antibiotics, diuretics, and long-term PPIs**.
- **LiverTox (`NBK547852`):** Direct NCBI Bookshelf query (`NBK547852[book] AND (magnesium OR orotate OR orotic)`) returned **0 matching monographs** (no dedicated LiverTox entry; human DILI risk remains uncharacterized). However, EFSA 2025 cites preclinical orotic-acid tumour-promotion evidence including **hepatocarcinogenesis promotion** in animals—clearly distinguish this animal signal from absence of clinical LiverTox cases.

---

### 3. Required Fixes Before Approval
1. Strip all raw meta-notes (`"(mémoire, non vérifié)"`, `"(memory, not verified)"`, `"I read no usable..."`, `"Notice LiverTox non consultée"`).
2. Add **NIH/FNB 350 mg/day** UL, verified GI/renal risks, magnesium **drug interactions**, and the **LiverTox 0-monograph** check + animal hepatic tumour-promotion distinction.
3. Fix `26281202` wording (*Russian-language article with English abstract*), flag Martynov overlap with MACH and `4.2 ± 29 months` anomaly.
4. Note MACH's **`Letter`** publication type and erratum (`134(1):144`), clarify CoQ10 (150 mg) + MO (1,600 mg) and the week-8 MDE diagnostic outcome in `39242786`, and drop unsupported `"open-label"` wording for `28155119`.