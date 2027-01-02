<!-- task_key=evidence_refresh:otc:inosine_urate_precursor:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Verdict: Tier 4 CONFIRMED

No 2024–2026 randomized trial, meta-analysis, or regulatory action overturns the existing Tier 4 classification for **Inosine (urate precursor)** as an OTC supplement. Existing landmark human data remain negative for neuroprotection and bone endpoints, with a reproducible crystallopathic safety liability (nephrolithiasis).

### 1. Re-Verification of Existing Core Evidence (`current_pmids`)
- **PMID 34519802** (*JAMA* 2021, SURE-PD3, NCT02642393): Phase 3 double-blind RCT in early Parkinson's disease (n=298 randomized, 273 completed; baseline urate <5.8 mg/dL). Stopped early at prespecified interim futility analysis. MDS-UPDRS progression was 11.1 vs 9.9 pts/yr (diff +1.26, 95% CI -0.59 to 3.11; P=0.18) despite a sustained +2.03 mg/dL urate increase (+44%, P<.001). Overall SAEs were lower (7.4 vs 13.1/100 patient-yrs), but **kidney stones rose 5-fold (7.0 vs 1.4/100 patient-yrs)**.
- **PMID 24366103** (*JAMA Neurol* 2014, SURE-PD): Phase 2 dose-ranging RCT (n=75) confirming serum and CSF urate elevation and feasibility.
- **PMID 36840949** (*Muscle Nerve* 2023, SURE-ALS2): 20-week safety RCT in ALS (n=14 inosine vs n=9 placebo; mean urate 5.68–6.82 mg/dL). Tolerability 71% vs 67%; renal TEAEs in 3 (21%) and treatment-related **nephrolithiasis in 2 (14%, 1 severe)**. No ALSFRS-R benefit (P=0.69).
- **PMID 33586367** (*Arthritis Rheumatol* 2021): 6-month RCT in 120 postmenopausal women (+2.2 mg/dL urate, P<0.0001). Null on PINP, β-CTX, and BMD; AEs/SAEs similar.
- **PMID 35902652** (*Sci Rep* 2022): Secondary cardiometabolic and kidney-function marker analysis from the same 120-woman 6-month RCT.

### 2. Triage of Pre-Fetched 2026 PubMed Watch Hits
All 8 pre-fetched records (**43235414**, **43222144**, **43208979**, **43206681**, **43201383**, **43195985**, **43186299**, **43154743**) are **excluded from `new_pmids`** because none evaluate oral inosine supplementation in humans (they cover tDCS CSF metabolomics in PD, lamb gut microbiota, phage deoxyinosine DNA, plant rhizosphere metabolism, A-to-I toxicity patterns, long-term care frailty microbiome, fermented sea bass, and probiotic hydrogel capsules).

### 3. Newly Verified Live NCBI PubMed References (Added to `new_pmids`)
- **PMID 38039425** (*Mol Nutr Food Res* 2024): Single-dose 500 mg oral inosine loading in 35 male volunteers (180-min sampling). Higher baseline eGFR—not baseline hyperuricemia—predicted greater serum urate rise (P=0.047) alongside higher xanthine/xanthine oxidase (XOD) levels (P<0.01), highlighting renal-function heterogeneity in urate response.
- **PMID 38598538** (*Nutr Rev* 2025): Narrative review synthesizing inosine biology across metabolic, cardiovascular, oncologic, and neurodegenerative diseases (no new efficacy meta-analysis).
- **PMID 39267574** (*Cancer Med* 2024, NCT05809336): Single-center open-label Phase 2 RCT in 172 patients with advanced solid tumors (oral inosine 0.2 g TID + PD-1/PD-L1 inhibitor vs control). Primary endpoint ORR was non-significant (26.7% vs 15.1%, P=0.061); secondary median PFS 7.00 vs 4.40 mo (HR 0.63, P=0.011); OS HR 1.05 (P=0.874); Grade 3–4 AEs 29% vs 36%. Oncology adjunct only; does not alter healthy-aging/neuroprotection rating.

### 4. Other Verified 2025–2026 Hits Noted (Not Added to Core Card)
- **PMID 41551305** (*Front Neurol* 2025, NCT04631484): Single-blind RCT (n=166 mild TBI) of an **IV 4-drug combination** (inosine + nicotinamide + riboflavin + succinic acid) stopped early for GOS-E complete recovery (73% vs 30%; OR 6.53). Excluded from oral monotherapy claims due to IV route and multi-agent confounding.
- **PMID 41202661** (*Clin Nutr* 2025, NCT00107744): Observational associations of *endogenous* plasma inosine with HDL-C/TG (not supplementation).
- **PMID 41844569** (*Cell Discov* 2026): Preclinical/mechanistic RBC 2,3-BPG–PNP oxygen-release study.

### Safety & Regulatory Status
No new 2024–2026 FDA/EFSA approvals or new safety bans were identified; nephrolithiasis/urolithiasis and gout risk remain the key constraints on oral urate-elevating dosing. **Verdict: `CONFIRMED` at Tier 4.**

```json
{
  "new_pmids": [
    "38039425",
    "38598538",
    "39267574"
  ]
}
```