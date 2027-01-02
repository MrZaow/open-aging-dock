<!-- task_key=generics_red_team:d_cycloserine | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — D-Cycloserine (`d_cycloserine`, Tier 4, Rx)

**Verdict:** `APPROVE` (reviewer independent of `agent-57cc8c`; Tier 4 Rx classification is accurate, well-evidenced, and safe to publish).

### 1. Live PubMed Verification (8/8 Staged PMIDs Valid)
All 8 staged PMIDs were queried live via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi`) and match the staged French and English claims:

- **12076471** (Laake & Oeksengaard, 2002, *Cochrane Database Syst Rev*): No positive CGI effect at 6 months across tested doses (2, 10, 30, 100, 200 mg/day) in Alzheimer's disease; concludes D-cycloserine "has no place" in AD. *Minor detail:* all-cause withdrawals favored placebo at 30 mg/day (OR 2.94, 95% CI 1.52–5.70) and 100 mg/day (OR 3.23, 95% CI 1.67–6.25), though adverse-event withdrawals did not differ significantly.
- **28122091** (Mataix-Cols et al., 2017, *JAMA Psychiatry*): IPD meta-analysis (21/22 RCTs; n = 1,047/1,073) for anxiety, OCD, PTSD exposure-based CBT augmentation; small pretreatment-to-posttreatment effect `d = -0.25` (MD −3.62, 95% CI −0.81 to −6.43, P = .01). Midtreatment (`d = -0.14`, P = .32) and follow-up (`d = -0.19`, 95% CI −5.99 to 0.03, P = .05) did not show clear superiority.
- **25957940** (Ori et al., 2015, *Cochrane Database Syst Rev*): 21 RCTs (n = 788 outpatients); no evidence of difference vs placebo in adults at endpoint (RR 1.10, 95% CI 0.89–1.34, n = 449, low-quality evidence) or 1–12 month follow-up (RR 1.08, 95% CI 0.90–1.31, n = 383), nor in youth.
- **33439362** (Kuppili et al., 2021, *J Neural Transm*): 7 parallel RCTs (pooled N = 413) in schizophrenia; no significant efficacy on negative (SMD −0.32, 95% CI −0.75 to 0.11), cognitive (SMD −0.05, 95% CI −0.91 to 0.81), or positive symptoms (SMD −0.08, 95% CI −0.37 to 0.20).
- **36223114** (Cole et al., 2022, *JAMA Psychiatry*): Single-site 4-week RCT (n = 50 MDD, NCT03937596); 100 mg/day + iTBS for 2 weeks then iTBS alone for 2 weeks; MADRS MD −6.15 (Hedges g = 0.99), response 73.9% vs 29.3%, remission 39.1% vs 4.2%, no SAEs. Baseline screening required normal CBC, electrolytes, LFTs, and creatinine.
- **23174090** (Heresco-Levy et al., 2013, *Int J Neuropsychopharmacol*): 6-week add-on RCT in 26 TRD patients titrated up to 1000 mg/day; HAMD p = 0.005, ≥50% reduction 54% vs 15% (p = 0.039). Small sample needing replication.
- **23735593** (Hwang et al., 2013, *Int J Tuberc Lung Dis*): MDR-TB safety meta-analysis (27 studies, n = 2,164); pooled ADR frequencies: 9.1% any ADR, 5.7% psychiatric, 1.1% CNS-related. Valid, currently **omitted from `refs`**.
- **10080566** (Tsai et al., 1999, *Am J Psychiatry*): 17-patient AD 3-phase crossover RCT (50 and 100 mg/day); +3.0-point ADAS-Cog improvement at 100 mg/day. Matches the staged "small trial (17 patients)" claim, currently **omitted from `refs`**.

### 2. FDA Label, PK & Monitoring Verification
All US prescribing information claims (cycloserine / Seromycin label) check out accurately:
- **Contraindications:** hypersensitivity, epilepsy, depression, severe anxiety or psychosis, severe renal insufficiency, excessive alcohol use — exact match.
- **Serious risks & interactions:** convulsions, confusion, psychosis (with possible suicidal tendencies), depression, coma, sudden congestive heart failure at 1–1.5 g/day; alcohol, isoniazid (CNS effects), ethionamide (potentiated neurotoxicity) — exact match.
- **PK & liver:** oral absorption peaking at 4–8 hours; ~65% recovered *unchanged* in urine within 72 hours, remainder metabolized to unknown substances; renal impairment elevates toxicity risk; elevated transaminases reported especially with pre-existing liver disease (LiverTox notes low intrinsic hepatotoxic potential alone vs co-prescribed TB agents).
- **Monitoring:** renal function, hematology (rare megaloblastic/sideroblastic anemia, B12/folate deficiency with TB regimens), LFTs, and blood level kept **<30 µg/mL**.

### 3. Clinical Framing & Recent Literature Context
- **Doctor-only Rx boundary:** `rx: true`, Tier 4, explicit anti-longevity verdict, trial regimens clearly flagged as *not recommendations*, and depression trials explicitly flagged as running against the US label contraindication. Strong FR/EN parity.
- **Pre-fetched 2026–2027 literature** reinforces Tier 4 status: NRX-101 pairs high-dose DCS with lurasidone specifically to offset DCS psychosis risk in bipolar depression with acute suicidality (**42251640**, **42166622**); schizophrenia efficacy remains mixed (**42530139**); IV ketamine pharmacological augmentation meta-analysis (incl. DCS) shows no added benefit at primary endpoints (**42863798**). No human longevity trials identified.

### 4. Non-Blocking Editorial Refinements
1. Add **23735593** and **10080566** to `refs` (8/8 link parity) and cite MDR-TB pooled psychiatric/CNS ADR rates (5.7% / 1.1%) in `safety`.
2. Specify FDA label **at-least-weekly blood-level monitoring** when renal function is reduced or dose exceeds **500 mg/day** (directly relevant to 1000 mg/day depression trials).
3. Note "recovered *unchanged*" for the 65% / 72 h urinary figure, Cochrane 2002 excess all-cause withdrawals (30 and 100 mg/day), pregnancy/lactation status, and that while the FDA label states pyridoxine (B6) prevention of CNS toxicity is unproven, TB guidelines commonly co-prescribe it.