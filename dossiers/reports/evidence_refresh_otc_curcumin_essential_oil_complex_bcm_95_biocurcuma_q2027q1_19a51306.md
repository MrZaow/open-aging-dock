<!-- task_key=evidence_refresh:otc:curcumin_essential_oil_complex_bcm_95_biocurcuma:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Pre-Fetch Audit
All 8 PMIDs supplied in the automated `pubmed_recent_2024_2026` payload (`43262857`, `43261439`, `43260148`, `43257057`, `43240486`, `43239413`, `43238955`, `43228068`) were off-topic false positives (petroleum sulfur footprint, pressure injury care, *Volvariella volvacea*, street-food hydrocarbons, geraniol emulsions for strawberries, perfluorocarbon liquids, carbon soot membranes, and edible-oil pesticide detection) and were excluded from evaluation and `new_pmids`.

### 2. Targeted Live PubMed Review (2023–2026)
Targeted NCBI PubMed searches (`esearch`, `esummary`, `efetch`) covering `BCM-95`, `BCM95`, `Biocurcumax`, `Curcugreen`, `(S)-ar-turmerone`, and turmeric/curcumin hepatotoxicity were compared against the 6 dossier PMIDs (`20046768`, `30975196`, `34161952`, `26937646`, `29058588`, `32656820`).

**No new landmark human monotherapy RCT or meta-analysis** in 2024–2026 demonstrated survival, healthspan, or definitive clinical efficacy superiority for BCM-95 / Biocurcumax / Curcugreen:
- **Multiple sclerosis systematic review — PMID `42356263` (*Nutrients*, 2026 Jun; Brooks et al., PROSPERO CRD420251052042):** Across 13 clinical trials (`n = 785`), nanocurcumin improved EDSS in RRMS (3 trials, `n = 150`; `p = 0.039–0.041`), whereas bio-enhanced curcumin extract (**BCM-95**) showed **no significant impact** on EDSS disability, relapse rates, or MRI outcomes. Adverse events were generally mild; GRADE certainty was generally moderate.
- **Combination ophthalmic study — PMID `38068370` (*J Clin Med*, 2023 Nov; Carnevali et al.):** Small non-blinded 12-month study (`n = 33`: 18 taking Retinil Forte® = bromelain + Curcugreen vs 15 observation) in focal diabetic macular edema reported improved CMT (`p < 0.0001`) and deep capillary plexus perfusion (`p = 0.0140`), with no significant BCVA (`p = 0.3496`) or superficial plexus (`p = 0.2146`) change. Results are confounded by bromelain and lack placebo/blinding.
- **Neurodegeneration narrative review — PMID `42797450` (*Pharmaceuticals (Basel)*, 2026 Sep):** Reaffirms poor native bioavailability (<1%) and negligible BBB penetration (<0.1%) as translational barriers, without establishing BCM-95 clinical efficacy.

### 3. Bioaccessibility & Pharmacokinetic Nuance
- **USP-aligned biorelevant testing — PMID `41729606` (*Pharm Biol*, 2026 Dec; Gurley et al.):** Evaluated disintegration, dissolution, and bioaccessibility of curcuminoids and `(S)-ar-turmerone` from 8 commercial turmeric supplements in fasted/fed media (FaSSGF, FaSSIF, FeSSGF, FeSSIF). No product achieved >40% total release; dissolution was lowest fasted and improved modestly with fed-state media, while several "enhanced" products showed poor release. The authors caution that plasma exposure metrics dominated by conjugated metabolites may not reliably reflect formulation performance.
- *(Context only, distinct product)* A small open-label single-dose PK study (`n = 14`, PMID `41426786`, *Cureus*, 2025 Nov) tested BioTurm™ (45% curcuminoids + 4.5% ar-turmerone), not BCM-95, limiting direct extrapolation.

### 4. Hepatic Safety & Pharmacovigilance
The dossier already includes Italian phytovigilance DILI data (`32656820`, 2021). Newer 2025–2026 safety syntheses refine but do not overturn that framing:
- **USP comprehensive review — PMID `42364655` (*Pharm Biol*, 2026 Dec; Akhtar et al.):** The USP DSAEL Expert Committee notes numerous clinical trials found no organ toxicity or serious AEs, yet rare clinically apparent liver injury cases (typically 1–4 months post-initiation, usually resolving after discontinuation, rare acute liver failure) occur, likely idiosyncratic/immune-mediated with possible genetic susceptibility and frequent concomitant drugs/supplements. USP recommends adding a cautionary liver-warning statement to turmeric/curcuminoid monographs (not restriction).
- **DILIN/HILI context — PMID `39136211` (*Liver Int*, 2025 Mar; Halegoua-DeMarzio et al.):** Herbal and dietary supplements now represent 20% of DILI cases in DILIN, with turmeric listed among major implicated agents. Adulteration and label discordance also confound attribution (PMID `42491527`, 2026).

### 5. Verdict Rationale
**Tier 3 (`CONFIRMED`) remains appropriate.** Clinical human evidence for BCM-95 / Curcugreen remains mixed and largely symptomatic (with null MS outcomes in `42356263`), bioaccessibility claims merit caution (`41729606`), and USP's 2026 cautionary labeling (`42364655`) reinforces the existing rare idiosyncratic liver-injury warning (`32656820`) without justifying demotion or an efficacy upgrade. On the next copy cycle, consider citing USP's monograph warning wording in `safety_en`/`safety_fr`.

```json
{
  "new_pmids": [
    "42364655",
    "42356263",
    "41729606",
    "39136211"
  ]
}
```