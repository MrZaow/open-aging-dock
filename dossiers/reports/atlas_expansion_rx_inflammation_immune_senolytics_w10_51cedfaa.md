<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 10 Expansion Scope (`rx` / `inflammation_immune_senolytics`)

With 316 existing atlas slugs spanning common anti-inflammatory, DMARD, and antifibrotic drugs (plus regional entries such as Iguratimod, Oxaceprol, Sivelestat, Suplatast Tosilate, Rebamipide, Carbocisteine, and Erdosteine), Wave 10 targets **12 genuinely novel, approved off-patent small-molecule Rx generics** drawn predominantly from Japanese, European, and WHO-essential pharmacopeias. None overlap `existing_sample` or standard core longevity staples.

### Mechanistic Coverage & Human Trial Highlights

Every candidate's PubMed PMID was live-verified via NCBI E-utilities `esummary.fcgi` on 2027-01-02 and cross-checked against its full abstract:

| Candidate | Primary Mechanism / Axis | Verified Evidence Type | PMID |
| :--- | :--- | :--- | :--- |
| Mizoribine | IMPDH-inhibiting nucleoside immunosuppressant | Phase 3 multicenter RCT (lupus nephritis, n=250) | 40085084 |
| Teprenone | HSP70 inducer / mucosal & cytokine cytoprotection | Multicenter RCT (chronic NSAID injury, n=158) | 30681185 |
| Trientine | Cu(II) chelator / Cu(I) mitochondrial-fibrotic remodeling | Phase 2 multicenter RCT (HCM, n=154) | 42455121 |
| Proglumide | CCK receptor antagonist / stromal collagen1α1 & TAM shift | Phase 1 PROGEM trial (PDAC TME) | 41900865 |
| Bucillamine | Thiol DMARD / redox & autoimmune modulation | Multicenter prospective trial (early RA, n=81) | 21188453 |
| Actarit | Oral immunomodulator suppressing serum nitric oxide | 24-week clinical trial (RA, n=37) | 10949718 |
| Lobenzarit | Disodium immunomodulator (T-cell / synovial inflammation) | Multicenter double-blind RCT (RA, n=230) | 6392550 |
| Clofazimine | Riminophenazine innate-immune / macrophage modulator | Active-control RCT vs minocycline (ENL, n=60) | 34490707 |
| Sarpogrelate | Selective 5-HT2A antagonist / vascular inflammation | Meta-analysis of 12 RCTs (PAD) | 31725602 |
| Zileuton | Selective 5-LOX inhibitor / leukotriene blockade | Double-blind placebo-controlled RCT (asthma, n=120) | 27185992 |
| Pemirolast | Oral mast-cell stabilizer / nonbronchodilator antiallergic | Multicenter double-blind RCT (asthma, n=96) | 1610024 |
| Tiopronin | Thiol antioxidant / hepatoprotective anti-inflammatory | Double-blind controlled trial (chronic hepatitis, n=165) | 6128281 |

### Evidence Caveats & Screening Notes

