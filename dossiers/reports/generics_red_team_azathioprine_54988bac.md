<!-- task_key=generics_red_team:azathioprine | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Verdict: `REJECT` (as staged — revise & re-stage; keep Tier 4 & `rx: true`)

Independent Red-Team review completed against live NCBI PubMed (`esearch` / `esummary` / `efetch`). Do **not** drop `azathioprine` from the atlas or promote its tier: **`tier: 4`**, **`rx: true`**, and the conclusion that there is zero human longevity evidence are fully confirmed. However, the entry should **not** be published verbatim while draft `(mémoire, non vérifié)` / `(memory, not verified; not read in the cited abstracts)` annotations remain in user-facing text and major contraindications/safety risks lack verified citations.

### 1. Tier & Longevity Evidence Check
- Targeted PubMed search for `azathioprine` + longevity / healthy aging / biological age / epigenetic clock / healthspan / lifespan (trials or human studies) returned 2 irrelevant hits (`27587201`, belimumab SLE review; `20923998`, mouse *Msh2* carcinogenesis).
- **Tier 4 confirmed** (definitely not Tier 2 or Tier 3).

### 2. Staged PMID & Data Audit (5/5 Valid, Exact Match)
- **PMID 19837455** (*Lancet* 2009, CESAME cohort, n=19,486 IBD, median follow-up 35 mo IQR 29–40): 23 new lymphoproliferative disorders (1 Hodgkin, 22 non-Hodgkin); 0.90 vs 0.26 per 1000 patient-years; adjusted HR **5.28 (95% CI 2.01–13.9, p=0.0007)**. Exact match.
- **PMID 33992207** (*J Clin Neurosci* 2021, MG meta-analysis, 5 studies, 1,650 AZA vs 2,481 non-AZA): fixed-effects **OR 1.09 (95% CI 0.86–1.38, p=0.46)**. Exact match. *Polish:* note all 5 studies had risk-of-bias concerns.
- **PMID 39651635** (*Cochrane Database Syst Rev* 2024, MS, 14 studies: 8 RCTs n=1,076, 6 NRSIs n=1,029): vs interferon beta, SAEs **RR 6.64 (95% CI 0.35–126.27; 1 RCT, n=148; low certainty)**; GI events RR 5.30 (0.15–185.57; very low certainty); relapses RR 0.61 (0.43–0.86; low certainty). Accurate phrasing; *polish:* cite the wide CI to show imprecision.
- **PMID 40154965** (*BMJ Open Gastroenterol* 2025, AIH meta-analysis, 7 RCTs + 18 cohorts): pred+AZA vs pred alone death/transplant **RR 0.38 (0.22–0.65)**. Exact match. *Polish:* note MMF vs AZA showed similar biochemical response (RR 1.32, 0.73–2.38) with fewer discontinuations for AEs (RR 0.20, 0.09–0.43), and cohort ROB was moderate-to-high.
- **PMID 36640794** (*Lancet Gastroenterol Hepatol* 2023, SPARE RCT, n=207 analyzed): 2-year relapse **10% (95% CI 2–18%)** immunosuppressant withdrawal (6/69) vs **14% (4–23%)** combination (8/67) vs 36% (24–47%) infliximab withdrawal (25/71); 0 deaths/malignancies. Exact match; *polish:* note overlapping CIs.

### 3. Clinical Framing & Monitoring Check
- **Doctor-discussion framing:** PASS. Zero personal dosing advice; explicitly prescription-only and specialist-managed.
- **Monitoring list:** CBC/blood counts, liver tests, TPMT/NUDT15, infections, skin checks, and allopurinol are mentioned, **but tagged `(mémoire, non vérifié)` / `(memory, not verified)`** in `safety_fr/en` and `pk_liver_fr/en`. Unacceptable in published clinical copy.

### 4. Required Revisions Before Approval (All New PMIDs Live-Verified)
1. **Strip all `(mémoire, non vérifié)` / `(memory, not verified; not read in the cited abstracts)` tags** from `safety` and `pk_liver`.
2. **Back TPMT/NUDT15 & CBC/TDM monitoring with citations:** CPIC 2025 update (**PMID 41618934**, *Clin Pharmacol Ther* 2026 Apr) on severe myelosuppression risk with decreased/no-function alleles; scoping review of 23 international IBD guidelines (**PMID 40879507**, *Ther Drug Monit* 2026 Jun 1: TPMT 74%, TDM 65%, NUDT15 13%).
3. **Add contraindicated febuxostat interaction (alongside allopurinol):** **PMID 31885095** (*Pharmacotherapy* 2020 Feb) reports 19 myelosuppression cases (18 AZA+febuxostat, median onset 1.6 mo, 16 hospitalized, 15 needing blood products) and notes current febuxostat labeling contraindicates concomitant AZA/6-MP while allopurinol requires dose reduction.
4. **Add pancreatitis risk:** **PMID 35401955** (*Frontline Gastroenterol* 2021, 25 Crohn's RCTs): incidence **3.80%** vs 0.2% placebo / 0.5% 5-ASA (NNH 36 induction, 31 maintenance); mostly mild, no mortality.
5. **Add NMSC/SCC risk:** **PMID 41667291** (*Cancer Rep (Hoboken)* 2026 Feb, 27 studies, 21,405 organ transplant recipients): OR **1.83 (1.22–2.75)**, RR 2.09 (1.41–3.10), HR 1.12 (0.93–1.34); significant SCC increase across all 3 metrics (high heterogeneity, I² 54.6%–80.8%).
6. **Add live-vaccine warning & hepatotoxicity citations:** live vaccines can cause harm in immunosuppressed patients (**PMID 38430244**); hepatotoxicity examples include cholestatic/hypersensitivity hepatitis (**PMID 42046622**, *Cureus* 2026), veno-occlusive disease (**PMID 38265400**, *Curr Drug Saf* 2025), and delayed severe liver injury (**PMID 38302287**, *Drug Ther Bull* 2024).
7. **Official label check before re-staging:** verify hypersensitivity and pregnancy/reproductive counseling wording against the official SmPC/FDA/EMA label.