<!-- task_key=generics_red_team:cetirizine_antihistaminique_h1 | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Audit: `cetirizine_antihistaminique_h1` (Proposed Tier 4, `rx: true`)

**Verdict:** `REJECT` (return for revision; **retain Tier 4** on resubmission — do not upgrade to Tier 2 or Tier 3)
**Reviewer note:** Independent audit distinct from `exclude_node` (`agent-57cc8c`).

### 1. Why `REJECT` Is Required
Although all 6 cited PMIDs exist and the longevity disclaimer is accurate, the staged entry is **not publication-ready** because it embeds unverified draft text in patient-facing fields and omits major labeled contraindications and post-marketing safety warnings:
1. **Unverified draft placeholders published verbatim:** Both `safety_fr`/`safety_en` (`"(données non issues de ces sources, mémoire, non vérifié)"` / `"(not covered by these sources, from memory, unverified)"`) and `pk_liver_fr`/`pk_liver_en` (`"(mémoire, non vérifié : élimination surtout rénale, peu de métabolisme hépatique)"` / `"(from memory, unverified: mainly renal elimination, little hepatic metabolism)"`) leave core pharmacology and elderly/renal safety explicitly unverified.
2. **Missing renal contraindication, PK, and dose adjustment:** Cetirizine is primarily excreted renally; moderate renal impairment (CrCl 11–31 mL/min) decreases clearance by ~70% and prolongs half-life ~3-fold. Both **FDA labeling** and **EU/ANSM SmPC** contraindicate cetirizine in severe renal impairment/ESRD (**CrCl < 10 mL/min** or hemodialysis; some SmPCs specify < 10–15 mL/min), with dose/interval reductions for moderate-to-severe non-dialysis impairment (e.g., 5 mg once daily moderate; 5 mg every 2 days severe). See also verified PK literature: PMID `11528239` (*Nephron* 2001, chronic hemodialysis PK).
3. **Missing FDA May 2025 withdrawal/rebound pruritus warning:** The FDA issued a May 2025 Drug Safety Communication warning of rare but severe generalized **pruritus after discontinuing long-term daily oral cetirizine/levocetirizine** (typically starting within 1–5 days, median ~2 days; label update required for Rx and requested for OTC Drug Facts). Corroborated on PubMed by PMID `41911848` (2026 *Clin Exp Allergy* scoping review), PMID `41602253` (2025 *Cureus*), and PMID `27889900` (2016 *Drug Saf Case Rep*).
4. **Lab monitoring gap:** While no routine blood monitoring is required for short-term standard dosing in healthy adults, baseline **renal function (eGFR / CrCl)** is clinically relevant before long-term use in older adults or patients with suspected kidney disease because dosing and contraindication depend directly on CrCl.
5. **Other omitted label precautions:** Washout of **~3 days before allergy skin prick tests** (ANSM/Vidal) and caution with alcohol/other CNS depressants or driving in sensitive individuals.

### 2. Live NCBI PubMed Verification of All 6 Staged PMIDs
All 6 PMIDs are valid (`staged_pmids_invalid: []`), verified via `efetch.fcgi` XML abstracts:
- **PMID `32653333`** (*Ann Emerg Med*, 2020) — **Accurate.** Phase III RCT, 262 enrolled adults with acute urticaria; IV cetirizine 10 mg noninferior to IV diphenhydramine 50 mg for 2-h pruritus change (-1.6 vs -1.5; 95% CI -0.1 to 0.3), less sedation (0.1 vs 0.5, P=0.03), lower AE rate (3.9% vs 13.3%).
- **PMID `26990040`** (*Int Forum Allergy Rhinol*, 2016) — **Mostly accurate; clarify scope.** Meta-analysis of 13 RCTs (10 mg/day, age ≥6 yrs). Somnolence RD vs placebo: 6.51% (95% CI 4.47%–8.56%) without placebo run-in vs 1.03% (95% CI -0.13% to 2.19%, *non-significant*) with placebo run-in.
- **PMID `24678814`** (*J Obstet Gynaecol*, 2014) — **Partial omission.** Cetirizine alone showed no increased major-malformation risk; however, the same abstract notes a **marginal association** when cetirizine and **hydroxyzine** (its parent drug) were pooled.
- **PMID `24320728`** (*Int J Dermatol*, 2014) — **Accurate.** Double-blind 6-week RCT (n=70) in chronic spontaneous urticaria; rupatadine outperformed cetirizine at wk 3 and wk 6 (P < 0.05).
- **PMID `21810005`** (*J Dermatol Treat*, 2013) — **Minor omission.** Prospective randomized **non-blinded** study: 51 patients on 10 mg QD (mean 10.1 ± 7.3 days; 64.7% responded); 9 vs 9 randomized to 20 mg QD vs olopatadine 5 mg BID (mean 13.3 ± 8.3 days). Note open-label bias risk.
- **PMID `11317473`** (*Eur J Clin Pharmacol*, 2001) — **Minor omission.** Single-dose crossover in 24 healthy volunteers; cetirizine 2.5/5/10 mg showed no cognitive/psychomotor impairment vs placebo up to 6 h (promethazine 25 mg impaired tests). Acute testing does not exclude individual sedation in chronic or older/renally impaired patients.

### 3. Clinical Framing, Regulatory Status & Tier Check
- **Doctor-discussion framing:** **Compliant.** Clearly framed as trial regimens for doctor discussion, not personal dosing advice.
- **Regulatory flag (`rx: true`):** Imprecise without nuance. In France (ANSM), small packs of 10 mg (7 tablets) are OTC, while larger packs (≥15 tablets) are prescription-only (Liste II); in the US, oral 10 mg is OTC and IV cetirizine is Rx/hospital-only. Qualify oral vs IV and pack-size status.
- **Longevity tier:** **Tier 4 confirmed.** PubMed returned only 8 longevity/aging/mortality hits for cetirizine, with **zero** human longevity/healthy-aging trials (e.g., PMID `32459128` highlighted desloratadine/loratadine, not cetirizine, in breast cancer survival; PMID `32871242` studied acute COVID-19 pulmonary symptoms with famotidine).

### 4. Required Edits Before Approval
1. Remove all `"from memory, unverified"` / `"mémoire, non vérifié"` placeholders and populate verified FDA/EMA/ANSM SmPC PK and renal data.
2. Add **CrCl < 10 mL/min / hemodialysis contraindication**, renal dose adjustments, and baseline eGFR/CrCl note for chronic use in older adults.
3. Add **FDA May 2025 rebound pruritus upon discontinuation** warning (cite PMID `41911848` or `27889900` plus `11528239` for hemodialysis PK).
4. Add ~3-day washout before skin prick tests, note non-blinded design of `21810005`, note the marginal pooled cetirizine+hydroxyzine finding in `24678814`, and clarify OTC vs Rx pack/route status.