<!-- task_key=evidence_refresh:otc:anhydrous_enol_oxaloacetate_oaa:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 — Emerging / Mixed Human Evidence)

A live NCBI PubMed refresh (`esearch`, `esummary`, `efetch` through 2026-12) and regulatory safety check confirm that **Tier 3 remains appropriate** for Anhydrous Enol-Oxaloacetate (OAA). All three pre-fetched 2024–2026 human clinical studies—plus the 2025 RESTORE ME secondary analysis—are already indexed in `current_pmids`, and no new independent Phase III RCTs, positive human aging/longevity trials, or FDA/EFSA safety alerts were identified.

### Review of Already-Indexed Evidence
- **RESTORE ME — ME/CFS RCT (PMID `39664752`, 2024, *Front Neurol*, NCT05273372):** 82 adults randomized to 2,000 mg/day OAA vs control for 3 months. Fatigue fell >25% from baseline vs ~10% (NS) in control (intergroup p=0.0039); 40.5% were "enhanced responders" (63% avg reduction). Funded by Terra Biological LLC, with lead author COI.
- **RESTORE ME secondary analysis (PMID `41132887`, 2025, *Front Neurol*):** Cognitive scores favored OAA at day 60 (p=0.034) and UP Time at day 30 (p=0.044), but day-90 responder group differences were not statistically significant (p=0.10).
- **REGAIN — Long COVID RCT (PMID `40757370`, 2025, *Front Neurosci*):** 69 adults randomized to 2,000 mg/day OAA vs control for 42 days. **Missed its primary CFQ fatigue endpoint**; secondary/exploratory DSQ-SF symptom burden (day 21) and cognitive scores favored OAA, with good tolerability. Terra Biological LLC funded the trial (author COI).
- **Breast cancer CRCI Phase II (PMID `42948761`, Jan 2026, *JCO Oncol Adv*):** Single-arm trial, 500 mg orally BID × 8 weeks (18 enrolled, 16 completed). Mean FACT-Cog PCI improved +26.4 points (p<0.0001) alongside total/mental fatigue (p<0.0001) and physical function (p=0.0003). GI adverse events led to 2 discontinuations; no SAEs. Requires placebo-controlled RCT confirmation.
- **Earlier & Longevity Baseline:** PMS cross-over trial (PMID `32206660`, 2020; n=48, 2×100 mg OAA + 150 mg vitamin C), Alzheimer's Phase I target engagement (PMID `32715609`, 2021; FDG-PET and glutathione gains at 1,000 mg BID, no cognitive gain), AD PK study (PMID `27051598`, 2016; n=6), and **negative NIA ITP mouse lifespan data** (PMID `22451473`, 2013).

### Newly Verified PubMed Additions (`new_pmids`)
1. **PMID `39940333` (Jan 2025, *Nutrients*, PRISMA Systematic Review):** Synthesizes 14 ME/CFS supplement studies (N=809). Lists oxaloacetate among interventions with significant fatigue reductions, while emphasizing high risk of bias (RoB-2/ROBINS-I), small sample sizes, and missing data that preclude firm clinical conclusions. Directly reinforces Tier 3.
2. **PMID `42664297` (Aug 2026, *PLoS Biol*, mechanistic, no COI):** In *C. elegans* and mammalian cells, aberrant endogenous OAA accumulation (via PCK-1/PCK-2 mutation or mitochondrial GOT2 depletion) binds MIC19/CHCH-3 and disrupts MIC60-dependent cristae remodeling, damaging mitochondria. Not a human oral supplementation toxicity signal, but a notable biological caveat against assuming high-dose intramitochondrial OAA is unconditionally benign.
3. **PMID `42370956` (Aug 2026, *Am J Physiol Cell Physiol*, review, no COI):** Details OAA's potent inhibition of succinate dehydrogenase (SDH) regulated by membrane potential (ΔΨ) and NADH/NAD+ redox state, and impaired SDH flux after GOT2 deletion.
4. **PMID `35764955` (Jun 2022, *J Transl Med*, Terra Biological funded):** Open-label, non-randomized dose-escalation study (n=76 ME/CFS, n=43 Long COVID, 6 weeks vs historical placebo) preceding RESTORE ME and REGAIN.

*(Additional verified preclinical context not added to `new_pmids`: PMID `41773066`, May 2026, *Diabetes Obes Metab* — IP OAA mouse DKD model via PHD2/HIF-1α.)*

### Safety & Regulatory Watch
- No FDA safety alerts, recalls, or EFSA safety bans specifically targeting anhydrous enol-oxaloacetate were identified.
- Across human trials, GI upset is the most common limiting AE (2/18 discontinuations in `42948761`), with no SAEs reported.
- Key evidence limitations remain: heavy commercial sponsor concentration (Terra Biological LLC) across fatigue trials, negative primary endpoint in REGAIN, single-arm CRCI data, no positive longevity endpoint, and theoretical 2026 mitochondrial/SDH mechanistic cautions.

### Recommendation
Maintain **Tier 3** (`CONFIRMED`) and append the 4 newly verified PMIDs (`39940333`, `42664297`, `42370956`, `35764955`). Re-evaluate if a randomized placebo-controlled follow-up to the breast cancer CRCI study or an independent ME/CFS/Long COVID Phase III RCT publishes.

```json
{
  "new_pmids": [
    "39940333",
    "42664297",
    "42370956",
    "35764955"
  ]
}
```