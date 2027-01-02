<!-- task_key=evidence_refresh:otc:monoacylglycerol_omega_3_mag_epa_dha:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict Rationale — Tier 2 Confirmed

A live NCBI PubMed refresh (bypassing the pre-fetch HTTP 429) plus targeted regulatory web checks through 2026 confirm that **Tier 2** remains appropriate for **Monoacylglycerol Omega-3 (MAG-EPA/DHA)** as an OTC bioavailability-enhanced omega-3 formulation. No new hard-endpoint cardiovascular, longevity, or head-to-head outcome RCT specifically testing the MAG form justifies an upgrade to Tier 1, and no MAG-specific safety alert warrants a downgrade.

### Status of Current Reference Set

Existing `current_pmids` already cover both core MAG bioavailability evidence and the latest class-level safety meta-analyses:
- **Human PK/bioavailability**: PMID `33011737` (2021, *Eur J Clin Nutr*; n=20 crossover, 3 g single dose) showed 3x EPA and 2.5x DHA peak plasma concentrations vs ethyl ester (EE), and PMID `32272659` (2020, *Nutrients*) showed superior absorption of OM3-sn-1(3)-MAG (2.9 g/d) vs EE (3.1 g/d) and parity with free fatty acids (3.2 g/d).
- **Class-level safety (already tracked)**:
  - **Bleeding risk** — PMID `38742535` (May 2024, *J Am Heart Assoc*; 11 RCTs, n=120,643) found no overall bleeding increase (RR 1.09, 95% CI 0.91–1.31, p=0.34). Prespecified high-dose purified EPA increased relative bleeding risk by 50% (+0.6% absolute risk; dose-dependent risk difference 0.24, 95% CI 0.05–0.43, p=0.02), without significant interaction from background antiplatelet therapy (p=0.056).
  - **Atrial fibrillation (AF)** — PMID `42517224` (Aug 2026, *Circ Arrhythm Electrophysiol*; 35 RCTs, 37 data sets, n=114,592; >=500 mg/d for >=12 months) found excess new-onset AF *only* in high-CVD-risk patients receiving >1,500 mg/d EPA/DHA (OR 1.43, 95% CI 1.14–1.79; absolute risk difference 0.8%, 0.40%–1.1%), whereas high-risk/low-dose (OR 1.07), low-risk/low-dose (OR 1.06), and low-risk/high-dose (OR 1.03) strata were non-significant.

### Newly Verified PubMed Evidence (Added via `new_pmids`)

- **PMID `38519581`** (Mar 2024, *Commun Med (Lond)* 4(1):56; Robitaille et al., NCT02333435): Phase IIb double-blind placebo-controlled RCT in 130 men with GG>=2 prostate cancer (n=65 MAG-EPA 3 g/d vs n=65 placebo for 7 weeks [range 4–10] pre-prostatectomy). Prostate-tissue EPA was **4-fold higher** with MAG-EPA than placebo, confirming tissue delivery, yet the primary endpoint (tumor nuclear Ki-67 proliferation) was **null** (3.10% vs 2.85%, p=0.64). Only IL-7 among 27 plasma cytokines increased (p=0.026).
- **PMID `38654015`** (Apr 2024, *Nat Commun* 15(1):3431; Lachance et al.): Translational human/murine study suggesting MAG-EPA modulated gut microbiome–prostate cancer crosstalk, reducing tumor growth in mice and cancer upgrading in pre-prostatectomy patients in correlation with lower gut *Ruminococcaceae* and fecal butyrate levels. Exploratory rather than practice-changing.
- **PMID `41338948`** (Dec 2025, *Asia Pac J Clin Nutr* 34(6):897–904; Sinclair & Li): Literature review of 21 postprandial studies (36 treatments across TAG, MAG, FFA, EE, emulsified EE, and whole foods). Overall, 65% of treatments exhibited AUC CV >50%, underscoring substantial inter-individual absorption variability independent of lipid structure.
- **PMID `37787025`** (Oct 2023, *Cancer Med* 12(19):20163–20176; Savard et al.): Secondary analysis of the Phase IIb trial (n=130, 3.75 g/d MAG-EPA vs high-oleic sunflower oil placebo for 1 year post-prostatectomy, started 4–10 weeks pre-op). MAG-EPA showed no advantage over placebo on HADS-depression or anxiety, fear of recurrence, insomnia, fatigue, or FACT-Cog perceived cognitive scores.

### Other 2024–2026 Screening & Regulatory Watch

Remaining 2024–2026 PubMed matches for MAG-EPA/DHA/monoglyceride omega-3 were predominantly *in vitro* digestion, enzymatic synthesis, oleogel/food-tech, or non-MAG formulation papers (e.g., algae oil soymilk, rTG dry-eye trials). Web regulatory checks identified **no targeted FDA or EFSA safety alerts** directed specifically at MAG-EPA, MAG-DHA, or MaxSimil. Keep dosing cautions aligned with class-level omega-3 AF (>1,500 mg/d in high-CVD-risk adults) and high-dose purified EPA bleeding monitoring.

```json
{
  "new_pmids": [
    "38519581",
    "38654015",
    "41338948",
    "37787025"
  ]
}
```