<!-- task_key=evidence_refresh:otc:dim_diindolylmethane:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 Retained)

A 2024–2026 PubMed E-utilities check and regulatory safety review for **3,3'-diindolylmethane (DIM, OTC)** identified **no new human randomized controlled trials (RCTs), no DIM-specific meta-analyses, and no FDA or EFSA bans, recalls, or hepatotoxicity alerts**. Accordingly, **Tier 3** remains appropriate relative to the existing baseline (`PMIDs 28560655, 22075942, 32458980, 36111381, 26313229, 18843002, 36642108, 25423641`).

### 1. Triage of Pre-Fetched Q4 2026 PubMed Hits
- **On-topic preclinical (1/8):** **PMID 43254616** (*J Agric Food Chem*, 2026 Dec 30) — Oral DIM reduced cigarette-smoke-exacerbated joint damage and micro-CT bone loss in collagen-induced arthritis (CIA) mice and suppressed AhR/CYP1A1, NF-κB/MAPK, and osteoclastogenesis markers in THP-1 cells. Mechanistic/preclinical only; does not shift human tiering.
- **Off-topic search collisions (7/8):** `43253640` (gynecologic cancer checkpoint inhibitor rechallenge), `43236746` (chronotype/sleep perspective), `43228178` (illuminance/choroidal thickness), `43218892` (DLMO circadian phase/driving), `43188847` (canine AAV retinitis pigmentosa), `43182990` (dairy cow alpha-amylase meta-analysis), and `43182153` (simulated jet lag ECG) do not evaluate 3,3'-diindolylmethane and were excluded.

### 2. Additional Verified 2024–2026 Human & Longevity Literature
Live NCBI PubMed (`esearch`/`esummary`/`efetch`) searches surfaced two clinically relevant retrospective human cohorts and two single-patient case reports, plus one aging-relevant preclinical paper:
- **PMID 40298801** (*Menopause*, 2025 Jul 1; retrospective cohort) — Among **1,458 postmenopausal women** using a transdermal estradiol (E2) patch, **108 concurrent DIM users** showed statistically significant alterations in urinary estrogen metabolites (P < 0.001) across 6 of 10 analytes (estrone, estriol, 2-OHE1, 2-OHE2, 4-OHE2, 16-OHE1) and the 2-OHE1/16-OHE1 ratio on multivariable regression. Authors highlight a potential supplement–MHT interaction that could alter the overall estrogenic effect of transdermal E2 therapy.
- **PMID 39578798** (*BMC Complement Med Ther*, 2024 Nov 22; retrospective cohort) — Premenopausal dried-urine profiles comparing **N = 909** DIM users vs. **N = 18,385** non-users (plus **N = 53** pre/post subset) showed significant shifts in total estrogens, estrone, estradiol, estriol, 16-OHE1, and higher 2-OHE1:16-OHE1 ratio (all P < 0.001). Reinforces known biomarker modulation without demonstrating hard clinical outcomes.
- **PMID 41103795** (*Integr Med (Encinitas)*, 2025 Oct; case report) — In a 47-year-old man carrying a COMT V158M variant receiving HCG plus calcium D-glucarate and DIM, estradiol normalized but 2-OH-E1 and 4-OH-E2 rose above range while the 2-methoxyestrone/2-OH-E1 ratio declined until trimethylglycine was added. Low-level N=1 evidence illustrating possible phase-2 methylation nuance.
- **PMID 41056390** (*Altern Ther Health Med*, 2026 Jan; case report) — Single 78-year-old male taking DIM-Evail 100 mg/day for 3 months (PSA 4.6→2.4 ng/mL, total testosterone 436→615 ng/dL), heavily confounded by concurrent withdrawal of cholesterol-lowering supplements; hypothesis-generating only.
- **PMID 42308990** (*Phytomedicine*, 2026 Sep; preclinical) — DIM attenuated dexamethasone-induced muscle atrophy in mice and C2C12 myotubes and extended lifespan in *C. elegans* via mitochondrial/STIM1-SOCE modulation. Preclinical only.

### 3. Regulatory & Safety Watch
- No FDA or EFSA recalls, bans, or acute liver-injury safety warnings specifically implicating DIM were identified through 2026.
- Existing precautions remain appropriate: caution with **transdermal/hormonal therapies** (including MHT per `40298801` and tamoxifen per baseline `28560655`), hepatic metabolism considerations, and the prior isolated case of bilateral central serous chorioretinopathy (`25423641`).

### 4. Recommended Atlas Watch Note
No tier change is warranted. On the next copy-maintenance pass, consider adding `40298801` and `39578798` as supporting observational citations and noting the potential interaction with transdermal estradiol MHT in the safety field.

```json
{
  "new_pmids": [
    "40298801",
    "39578798",
    "41103795",
    "43254616"
  ]
}
```