- **Translational nuance**: Clofazimine (`34490707`) is included as a standard WHO-listed immunomodulator, though minocycline outperformed it on speed of initial ENL control and adverse events in that active-comparator RCT. Similarly, Teprenone is anchored on its positive NSAID mucosal-injury RCT (`30681185`), while an exploratory acute GVHD prophylaxis RCT (`39994018`) did not reach statistical significance despite lower IL-1β and TNF-α trends.
- **Excluded backups**: Ozagrel (`29319028`, neutral acute asthma RCT) and Benzydamine (`39948159`, outperformed by herbal mouthwashes) were screened out; Irsogladine (`29847892`) was held back as a secondary reserve to avoid crowding Rebamipide's GI mucosal niche.
- **Biomarker precision**: For Sarpogrelate (`31725602`), hsCRP reduction (`MD -0.57, P = 0.04`) is cited directly; the original abstract reports an inconsistent sign for IL-6 (`MD 1.48, P = 0.008` alongside text stating a decrease), so IL-6 directionality is omitted pending full-text review.
- **Availability**: All 12 drugs are off-patent small-molecule generics approved in major jurisdictions (Japan, China, US, EU, or global WHO lists); prescription-only safety monitoring (e.g., hepatic transaminases with zileuton, hyperuricemia with mizoribine, cutaneous discoloration with clofazimine) applies prior to any off-label geroscience evaluation.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Mizoribine",
      "pmid": "40085084",
      "rationale": "Off-patent IMPDH-inhibiting nucleoside immunosuppressant used in Japan and China. In a 52-week multicenter phase 3 RCT (NCT02256150, 250 randomized, 243 treated), oral mizoribine 50 mg TID plus glucocorticoid was noninferior to IV"
    },
    {
      "name": "Teprenone",
      "pmid": "30681185",
      "rationale": "Off-patent HSP70-inducing cytoprotective generic (geranylgeranylacetone) with anti-inflammatory properties. In a 12-week multicenter RCT of 158 H. pylori-negative chronic NSAID or low-dose aspirin users (71 teprenone 150 mg/day vs 79"
    },
    {
      "name": "Trientine",
      "pmid": "42455121",
      "rationale": "Off-patent copper chelator that chelates profibrotic Cu(II) ions and supports intracellular Cu(I) mitochondrial trafficking. In the 52-week multicenter phase 2 TEMPEST RCT (NCT04706429, n=154), trientine 400 mg BID significantly reduced"
    },
    {
      "name": "Proglumide",
      "pmid": "41900865",
      "rationale": "Off-patent cholecystokinin receptor antagonist investigated for antifibrotic and immune-microenvironment remodeling. In the phase 1 PROGEM trial (NCT05827055), proglumide 1200 mg/day with gemcitabine/nab-paclitaxel was well tolerated and"
    },
    {
      "name": "Bucillamine",
      "pmid": "21188453",
      "rationale": "Off-patent thiol-containing immunomodulatory DMARD approved in Japan and South Korea. In the prospective multicenter SNOW trial (n=81 DMARD-naive early rheumatoid arthritis patients), 24-month bucillamine achieved at least moderate"
    },
    {
      "name": "Actarit",
      "pmid": "10949718",
      "rationale": "Off-patent oral immunomodulatory DMARD developed in Japan for rheumatoid arthritis. In a 24-week clinical trial of 37 RA patients, actarit significantly lowered serum nitric oxide by week 8 and improved tender/swollen joint counts, morning"
    },
    {
      "name": "Lobenzarit",
      "pmid": "6392550",
      "rationale": "Off-patent disodium immunomodulator used for autoimmune articular inflammation in East Asia. In a 16-week multicenter double-blind placebo-controlled trial (n=230, 115 per arm on background indomethacin), oral lobenzarit 240 mg/day"
    },
    {
      "name": "Clofazimine",
      "pmid": "34490707",
      "rationale": "Off-patent riminophenazine WHO essential medicine with macrophage and innate-immune modulatory activity. In a 12-week prospective RCT (n=60) comparing clofazimine 100 mg TID versus minocycline with prednisolone in chronic/recurrent"
    },
    {
      "name": "Sarpogrelate",
      "pmid": "31725602",
      "rationale": "Off-patent selective 5-HT2A antagonist approved in Japan and South Korea with vascular anti-inflammatory activity. A meta-analysis of 12 RCTs in peripheral arterial disease found significant improvements in ABI (P = 0.0005), dorsalis pedis"
    },
    {
      "name": "Zileuton",
      "pmid": "27185992",
      "rationale": "Off-patent US-approved selective 5-lipoxygenase inhibitor blocking leukotriene-mediated airway inflammation. In a randomized double-blind placebo-controlled trial of 120 acute asthma patients, oral zileuton significantly improved PEFR"
    },
    {
      "name": "Pemirolast",
      "pmid": "1610024",
      "rationale": "Off-patent oral nonbronchodilator mast-cell stabilizer approved in Japan for allergic inflammation. In a 6-week multicenter double-blind RCT of 96 patients with mild asthma, pemirolast 50 mg BID significantly reduced nocturnal symptoms (P"
    },
    {
      "name": "Tiopronin",
      "pmid": "6128281",
      "rationale": "Off-patent thiol antioxidant and hepatoprotective generic with clinical anti-inflammatory use in chronic liver disease. In a 12-week double-blind controlled trial of 165 patients with histologically proven chronic hepatitis, oral tiopronin"
    }
  ]
}
```