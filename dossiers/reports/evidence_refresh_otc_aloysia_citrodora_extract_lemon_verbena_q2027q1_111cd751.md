<!-- task_key=evidence_refresh:otc:aloysia_citrodora_extract_lemon_verbena:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Review — Lemon Verbena Extract (*Aloysia citrodora*)

**Verdict: `CONFIRMED` (Tier 3 retained)**

#### 1. Comparison Against Current Evidence Base
Initial NCBI E-utilities pre-fetch returned HTTP 429; records for 2024–2026 were retrieved via Europe PMC (MEDLINE-indexed) and all candidate new PMIDs were verified live via NCBI PubMed `esummary.fcgi`.

The existing `current_pmids` list already captures the major 2024–2026 clinical and synthesis milestones:
- **Cardiometabolic meta-analysis (`42191680`, *Nutr Diabetes*, May 2026):** Pools 11 RCTs (503 participants, 3–12 weeks) of *Lippia citriodora* extract alone or combined with *Hibiscus sabdariffa*. Significant modest reductions in body weight (−2.09 kg), BMI (−0.70 kg/m²), fat mass (−0.62%), total cholesterol (−9.06 mg/dL), SBP (−8.59 mmHg), and DBP (−3.73 mmHg), plus HDL-C (+2.10 mg/dL); no significant glycemic changes. Subgroup signals favored shorter trials (≤8 wk), metabolic syndrome, and combined formulations, underscoring the need for larger, longer independent trials.
- **Sleep synthesis (`43088491`, *Curr Issues Mol Biol*, Nov 2026):** Reviews literature through 16 Oct 2026. Confirms subjective sleep-quality gains across RCTs, while flagging modest objective effects, heterogeneity, absence of human polysomnography, limited independent replication, uncertain systemic/CNS exposure, and insufficient long-term safety data.
- **Recent RCTs already indexed:** Adult 90-day sleep trial (`38794761`, *Nutrients*, May 2024; n=71; PSQI, VAS, actigraphy, and nocturnal plasma melatonin gains) and pediatric exploratory 56-day sub-clinical ADHD trial (`40251851`, *J Psychopharmacol*, 2025; n=120, 15 mg/kg bw/d; reduced subjective energy/fatigue without cognitive impairment and no unexpected safety events).

These findings support maintaining **Tier 3** (modest, preliminary-to-moderate human evidence; insufficient for Tier 2).

#### 2. Newly Verified PMIDs Added (`new_pmids`)
- **`35011093` (*Nutrients*, 2022 Jan 4):** Missing earlier double-blind placebo-controlled 8-week RCT (+ 4-week washout) of phenylpropanoid-purified *Lippia citriodora* extract showing lower perceived stress and cortisol (persisting post-washout) and improved wearable-tracked deep/REM sleep.
- **`40565187` (*Int J Mol Sci*, 2025 Jun 14):** Preclinical mouse pentobarbital and EEG/EMG sleep study (40–160 mg/kg bw) linking extract intake to upregulated brain adenosine A1 receptor (mRNA/protein) and GABA_A (α2, β2) mRNA, with shorter latency and increased NREM/REM duration.
- **`42940235` (*Foods*, 2026 Oct 10):** European LC-MS/MS pilot monitoring of 53 tea/herbal infusion samples (primarily Portugal). Target pyrrolizidine alkaloids and *N*-oxides (PAs/PANOs) were ~2× higher in herbal infusions than in teas, with chamomile highest followed by lemon verbena.
- **`43038781` (*Food Chem*, 2026 Dec 30):** Top-down human-to-cellular aging/obesity study using a randomized placebo-controlled trial (lemon verbena, olive leaf, milk thistle) to identify circulating plasma metabolites (including verbascoside and gardoside) prior to cellular testing in senescent fibroblasts and hypertrophic adipocytes.

#### 3. Additional Screening & Regulatory / Safety Watch
- Additional verified human metabolomics work noted without adding beyond the 4-PMID cap: `43171519` (*J Agric Food Chem*, 2026 Dec 23; n=25 urinary metabolomics, 92 shared metabolites) and `39437164` (*J Agric Food Chem*, 2024 Nov 6; plasma metabolomics).
- No FDA or EFSA safety alerts, bans, Novel Food restrictions, or intrinsic hepatotoxicity warnings were identified for *Aloysia citrodora* / *Lippia citriodora*. The main actionable safety flag is **extrinsic PA/PANO contamination** in herbal infusions (`42940235`), warranting third-party contaminant testing in commercial sourcing alongside ongoing long-term safety caution (`43088491`).

```json
{
  "new_pmids": [
    "35011093",
    "40565187",
    "42940235",
    "43038781"
  ]
}
```