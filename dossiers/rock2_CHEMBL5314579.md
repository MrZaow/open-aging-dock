# Primary Audit: Zilurgisertib (`CHEMBL5314579`) for ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Target Novelty
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification**: **`CHRONIC_DAILY_CANDIDATE`** (for non-pregnant adults with CYP3A4 and MATE1/MATE2-K DDI monitoring; conditional on confirming direct ROCK2 engagement).
- **PubMed & Literature Novelty**: `0` PubMed records (`pubmed_novelty = []`) link zilurgisertib (`INCB000928`) to **ROCK2 (`CHEMBL2973`)** or ROCK2-mediated aging/senescence. Structurally, it is novel relative to known ROCK2 ligands (`max_tanimoto = 0.1852`).
- **Structural & Docking Profile**: Consensus docking to ROCK2 (`CHEMBL2973`) yields **`-10.3 kcal/mol`** (`conf1 = -10.34`, `conf2 = -10.26`) with `15` total contacts (`2` polar) engaging P-loop and catalytic/hinge-adjacent residues (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `ALA119_A`, `GLU170_A`, `ASP218_A`, `ASP232_A`). Drug-likeness is moderate (`QED = 0.5771`, MW `502.6`, XLogP `3.4`, `5` rotatable bonds; PubChem CID `138628908`). **MD simulation has not yet been performed (`md_verdict = null`)**.

## 2. ChEMBL Pharmacology & Off-Target Liability
Across `14` curated ChEMBL potency records for `CHEMBL5314579`, there are **no experimental ROCK2 (`CHEMBL2973`) assays**. Instead, zilurgisertib is a potent, selective **ALK2 / ACVR1** (`CHEMBL5903`) inhibitor (`PMID:41256990`):
- **ALK2 (`CHEMBL5903`)**: `IC50 = 18.0–23.0 nM` (`pChEMBL = 7.64–7.75`)
- **ALK1 (`CHEMBL5311`)**: `IC50 = 323.0 nM` (`pChEMBL = 6.49`)
- **BMPR1A / ALK3 (`CHEMBL5275`)**: `IC50 = 914.0 nM` (`pChEMBL = 6.04`)
- **BMPR1B / ALK6 (`CHEMBL5476`)**: `IC50 = 3300.0 nM` (`pChEMBL = 5.48`)
- **TGFBR1 / ALK5 (`CHEMBL4439`)**: `IC50 = 6280.0 nM` (`pChEMBL = 5.20`)

Published preclinical profiling (`PMID:41256990`) reports minimal off-target activity across broad human kinase panels and no cytotoxicity/viability impact up to `5 µM` in HEK293, fibroblast, and endothelial cells. Consequently, high-affinity ROCK2 binding (`-10.3 kcal/mol`) remains an **unverified in silico prediction** that runs counter to its established kinome selectivity; furthermore, potent systemic ALK2 (`18–23 nM`) and secondary ALK1/ALK3 engagement will dominate in vivo pharmacology (BMP-SMAD1/5 and hepcidin/iron modulation).

## 3. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Clinical Dosing & Formulation**: FDA-approved under the brand name **Atebrioz** for fibrodysplasia ossificans progressiva (FOP, ≥12 years; Phase 2 PROGRESS trial `NCT05090891`), typically dosed orally at **`100 mg once daily (QD)`**. Phase 1 SAD (`10–500 mg`) and MAD (`50–400 mg QD`, `300 mg BID`) studies (`PMID:39652202`) also evaluated anemia in myelofibrosis (`NCT04455841`) and MDS/MM (`NCT04582539`, terminated for strategic business reasons).
- **Absorption, %F & Metabolism**: Rapidly absorbed orally (`Tmax = 2.0–4.1 h`) with good preclinical oral bioavailability and **no clinically meaningful food effect** (fed/fasted `Cmax` geometric mean ratio `~0.98`; `PMID:39652202`). Elimination half-life is **`t1/2 = 22.8–31.4 h`**, supporting QD dosing. Clearance is predominantly hepatic via **CYP3A4/5** (minor CYP2D6; `PMID:40462754`), with `~16–27%` renal excretion (`PMID:41360500`). **Exact human absolute `%F` and human plasma protein binding (`fu`) were not available in retrieved public summaries.**
- **Plasma Cmax vs. Affinity**: At `100 mg QD` in FOP patients, steady-state total `Cmax,ss` averages **`~893 nM`** (CV `~35.4%`). Without published human `fu`, exact unbound `Cmax,u` cannot be derived; assuming typical kinase-inhibitor protein binding (`fu ~ 0.01–0.10`), `Cmax,u` (`~9–90 nM`) robustly covers ALK2 (`IC50 = 18–23 nM`) but would only meaningfully engage ROCK2 if biochemical ROCK2 `IC50/Ki` is sub-100 nM.

## 4. Clinical Safety, DDIs & Commercial Status
- **Cardiac / hERG / Organ Safety**: Dedicated concentration-QTc modeling across Phase 1 SAD/MAD up to `300 mg BID` (`PMID:41127889`) excluded clinically relevant QTcI prolongation (`>10 ms` threshold) and showed no meaningful PR/QRS effects. Phase 1 TEAEs were predominantly mild-to-moderate with no DLTs or deaths (rare MAD withdrawals for tachycardia or hypersensitivity; `PMID:39652202`).
- **Label Warnings & Tolerability (Atebrioz)**: Contraindicated in pregnancy due to **embryo-fetal toxicity** in animal studies (requires pregnancy testing, contraception during therapy and for 1 week after, and avoiding lactation). Over 24 weeks vs. placebo, common AEs (≥10%) were headache (`22%`), arthralgia (`22%`), upper respiratory infections (`22%`), epistaxis (`13%`), and nausea (`13%`); <10% included GERD, gastroenteritis, iron deficiency anemia, rash, and alopecia.
- **Drug-Drug Interactions**: Requires dose reduction with strong CYP3A4 inhibitors, avoidance of strong/moderate CYP3A4 inducers (`PMID:40462754`), and **avoidance of MATE1/MATE2-K substrates (notably metformin)** — a major constraint for combination longevity regimens.
- **CAS & Commercial Availability**: Verified CAS **`2173389-57-4`**. Prescription-only FDA-approved drug (Atebrioz; not OTC); available as a research chemical from MedChemExpress, Sigma-Aldrich/MilliporeSigma, AbMole, MedKoo, and AOBIOUS.

## 5. Recommended Next Steps
1. Run an in vitro biochemical **ROCK2 (`CHEMBL2973`) `IC50/Ki` assay** for `CHEMBL5314579` to test whether predicted `-10.3 kcal/mol` binding translates into sub-micromolar inhibition despite reported kinome selectivity.
2. Execute **MD simulation** on the ROCK2–zilurgisertib complex and obtain human plasma protein binding (`fu`) and absolute `%F` to establish the unbound ROCK2 vs. ALK2 (`18–23 nM`) therapeutic window.