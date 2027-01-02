<!-- task_key=evidence_refresh:otc:lunasin_soy_peptide_lunasin_enriched_soy_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Verdict: CONFIRMED (Tier 4 — OTC)

No newly published human randomized controlled trials (RCTs), clinical trials, meta-analyses, or clinical safety alerts change the evidence tier for **lunasin (soy peptide / lunasin-enriched soy extract)** as of January 2027.

### 1. Baseline Evidence Still Controlling the Tier
- **PMID 30955400** (*J Diet Suppl*, 2020; NCT02490683): Triple-blind crossover RCT (`n = 31`, mean age 61 ± 9.9 y) testing 335 mg/day lunasin-enriched soy extract for 8 weeks (3-week washout). No statistically significant changes in total cholesterol (−0.1 mmol/L, 95% CI [−0.28, 0.03]), LDL (−0.07 mmol/L, 95% CI [−0.2, 0.06]), triglycerides, fasting glucose, insulin resistance, blood pressure, BMI, or waist circumference.
- **PMID 30663902** (*Amyotroph Lateral Scler Frontotemporal Degener*, 2019; NCT02709330): 12-month open-label hybrid-virtual trial in ALS (`n = 50`). No significant effect on histone H3/H4 acetylation or disease progression.
- **PMID 19199603** (*J Agric Food Chem*, 2009): Human PK study (`n = 5` healthy men, 50 g/day soy protein × 5 days) detecting mean plasma lunasin of 66.0 ± 25.4 ng/mL (30 min) and 71.0 ± 32.8 ng/mL (1 h), with ~4.5% mean estimated absorption (range 2.2–7.8%).
- **PMIDs 30716999 & 31554062** (*Food Res Int*, 2019): Prior narrative review and in vitro simulated gastrointestinal digestion study.

### 2. 2024–2027 PubMed & ClinicalTrials.gov Screening
- Live NCBI PubMed query `lunasin[Title/Abstract]` (2024–2027) returned **21 records**; historical PubMed publication-type filter for RCT/clinical trial/meta-analysis/systematic review returned only **3 records** (`30955400`, `30663902`, and the 2022 systematic review **36461277** on soy bioactives and chronic inflammation, which concluded more human intervention studies are needed).
- **Pre-fetch triage**:
  - **Excluded false positive — PMID 41147514** (*J Man Manip Ther*, 2026 Jun; `NCT06275074`): Dry needling/exercise feasibility RCT for chronic neck pain and sleep; matched author surname **Ray Lunasin** (unrelated to soy peptide). `NCT05860751` on ClinicalTrials.gov is likewise a dry-needling trial by Ray Lunasin.
  - **Low-specificity review — PMID 42356430** (*Pharmaceuticals (Basel)*, 2026 May): General therapeutic peptide review mentioning lunasin only briefly as a plant-derived example.
- **Four newly verified lunasin-specific PMIDs selected for `new_pmids`**:
  - **42450344** (*Int J Mol Sci*, 2026 Jul): Review on co-exposure with breast/colon cancer drugs; explicitly notes limited oral bioavailability constrains clinical efficacy and cites a distinct lack of human clinical trials.
  - **41197471** (*Eur J Med Chem*, 2026 Jan): Narrative review summarizing preclinical anticancer, cardiometabolic, hepatic, and CNS pharmacology without new human RCT data.
  - **43056899** (*J Mol Graph Model*, 2027 Jan): In silico B-cell epitope mapping predicting linear (residues 8–17, 23–25, 27–39) and discontinuous C-terminal poly-Asp tail (35–43) immunogenicity. Purely computational; warrants experimental testing but is not a clinical safety alert.
  - **43176777** (*Molecules*, 2026 Nov): Bioinformatics screen of 11 legume/cereal proteomes; max non-soybean 43-residue identity was 44.2%, with none containing the full reference RGD/acidic-tail motif.
- Other verified 2024–2026 items remain strictly preclinical/analytical: food chemistry review (`40090200`), rabbit plasma UPLC-Q-ToF/MS PK assay (`40317539`), A549/mouse lung inflammation (`41727204`), THP-1 Hippo/YAP1 signaling (`41575308`), and a 2024 *FASEB J* erratum (`38924455`) to the 2019 preclinical ApoE−/− mouse study (`30601695`).

### 3. Safety & Regulatory Check
No FDA or EFSA safety alerts, recalls, or human adverse-event/toxicity case reports specific to lunasin were identified through January 2027. Given null human efficacy outcomes, low oral absorption, and strictly preclinical/in silico recent updates, **Tier 4** remains accurate.

```json
{
  "new_pmids": [
    "42450344",
    "41197471",
    "43056899",
    "43176777"
  ]
}
```