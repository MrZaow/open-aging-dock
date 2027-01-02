<!-- task_key=generics_red_team:famotidine_h2 | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: `famotidine_h2` (Tier 4, Rx)

**Reviewer:** independent OpenAgingLab red-team node (`redteam-antigravity-01`, distinct from `agent-57cc8c`)
**Verdict:** `REJECT` (revision required for publication readiness — **Tier 4 placement and doctor-discussion framing are valid; all 6 staged PMIDs are genuine**)

## 1. PMID Verification (Live NCBI PubMed `efetch.fcgi`)

All 6 staged PMIDs resolve and match the cited topic:

- **37327698** (2023, *J Psychosom Res*, RCT; IRCT20090117001556N138) — **Valid, minor imprecision.** Confirms n=50 post-COVID-19 adults (MMSE ≤23 or MoCA ≤22), famotidine 40 mg twice daily vs placebo for 12 weeks, higher MMSE (wk 6 p=0.014; wk 12 p<0.001) and MoCA (wk 6 p=0.001; wk 12 p<0.001), plus HAM-D/HAM-A improvements, with no adverse-effect frequency difference. *Fix:* abstract does **not** state single-centre (`monocentrique`) or age distribution; soften unless verified from full text.
- **23764683** (2013, *J Clin Psychopharmacol*, RCT) — **Valid, minor omission.** Confirms n=30 treatment-resistant schizophrenia (100 mg twice daily n=16 vs placebo n=14, 4 weeks) and non-significant primary SANS change (−5.3 vs +0.2, P=0.134). *Note:* secondary PANSS Total, General subscore, and CGI improved significantly (P<0.05) with no significant adverse effects; mention briefly for balance.
- **25321187** (2015, *Pharmacopsychiatry*, Meta-Analysis) — **Valid.** Confirms 8 double-blind RCTs (n=418; famotidine: 3 RCTs, n=74; nizatidine: 4, n=292; ranitidine: 1, n=52) with no overall symptom improvement vs placebo.
- **28153970** (2017, *Perit Dial Int*, Case Report/Review) — **Valid, minor wording.** Single peritoneal dialysis/ESRD case of famotidine-induced delirium highlighting dose adjustment. Change plural "cases" (`Des cas`) to singular when referring solely to this report.
- **27520327** (2017, *J Pharm Pract*, Review) — **Valid.** Confirms PPIs carry higher risk than H2RAs and no evidence supports extended H2RA monotherapy causing vitamin B12 deficiency.
- **1358279** (1992, *Ann Pharmacother*, Comparative Study) — **Valid.** Confirms reduced food-bound B12 absorption via acid suppression, especially with poor stores or >2 years continuous use. PubMed indexes it as *Comparative Study* rather than *Review* (abstract is review-style).

## 2. Clinical Framing & Tier Assessment

- **Doctor-discussion framing:** **PASS.** Explicitly flags off-label longevity use, sets `rx: true`, labels trial regimens (40 mg BID, 100 mg BID) as non-recommendations, and directs all decisions to a physician.
- **Tier 4 classification:** **PASS.** No human longevity, mortality, or biological-age RCT exists. Additional PubMed checks reinforce Tier 4:
  - **PMID 42697072** (2026 Oct, *EBioMedicine*, federated EHR target trial emulation; n=122,972 discovery, n=335,506 TriNetX validation, adults ≥50 with MCI): famotidine associated with reduced MCI→ADRD progression (RR 0.64, 95% CI 0.55–0.74). Observational and hypothesis-generating only — keep Tier 4, but worth adding to `human_evidence`.
  - **PMID 34735523** (2021, *PLoS One*, meta-analysis of 4 observational inpatient COVID-19 studies, n=46,435): no significant mortality reduction (HR 0.67, 95% CI 0.26–1.73; OR 0.79, 95% CI 0.19–3.34).
  - **PMID 39317263** (2025, *Behav Brain Res*): AlCl3-induced AD rat model (preclinical only).

## 3. Blocking Defects (Safety, Contraindications, PK, Monitoring)

1. **Unverified draft placeholders in public-facing copy:** Both FR and EN fields publish `(mémoire, non vérifié)` / `(memory, not verified)` inside `safety` (hypersensitivity contraindication) and `pk_liver` (renal elimination / half-life / hepatic data). Unverified internal audit notes must not ship to users.
2. **Missing FDA-labeled QT prolongation warning & renal threshold:** Per FDA prescribing information (famotidine tablets / Pepcid), moderate-to-severe renal impairment (**CrCl <60 mL/min**; AUC ≥2-fold moderate, ≥5-fold severe) carries warnings for **QT interval prolongation** and **CNS adverse reactions** (confusion, delirium, hallucinations, lethargy, seizures) if doses are not adjusted. Add CrCl <60 mL/min threshold, QT warning (and ECG/electrolyte discussion when renal impairment or QT-prolonging co-medications exist), and verify **serious hypersensitivity (e.g., anaphylaxis) to famotidine or other H2RAs** as the formal contraindication.
3. **Incomplete/unverified PK & hepatic section:** Replace placeholder text using **PMID 1764869** (1991, *Clin Pharmacokinet*): elimination half-life **2–4 h** normal (FDA label: ~2.5–3.5 h; >20 h in severe renal impairment/anuria); **~70% excreted unchanged in urine** (glomerular filtration + tubular secretion; FDA label 65–70% renal, 30–35% metabolic); reduced clearance in elderly and renal insufficiency; **not meaningfully cleared by haemodialysis, peritoneal dialysis, or haemofiltration**; cirrhosis does not appear to alter disposition unless severe renal insufficiency coexists; low protein binding (15–22%), oral bioavailability 40–50%, minimal CYP interaction, and antacids reduce absorption by 20–30%.
4. **Delirium nuance (2026 data):** **PMID 43127653** (2026, *J Intensive Care*, ICU target trial emulation; MIMIC-IV n=11,885, eICU-CRD n=8,035) found heterogeneous delirium risk for PPI vs famotidine (RR 0.86 [0.80–0.91] with negative-control confounding vs RR 0.97 [0.91–1.12]); lower famotidine dose (≤20 vs ≥40 mg/d) did not clearly lower detected delirium (OR 0.94, 0.75–1.16).

## Required Fixes for Re-Submission

Remove all `(mémoire, non vérifié)` / `(memory, not verified)` text; verify serious hypersensitivity contraindication; add FDA QT-prolongation/CNS warning and CrCl <60 mL/min threshold (+ ECG discussion when relevant); populate PK/hepatic/dialysis facts with **PMID 1764869**; fix minor wording on **37327698**, **23764683**, and **28153970**; and optionally add **PMID 42697072**, **34735523**, and **43127653** while keeping **Tier 4**.