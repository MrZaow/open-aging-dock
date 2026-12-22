# Primary Scientific Audit: YCT-529 (`CHEMBL5499704`) on ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(contraindicated for `CHRONIC_DAILY_CANDIDATE` broad longevity use due to potent, on-target RARα-mediated male infertility at clinical doses; requires enzymatic ROCK2 confirmation first)*
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`)
- **Candidate:** YCT-529 (`CHEMBL5499704`, PubChem CID `162679554`, CAS `2863670-66-8`)
- **Commercial / Regulatory Status:** Investigational clinical-stage small molecule (Phase 1 completed `NCT06094283`; Phase 1/2 recruiting `NCT06542237`, developed by YourChoice Therapeutics). **Not FDA-approved and not available OTC**; sold strictly as a research chemical under CAS `2863670-66-8`.

---

## 2. Novelty & Target-Ligand Plausibility (PubMed & ChEMBL)
- **PubMed Novelty:** Zero peer-reviewed publications link YCT-529 to `ROCK2`, kinase inhibition, cellular senescence, or aging (`pubmed_novelty: []`).
- **Known Primary Pharmacology:** YCT-529 is a first-in-class, orally bioavailable, non-hormonal male contraceptive acting as a potent, selective **retinoic acid receptor alpha (RARα) antagonist** with `IC50 = 1.2 nM` and `>300-fold` selectivity over RARβ and RARγ (`PMID:41524264`, `PMID:40082579`, `PMID:40797283`).
- **ChEMBL & Off-Target Status:** Live ChEMBL REST retrieval returned `HTTP 500`, so full ChEMBL bioactivity tables could not be queried directly; however, published literature contains **no evidence of kinome screening or ROCK2 (`CHEMBL2973`) inhibition** for YCT-529.
- **In Silico Docking & Structural Fit:**
  - Consensus docking score: **`-9.847 kcal/mol`** (`conf1: -9.833`, `conf2: -9.861`), `13` total contacts (`2` polar).
  - Predicted contact residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `MET169_A`, `GLU170_A`, `LEU221_A`, `ASP232_A`) span the ROCK2 ATP-binding hinge (`MET169`/`GLU170`) and catalytic `LYS121`/`ASP232` region.
  - High scaffold novelty (`max_tanimoto = 0.225` vs known ROCK2 ligands), though low drug-likeness (`QED = 0.3642`) driven by high lipophilicity (`XLogP = 6`, `MW = 435.5`, `4` rotatable bonds) and a terminal carboxylic acid.
  - **MD Status:** Not yet performed (`md_verdict: null`), leaving binding-pose stability unverified.

---

## 3. Human PK, Oral Bioavailability & Unbound Exposure vs. Predicted Affinity
- **Oral Bioavailability (`%F`) & Absorption:** Preclinical Sprague-Dawley rat studies with the sodium salt demonstrated **good oral bioavailability** and dose-proportional PK without 28-day accumulation (`PMID:41524264`). In the Phase 1a single ascending dose (SAD) trial (`NCT06094283`, `PMID:40696162`, `PMID:42768073`), 16 healthy males received `10, 30, 90, or 180 mg` fasted and `30 mg` fed; there was **no clinically meaningful food effect** (fed/fasted `Cmax` ratio ~160%, `AUC` ~134–137%). Exact human `%F` has not been publicly reported (no IV reference arm).
- **Clinical Exposure vs. Unbound Plasma `Cmax`:**
  - Across `30–180 mg` in humans, `AUC` scaled dose-proportionally and `Cmax` slightly greater than dose-proportionally (at `180 mg`, `AUC0-24` reached `27,300 h·ng/mL`).
  - Crucially, as a highly lipophilic carboxylic acid (`XLogP = 6`), YCT-529 exhibits **very high plasma protein binding (`>99%` bound in mice and humans)**. Consequently, free (unbound) plasma `Cmax` is `<1%` of total plasma concentration—adequate for `1.2 nM` RARα target engagement, but unlikely to achieve high-nanomolar/micromolar unbound exposure required for an unvalidated off-target kinase (`ROCK2`) without exceeding the clinical dose window.

---

## 4. Clinical & Preclinical Safety Profile
- **Acute Clinical Tolerability (`NCT06094283`, `PMID:40696162`):** Well tolerated up to `180 mg` single oral dose with **no serious adverse events (SAEs)** and no clinically significant changes in heart rate, vital signs, inflammatory biomarkers, reproductive hormones (FSH, LH, testosterone, SHBG), mood, or sexual desire.
- **Preclinical Toxicology & Cardiac/Hepatic Screens:**
  - **Cardiac (`hERG`):** Negative for hERG channel inhibition at pharmacologically relevant concentrations.
  - **Cytotoxicity & Genotoxicity:** Non-cytotoxic in HepG2 and human lung fibroblast cells; negative in Ames, chromosomal aberration, and micronucleus assays.
  - **In Vivo Repeat-Dose Margin:** In rats, `0.75 mg/kg/day` oral dosing for 28 days reversibly suppressed sperm counts with a **NOAEL of `30 mg/kg/day`** (`≥40-fold` therapeutic window; `PMID:41524264`).
- **On-Target Endocrine / Reproductive Toxicity (Critical Constraint):**
  - Systemic blockade of testicular retinoic acid signaling causes **profound, reversible suppression of spermatogenesis and male infertility** (within 4 weeks in mice, reversing 6 weeks post-cessation; within 2 weeks in non-human primates, reversing 10–15 weeks post-cessation; `PMID:40082579`).
  - Chronic human repeat-dose safety (28–180 days) is still under active investigation in `NCT06542237` (Phase 1/2, recruiting), and systemic chronic RARα inhibition in aging cohorts carries uncharacterized long-term risks (e.g., immune/epithelial retinoid perturbation and reproductive/developmental contraindications).

---

## 5. Audit Conclusion & Next Verification Steps
1. **Experimental `ROCK2` (`CHEMBL2973`) Assay Required:** Run enzymatic `IC50`/`Ki` (and broad kinome selectivity) alongside MD simulation (`md_verdict`) to confirm whether YCT-529 genuinely inhibits ROCK2 at physiologically relevant free concentrations (`<100 nM` unbound).
2. **Scaffold Repurposing Path:** Even if ROCK2 activity is confirmed, YCT-529 itself is unsuitable for chronic daily geroprotective dosing due to `1.2 nM` RARα-driven spermatogenic arrest; only **intermittent pulse dosing** (if durable ROCK2 pharmacology is proven) or **medicinal chemistry separation** of the ROCK2 hinge-binding scaffold from the RARα carboxylate pharmacophore would be viable.