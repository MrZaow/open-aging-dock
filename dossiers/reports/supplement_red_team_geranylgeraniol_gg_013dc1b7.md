<!-- task_key=supplement_red_team:geranylgeraniol_gg | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

# Red-Team Audit — Geranylgeraniol (GG) (`geranylgeraniol_gg`)

**Proposed Tier:** Tier 4 (muscle)  
**Verdict:** `APPROVE` at Tier 4 (evidence is weak, draft is appropriately skeptical, zero fabricated citations — **do not promote above Tier 4**). Apply the targeted editorial updates below before publishing.  
**Reviewer independence:** Independent review distinct from `agent-57cc8c`.

---

## 1. Live PubMed Verification (All 4 Staged PMIDs Valid)

Every staged PMID was checked live via NCBI E-utilities (`esummary.fcgi` + `efetch.fcgi`):

- **PMID `42807157`** (*J Nutr Metab*, 2026; `NCT06640465`) — **Verified.** Double-blind, parallel-arm RCT, 150 healthy adults (mean age 52.1 y), 8 weeks, label-dose ubiquinone, ubiquinol, GG, ubiquinol+GG, or placebo. Primary outcome (plasma CoQ10): ubiquinone (+1.46), ubiquinol (+2.29), ubiquinol+GG (+2.45) > placebo (`p < 0.0001`). GG vs placebo and ubiquinol vs ubiquinol+GG: no difference (`p ≥ 0.15`). Questionnaires (PROMIS, POMS-Vigor, SF-36 Vitality): null (`p > 0.16`). Adverse events rare across arms.
  - *Gap/fix:* **Undisclosed COI** — D'Adamo CR sits on the Scientific Advisory Board (SAB) of **Designs for Health, Inc.** Also clarify that abstract reports `+0.99 mg/L` for ubiquinol+GG vs ubiquinone (`p = 0.045`), whereas `+2.29`/`+2.45` appear unitless in the abstract, and the exact GG mg dose is not stated.
- **PMID `42222203`** (*Integr Med (Encinitas)*, Apr 2026) — **Verified.** 18-week, **single-group, fixed-order crossover** (8 wk placebo → 2 wk washout → 8 wk GG 300 mg/d), n=34 adults aged 40–65. Full sample & female subgroup: no significant change in total T, free T, or SHBG (all `p > .05`). Subgroup `n=8` men baseline total T `<600 ng/dL`: `+28.44 ng/dL` (95% CI 7.45–49.43, `p = .015`, Cohen's `d = 1.13`).
  - *Overstatement & gaps:*
    1. **COI omitted:** First author M. Jurgelewicz is **employed by the study sponsor**; D'Adamo CR is on Designs for Health's SAB.
    2. **Design bias:** Crossover was **non-randomized / fixed sequence** (placebo always before GG), leaving results vulnerable to period, seasonal, and regression-to-the-mean effects.
    3. **Threshold framing:** `<600 ng/dL` is **within normal adult male reference ranges**, not clinically "low testosterone" / hypogonadism — reframe accordingly.
    4. **Omitted secondary outcome:** Serum CoQ10 fell on placebo (`-0.10 μg/mL`, `p = .03`) and stayed stable on GG (`p = .9`); mention neutrally (still confounded by period order).
- **PMID `40492748`** (*Altern Ther Health Med*, Sep 2025) — **Verified.** Single case report, 27-year-old male with Hashimoto's thyroiditis, vitamin D insufficiency, and gut dysbiosis. *Fix:* Clarify severe confounding — `600 mg/d` branded `Annatto-GG™ 300` (9 weeks) was layered atop anti-inflammatory diet, gluten/dairy removal, vitamin D3/K2, enzymes, and polyphenols. No causal inference possible.
- **PMID `38046949`** (*Front Physiol*, 2023) — **Verified.** Opinion piece. *Fix:* Explicitly note **Barrie Tan is President of American River Nutrition** (commercial GG supplier). Its claim that "multiple studies showed GG is effective in reversing SAMS" rests on preclinical models (e.g., animal fatigue PMID `31491372`, C2C12 cells PMID `29951166`), not human RCTs.

---

## 2. Missed Evidence & Toxicology (`pk_liver` Audit)

- **Critical omission — PMID `34144118`** (*Regul Toxicol Pharmacol*, Aug 2021): Subchronic 90-day oral gavage toxicology in Wistar rats (food-grade annatto oil, ~80% *trans*-GGOH; 0, 725, 1450, 2900 mg/kg bw/day).
  - Genotoxicity battery (Ames, chromosomal aberration, in vivo micronucleus): **negative**.
  - **Systemic NOAEL:** `725 mg/kg bw/day`.
  - **Local LOAEL (forestomach):** `725 mg/kg bw/day` (observed at all doses).
  - **Hepatic adverse effects:** observed at **1450 and 2900 mg/kg bw/day**.
  - Replace "non vérifiés" in `pk_liver_fr/en` with these verified findings.
- **Other context:** Non-PubMed-indexed 2023 dose-escalation trial (*Nutraceuticals*, DOI `10.3390/nutraceuticals3040043`, 150→300 mg/d, null overall, exploratory `<700 ng/dL` subgroup) — not on PubMed, do not assign a PMID. Registered human SAMS RCT: `NCT05312424` (Texas Tech HSC; annatto-derived GG in statin-associated myopathy; no published peer-reviewed results retrieved). Bisphosphonate osteonecrosis literature remains review/preclinical (PMID `35600875`).

---

## 3. Regulatory Limits, LiverTox & Interactions

- **EFSA UL:** **None established** (bioactive isoprenoid, not an essential nutrient). Isolated GG lacks broad pre-May 1997 EU Novel Food history; verify product-level authorization in the EU.
- **NIH ODS:** **No dedicated fact sheet, DRI, or UL.**
- **US GRAS:** Trade-reported self-affirmed GRAS (up to ~250 mg/serving in foods/beverages) — **not** an official federal UL.
- **LiverTox (NCBI `NBK547852`):** **No dedicated entry** for geranylgeraniol, annatto, or *Bixa orellana* (unlisted ≠ proven risk-free, especially given rat liver findings at ≥1450 mg/kg/d).
- **Clinical/interaction cautions:** Human PK and drug-interaction trials are absent. Add theoretical caution alongside statins (mevalonate pathway / hepatic metabolism involving CYP3A4 and MAO-B), bisphosphonates, hormone-sensitive conditions, and pregnancy/breastfeeding.

---

## 4. Required / Recommended Pre-Publish Edits

1. Add **PMID `34144118`** to `pk_liver_fr/en` and `safety_fr/en` (rat NOAEL 725 mg/kg/d; liver effects ≥1450 mg/kg/d).
2. Disclose COIs for **`42807157`** (Designs for Health SAB), **`42222203`** (sponsor employee + Designs for Health SAB), and **`38046949`** (President, American River Nutrition).
3. In **`42222203`**, note **fixed-order non-randomized crossover**, clarify `<600 ng/dL` is **normal-range** (not clinically low), and neutrally mention flat CoQ10 vs placebo drop.
4. Replace "not verified" regulatory/LiverTox wording with confirmed **no EFSA/NIH UL** and **no LiverTox entry**; mention multi-modal confounding in `40492748` and ongoing SAMS trial `NCT05312424`.