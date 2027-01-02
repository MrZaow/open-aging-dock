<!-- task_key=evidence_refresh:otc:beta_lactolin_gtwy_whey_peptide:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 — OTC)

A live refresh through January 2027 across NCBI PubMed (`esearch`/`esummary`/`efetch`, 17 indexed records matching `beta-lactolin` / `β-lactolin` / `GTWY` / `Gly-Thr-Trp-Tyr`), EuropePMC (16 records for 2024–2027), and ClinicalTrials.gov API v2 (0 entries; Japanese trials use UMIN) found **no new standalone human β-lactolin RCT, withdrawal, retraction, or safety alert** beyond the trials already tracked (`39379481`, `39560119`). Tier 3 remains appropriate.

### Review of Existing Key Human Evidence
- **MCI long-term RCT (`39560119`, *Nutr Neurosci*, Jul 2025; epub Nov 2024):** 48 adults ≥50 y (MMSE-J 24–28, CDR 0.5) received 1.8 mg/day β-lactolin or placebo for 24 weeks. Primary outcomes (MMSE-J, MoCA-J) showed **no significant between-group differences**; only intra-group MoCA-J delayed recall (weeks 12/24: p=0.0256, p=0.0175) and a female-only MoCA-J subgroup (p=0.0253) reached significance. Underpowered relative to planned enrollment.
- **Mood/stress RCT (`39379481`, *Sci Rep*, Oct 2024):** 60 healthy adults aged 45–64 y with relatively low psychological health received 1.6 mg/day β-lactolin or placebo for 6 weeks. Modest between-group gains were reported for STAI trait anxiety (p=0.046), PSS subjective stress (p=0.043), SF-36 vitality/mental health, and salivary IgA. No intervention-related adverse events occurred (15 vs 10 unrelated AEs in β-lactolin vs placebo).
- **Integrated RCT analysis (`35166303`, *J Nutr Health Aging*, 2022):** Pooled 3 healthy-adult RCTs (including `31068787`, n=114, 12 weeks, UMIN000030461); cued recall reached g=0.33 (95% CI: 0.10–0.55), while total memory score was non-significant (g=0.17, 95% CI: -0.09 to 0.43).

### Newly Verified PMIDs Not in `current_pmids`
- **`42785177` (*Biochem Biophys Res Commun*, Oct 29, 2026; epub Sep 21, 2026):** Mechanistic/in vitro study (SH-SY5Y cells) identifying prohibitin 2 (PHB2) as a direct binding partner mediating GTWY's mitochondrial protective effect; PHB2 knockdown abolished protection. Supported by Kirin Holdings. Preclinical only—does not change clinical tier.
- **`41822303` (*Front Aging*, epub Feb 25, 2026):** Independent systematic review and meta-analysis (no declared COI) of 22 studies (11 RCTs, 11 observational; n=47,100). Pooled RCTs (5 trials, n=369) reported global cognition SMD=0.45 (95% CI: 0.30–0.60); observational studies showed no benefit (OR=0.95, 95% CI: 0.89–1.02). Includes β-lactolin trials (e.g., `31068787`) alongside fermented milk, oleamide cheese, and whey protein, so it does not isolate β-lactolin-specific efficacy.
- **`35319792` (*FASEB J*, Apr 2022):** Preclinical cell study showing β-lactolin improves mitochondrial function in Aβ-treated mouse hippocampal cells and a human iPSC-derived AD neuronal model (precursor to `42785177`).
- **`34497823` (*Front Nutr*, Aug 2021):** Aged-mouse study (20-month-old mice, 3 months oral β-lactolin) showing reduced microglial neuroinflammation, hippocampal atrophy, and recognition memory decline (Kirin-affiliated).

### Limitations & Safety Status
- **Sponsor concentration:** Nearly all direct β-lactolin RCTs, pooled analyses, and mechanistic studies involve Kirin Holdings authors, funding, or patents. Independent replication isolating GTWY remains lacking.
- **Safety / alerts:** No retractions, errata, or serious adverse-event signals were found in PubMed or EuropePMC (including full-text review of `39379481` / PMC11461648). Note: external web search was unavailable due to a transient quota error, so regulatory review was limited to PubMed, EuropePMC, and ClinicalTrials.gov records (no EFSA/FDA alert articles indexed there).
- **Rationale:** Null between-group MCI primary outcomes, modest sponsor-run healthy-adult RCT effects, and absence of independent GTWY-only replication support retaining **Tier 3**.

```json
{
  "new_pmids": [
    "42785177",
    "41822303",
    "34497823",
    "35319792"
  ]
}
```