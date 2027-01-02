<!-- task_key=evidence_refresh:otc:glucoraphanin_myrosinase_complex:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Refresh — Glucoraphanin-Myrosinase Complex (Q1 2027)

**Verdict: CONFIRMED (Tier 2 unchanged)**

Because the pre-fetched PubMed feed returned HTTP 429, live queries were executed directly against NCBI E-utilities (`esearch`, `esummary`, `efetch`) covering 2024–2026 publications on glucoraphanin, myrosinase, sulforaphane RCTs/meta-analyses, and safety/thyroid/hepatotoxicity terms, supplemented by web regulatory screening.

#### 1. Formulation & Baseline Evidence Check
The core pharmacokinetic and metabolic anchors in `current_pmids` remain up to date, including the landmark **Mastaloudis et al. 2026** randomized crossover trial (`PMID 41692762`), which showed mustard-seed exogenous myrosinase roughly doubled sulforaphane bioavailability (39.8 ± 3.1% vs 18.6 ± 3.1%), and **Dwibedi et al. 2025** (`PMID 39929977`), which missed its prespecified prediabetes fasting-glucose primary endpoint (−0.3 mmol/L) while showing a modest overall reduction (−0.2 mmol/L, p=0.04) and gut-microbiota-dependent responder effects. No later 2026 human PK trial superseded `PMID 41692762` (subsequent 2026 `glucoraphanin + myrosinase` hits were preclinical, in vitro, food-processing, or review articles).

#### 2. Key Newly Identified Human Clinical Evidence (Not in Current PMIDs)
- **Null Glycemic Multicenter RCT (`PMID 42641715`, *J Ren Nutr*, Aug 2026):** Double-blind placebo-controlled trial in adults with T2D and CKD stages 3b–4 (n=99 randomized, 91 completed; mean age 74 ± 7 y; eGFR 28 ± 7 mL/min/1.73 m²) given incremental broccoli sprout extract (50–150 μmol/day) for 12 weeks (+8 wk follow-up). **No significant differences** vs placebo in fasting glucose, insulin, or HbA1c at 13 or 21 weeks (ITT or PP). Reinforces caution against broad glycemic claims.
- **42-Month Cognitive Pilot RCT (`PMID 41669080`, *Front Nutr*, epub Jan 2026):** Double-blind trial of 30 mg/day glucoraphanin vs placebo in 26 older adults (63–90 y; 19 completed: 10 GLR, 9 placebo) with memory impairment/MCI. LMM group × time favored GLR for Memory Performance Index (p=0.012), immediate recall (p<0.001), delayed free recall (p=0.012), and MCI subgroup (p=0.029); however, the 42-month endpoint was marginal (p=0.079) and cognitive conversion/reversion rates did not differ. No severe intervention-related adverse events.
- **12-Month Chemoprevention Biomarker RCT (`PMID 40041932`, *Cancer Prev Res*, Jun 2025; NCT03232138):** Former smokers (n=43 randomized, 37 completed) given ~95 μmol/day potential sulforaphane for 12 months. No change in bronchial histopathology or caspase-3/TUNEL, **but** reduced Ki-67 (−20% vs +65% placebo, p=0.014; 3+ high-density −44% vs +71%, p=0.004), correlated with sulforaphane bioavailability (p for trend=0.019). No severe adverse events.
- **Schizophrenia Meta-Analysis (`PMID 41184790`, *BMC Psychiatry*, Nov 2025):** 4 sulforaphane RCTs (n=369). No PANSS total/positive benefit; modest transient 12-week negative-symptom improvement (MD −1.06, p=0.02, lost at latest follow-up), lower general psychopathology (MD −1.5, p=0.02), lower LDL/triglycerides/cholesterol, and lower discontinuation (RR 0.68, p=0.02). Broadly echoed by the Sept 2026 Nrf2-activator review (`PMID 42154264`, 16 RCTs, 4 sulforaphane).

**Additional 2025–2026 Context:** An ASD meta-analysis (`PMID 41275316`, 6 RCTs, n=333) reported lower SRS scores without excess adverse events. Three small 2026 trials were null on their main outcomes: eccentric muscle recovery using hot-water-reconstituted broccoli powder (`PMID 41754227`, n=15), NAFLD liver enzymes with 1,000 mg/day BSE ± Pilates (`PMID 42228225`, n=32), and Nrf2 transcripts in circulating sEVs (`PMID 41603376`, n=9).

#### 3. Safety & Regulatory Watch
No new EFSA or FDA safety alerts, hepatotoxicity reports, or thyroid-toxicity signals surfaced for 2024–2026. Consistent with `PMID 30735751`, a PRISMA systematic review (`PMID 38612798`, *Int J Mol Sci*, Apr 2024; 123 studies) concluded that brassica consumption/extracts pose no adverse thyroid effects in humans when iodine intake is adequate. Serious adverse events were absent across the newly identified 12- to 42-month RCTs.

#### 4. Tier Rationale
Neither an upgrade to Tier 1 (lack of large, positive Phase III clinical-endpoint trials; mixed glycemic replication in `PMID 42641715`) nor a downgrade to Tier 3 (consistent PK efficacy, favorable biomarker/pilot signals, benign multi-year safety) is warranted. Adding `42641715`, `41669080`, `40041932`, and `41184790` keeps the Tier 2 record balanced and current.

```json
{
  "new_pmids": [
    "42641715",
    "41669080",
    "40041932",
    "41184790"
  ]
}
```