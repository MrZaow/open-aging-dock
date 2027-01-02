<!-- task_key=generics_red_team:liothyronine | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: REJECT (Hold Pending Revision)

All **5 staged PMIDs** were verified live via NCBI PubMed (`esummary.fcgi` and `efetch.fcgi`) and are real, accurately titled studies. The core clinical stance is sound: **no human longevity evidence**, strict **physician-discussion framing**, no personal dosing advice, and `rx: true`. This `REJECT` is a **publication-quality hold**, not a finding of fabricated evidence or a tier change (keep as Tier 4 Rx/no-longevity-evidence upon resubmission).

### 1. Live PubMed Verification of Staged PMIDs

- **PMID 34340589** (*Thyroid*, Nov 2021) — **Verified.** Systematic review/meta-analysis, 18 studies; low-to-moderate certainty shows no clinical difference between LT4/LT3 and LT4 alone on clinical status, QoL, psychological distress, depression, or fatigue. Preference: 43% combined vs 23% monotherapy vs 30% no preference. *Minor nuance:* adverse events were synthesized narratively only (meta-analysis not possible).
- **PMID 40795305** (*J Clin Endocrinol Metab*, Oct 16, 2025) — **Verified with key omission.** 52 studies (21 RCTs, 4 cohorts, 27 case reports) plus UK Yellow Card and FDA FAERS. RCT AE risk (n=2,128): RR 1.22 (95% CI 0.66–2.25). Cohort mortality (n=630,254): RR 0.70 (95% CI 0.62–0.78; correctly flagged as observational/non-causal). LT3-related AEs in case reports occurred only with unregulated LT3 or compounding errors. **Omission:** cohort CV estimates are absent—especially **heart failure RR 1.54 (95% CI 0.95–2.47)** (AF RR 1.10 [0.74–1.63]; stroke RR 0.86 [0.11–6.75])—and Yellow Card/FAERS null safety signals are unmentioned.
- **PMID 38877429** (*BMC Endocr Disord*, Jun 14, 2024) — **Verified with minor nuance.** 16 RCTs (15 combined T4+T3, 2 DTE). Higher total T3 (MD 29.82; 95% CI 22.40–37.25) and lower free T4 (MD −0.34; 95% CI −0.47 to −0.20); no significant difference in HR, SHBG, TSH, lipids, TSQ-36, or BDI. *Nuance:* GHQ-28 was statistically lower/better (MD −2.89; 95% CI −3.16 to −2.63) with moderate-to-high heterogeneity, though the authors conclude no significant QoL effect overall.
- **PMID 35297659** (*Thyroid*, Jun 2022, ThyRepair) — **Verified with critical omission.** 52 randomized; IV bolus 0.8 μg/kg + 0.113 μg/kg/h for 48 h. 6-month CMR LVEF 53.6 ± 9.5% vs 48.6 ± 11% (p=0.15); 48 h AF 19% vs 5% (p=0.13); 6-month infarct volume 18.7 ± 9.5 vs 25.9 ± 11.7 (p=0.05). **Omission:** only **37/52 patients** (16 placebo, 21 LT3) were analyzed per-protocol; **3 excluded cardiovascular deaths** occurred (**2 LT3 vs 1 placebo**), plus 4 small infarcts in placebo and missing follow-up. Stating "52 randomized, no serious T3-related event" without this attrition understates risk uncertainty.
- **PMID 28834641** (*ESC Heart Fail*, Mar 2015) — **Verified.** 50 adults (78% men, mean age 60 ± 15), stable NYHA I–III systolic HF with **low-T3 syndrome** (fT3 < 2.4 pg/mL), 6 weeks oral LT3 vs placebo: 6-min walk +93 ± 16 m vs +67 ± 28 m (net +26 m, p=0.003), hs-CRP (p=0.009), NT-proBNP (p=0.01), LVEF (p<0.001). Surrogate endpoints in a diseased low-T3 population, not euthyroid aging.

### 2. Blocking Issues Before Publication

1. **Unverified draft placeholders in live copy:** The tag `"(mémoire, non vérifié)"` / `"(memory, not verified)"` appears **4 times per language** across `dose_form`, `safety` (×2), and `pk_liver`. An Rx hormone page cannot ship with unverified memory notes.
2. **Incomplete official label safety & Boxed Warning:** Verify directly against official prescribing information (FDA Cytomel / DailyMed; ANSM/VIDAL Cynomel):
   - **FDA Boxed Warning:** Not for obesity/weight loss; ineffective at daily hormonal requirements in euthyroid patients; higher doses risk serious/life-threatening toxicity, particularly with sympathomimetic amines.
   - **Contraindications:** Uncorrected adrenal cortical insufficiency (FDA & ANSM/VIDAL—may precipitate acute adrenal crisis unless glucocorticoids precede therapy). Note regional label differences: ANSM/VIDAL (Cynomel) also lists untreated hyperthyroidism/thyrotoxicosis, untreated pituitary insufficiency, pregnancy monotherapy (switch to LT4), and wheat-starch excipient allergy.
   - **Monitoring:** Replace "memory" disclaimer with label-backed guidance: periodic TSH, T3, clinical status, and heart rate/rhythm (extra caution in elderly and cardiovascular-disease patients); clarify that lower fT4 is expected on LT4+LT3 combo (`PMID 38877429`).
3. **Unverified PK and drug interactions (`pk_liver`):** Note pre-fetched `pubmed_pk_safety` entries were off-topic for human PK/hepatic data. Replace the placeholder using official labels: plasma elimination half-life ~1 day (ANSM/VIDAL), biological half-life ~2.5 days (FDA/ANSM), onset within hours, peak effect ~2–3 days. Document key interactions: oral anticoagulants (warfarin), insulin/oral hypoglycemics, digitalis glycosides (digoxin), bile acid sequestrants (separate ≥4 h), estrogens, sympathomimetics, and antiepileptics (phenytoin/carbamazepine).
4. **Missing trial safety context:** Add ThyRepair's 37/52 per-protocol attrition and 3 excluded CV deaths (`PMID 35297659`) plus the cohort HF point estimate RR 1.54 (0.95–2.47) (`PMID 40795305`).

### 3. Non-Blocking Note

- `category: "cardio"` is debatable for a thyroid hormone primarily indicated for hypothyroidism; consider an endocrine/metabolic category if supported by the atlas taxonomy.

### Required Edits to Approve

Remove all `"(mémoire, non vérifié)"` / `"(memory, not verified)"` tags; integrate verified FDA Cytomel / ANSM Cynomel Boxed Warning, contraindications, monitoring, PK, and interactions; disclose ThyRepair's 37/52 per-protocol exclusions and JCEM 2025's cohort CV estimates (including HF RR 1.54 [0.95–2.47]).