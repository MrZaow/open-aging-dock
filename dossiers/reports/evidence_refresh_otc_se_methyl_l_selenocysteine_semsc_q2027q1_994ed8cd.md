<!-- task_key=evidence_refresh:otc:se_methyl_l_selenocysteine_semsc:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Refresh Summary (90-Day Watch, through Jan 2, 2027)

- **Verdict:** **CONFIRMED** at **Tier 3** (OTC).
- **PubMed & Registry Coverage:** Live NCBI PubMed `esearch`/`esummary`/`efetch` searches across Se-methylselenocysteine / methylselenocysteine / SeMSC / SeMCys synonyms (2024–2027, 71 records in primary query + 12 in synonym query) plus ClinicalTrials.gov API v2 identified **no new confirmatory human efficacy RCTs** and **no SeMSC-specific human safety alerts or regulatory recalls** beyond the Phase Ib trial already indexed (`42589275`).
- **Existing Anchor Records Confirmed:** `42589275` (Turnbull et al., *Int J Mol Sci*, Jul 2026; Phase Ib randomized double-blind trial, n=9 metastatic cancer patients, 1,600 µg/day × 4 wk then 6,400 µg/day × 4 wk MSC vs SLM vs SS; no DLTs, grades 1–2 mainly GI AEs, wk-8 mean total plasma Se 4.14 µM for MSC vs 27.2 µM for SLM and 3.90 µM for SS, nonsignificant SEPP rise 3.74 → 5.13 mg/L), `38286852` (2024 speciation study showing MSC enters regulated Se pool), and `36698500` (2023 EFSA NDA opinion setting the adult UL at 255 µg/day total Se, LOAEL 330 µg/day from SELECT, UF 1.3) remain current and already captured.

### Newly Verified Contextual PMIDs (`new_pmids`)

1. **PMID 41781346** (Ndayishimiye et al., *J Agric Food Chem*, Mar 2026 — Review): Synthesizes 2004–2025 evidence on L-Se-MSC bioactivities, safety, preparation, and applications. Concludes it is a promising organic Se candidate for functional foods/biofortification, while explicitly noting that analytical harmonization and well-designed confirmatory human trials are still required.
2. **PMID 42581651** (Vinceti et al., *Am J Epidemiol*, Dec 2026 — SELECT Post-Intervention Analysis): Follow-up of 34,887 men aged ≥55 (341,697 person-years; Medicare through 2019, NDI through 2024) assigned 200 µg/day Se as **L-selenomethionine** (not SeMSC). Reports higher risk based on few cases for Hodgkin lymphoma, multiple myeloma, and ALS, alongside lower melanoma/colorectal cancer risk and near-null leukemia/NHL/Parkinson associations. Class-level caution only — does not directly test SeMSC, but reinforces keeping organic Se supplementation conservative in Se-replete adults.
3. **PMID 41939187** (Zhang et al., *Front Nutr*, 2026 — Animal Toxicology): 90-day Sprague-Dawley rat study. Lower doses (0.25–0.75 mg/kg bw/day) improved gut microbiota biodiversity and hematological indices, whereas 2.25 mg/kg bw/day induced irreversible hepatosplenic injury in female (not male) rats. Preclinical signal only; supports avoiding chronic supra-UL dosing.
4. **PMID 40600186** (Lü et al., *Med Rev (2021)*, Jun 2025 — Review): Reviews human selenium cancer-prevention/therapy trials; reiterates that SeMet/Se-yeast failed in Se-adequate Western populations, whereas proximal methylselenol precursors (SeMSC, methylseleninic acid) remain mechanistically distinct and lack confirmatory clinical trials.

### Additional Verified Context & Trial Registry Watch

- **Companion PD Data:** `31838377` (Evans et al., *J Trace Elem Med Biol*, 2020; companion to `30187284`, n=24, 400 µg/day × 8 wk) showed no sustained changes in VEGF-α, ER stress/UPR, or PBMC GSH, citing plasma Se below a putative ≥5 µM threshold (still not exceeded on average by MSC even at 6,400 µg/day in `42589275`).
- **Regulatory & Observational Context:** `38938408` (*EFSA J*, Jun 2024) warned that maximum authorized organic Se feed additives can push dietary intake above the 255 µg/day adult UL (without revising the UL itself). `42680316` (*Food Res Int*, Oct 2026) highlights the need for speciation-aware regulation. `40690813` (*Redox Biol*, Sep 2025; 20 cohort studies) found inverse associations between baseline Se status and all-cause (RR 0.87/SD), CV (0.89), and cancer (0.85) mortality — observational only, not SeMSC intervention evidence.
- **ClinicalTrials.gov:** `NCT04952129` (**OSCAR**, University of Auckland, PI Michael Jameson; n=56 quadruple-blind Phase I trial of 50→100 µg/day Se as SeMet vs SeMSC) completed Dec 2023 (record updated Jan 2025) with no posted results or PubMed publication yet. Prior trials (`NCT00489372`, `NCT01497431`, `NCT01611038`) remain unpublished without results; `NCT00829205` was withdrawn.

### Rationale for Maintaining Tier 3

Preclinical literature on SeMSC remained active across 2024–2026, but human evidence is still restricted to small Phase I/Ib PK/PD/safety trials and speciation studies without powered longevity, aging, or clinical-outcome RCTs. Class-level long-term organic Se safety signals (`42581651`, L-SeMet) and preclinical sex-specific toxicity at high doses (`41939187`) argue against upgrading above Tier 3 while awaiting confirmatory human trials (e.g., OSCAR publication).

```json
{
  "new_pmids": [
    "41781346",
    "42581651",
    "41939187",
    "40600186"
  ]
}
```