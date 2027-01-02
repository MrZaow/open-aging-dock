<!-- task_key=evidence_refresh:otc:inositol_stabilized_arginine_silicate_asi_nitros:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Inositol-Stabilized Arginine Silicate (ASI, Nitrosigine®)

**Verdict: `CONFIRMED` (Tier 3 retained)**

Because the pre-fetched NCBI PubMed request returned HTTP 429, this refresh combined Europe PMC REST searches (2022–2027, covering `"inositol-stabilized arginine silicate"`, `"arginine-silicate-inositol"`, `"arginine silicate inositol"`, `"bonded arginine silicate"`, `"Nitrosigine"`, and `"nooLVL"`), targeted web checks for 2024–2026 clinical trials and FDA/EFSA safety alerts, and live NCBI PubMed `esummary.fcgi` verification for every numeric PMID cited below.

#### 1. Baseline Evidence Verification (`current_pmids`, all live-verified)
The 8 indexed baseline PMIDs remain accurate and represent all foundational human evidence for ASI/Nitrosigine®:
- **PK/safety & vasodilation:** `26504409` (*Clin Pharmacol* 2015), `32093766` (*J Int Soc Sports Nutr* 2020, acute Nitrosigine® vs. citrulline malate RCT).
- **Cognition & esports RCTs:** `27869715` (*Nutrients* 2016), `31581523` (*Nutrients* 2019), `34836014` (*Nutrients* 2021, gamer cognition/executive function), `34959823` (*Nutrients* 2021, acute cognition in healthy adults).
- **Existing systematic review:** `41424341` (*J Int Soc Sports Nutr* 2026, epub Dec 2025; Huang et al., 13 esports nutrition RCTs, mostly caffeine with ASI+I included).
- **Class safety benchmark:** `16391217` (*JAMA* 2006, VINTAGE MI RCT demonstrating caution for L-arginine in acute myocardial infarction).

#### 2. New 2024–2026 Human Literature
- **Newly added (`new_pmids`): `42028821`** — Yao et al., *J Int Soc Sports Nutr* 2026;23(1):2663363 (epub 2026-04-24; `doi:10.1080/15502783.2026.2663363`). Three-level meta-analysis of 13 esports nutrition RCTs (searched through Jan 25, 2026). Overall pooled esports performance improved (Hedges' g = 0.92; processing speed g = 1.18; executive function g = 1.06), but **GRADE certainty is mostly "low" to "moderate"**, the pool is heavily dominated by caffeine and heterogeneous nootropics, and **no ASI-specific pooled effect size** is reported. Importantly, review of PMC full text (`PMC13112869`) revealed a **Table 1 extraction error**: while it correctly includes Sowinski et al. 2021 (`34836014`, 1.6 g nooLVL), it misattributes `Leonard et al., 2023` (*Nutrients* 2023;15(8):1918, `doi:10.3390/nu15081918` — actually fucoxanthin-containing microalgae extract + guarana) to 1.6 g nooLVL (1.5 g ASI + 100 mg inositol).
- **No new 2024–2026 standalone human RCTs** of Nitrosigine® / ASI / nooLVL were identified in Europe PMC, PubMed, or sponsor/clinical news.

#### 3. Recent Preclinical Papers (Context Only — Excluded from `new_pmids`)
- **`41941063`** — Demir et al., *Biol Trace Elem Res* 2026;204(8):5966–5977 (epub 2026-04-06). Oral ASI promoted femoral fracture healing and callus maturation in rats. Preclinical only.
- **`39105860`** — Sahin et al., *Clin Exp Med* 2024;24(1):176 (Letter). Magnesium biotinate + arginine silicate complexes improved metabolic, oxidative, and neuromodulatory markers in high-fat diet-fed rats. Preclinical combination letter only.
- Additional 2024–2026 hits involve poultry/broiler/laying-hen nutrition and are non-translational for human longevity.

#### 4. Safety & Regulatory Check (2024–2026)
- No new FDA safety alerts, public health warnings, or EFSA bans were identified for ASI / Nitrosigine® at standard supplemental doses (1,500 mg/day).
- Existing regulatory status (FDA NDI notification / self-affirmed GRAS) and acute tolerability profile remain unchanged, and the post-MI / cardiovascular caution anchored by `16391217` remains appropriate.

#### 5. Rationale for Tier Confirmation
With zero new standalone human RCTs, no ASI-specific meta-analytic effect estimate, low-to-moderate GRADE certainty in `42028821`, preclinical-only 2024–2026 ASI studies, and no new human safety alerts, **Tier 3 remains accurate**.

```json
{
  "new_pmids": [
    "42028821"
  ]
}
```