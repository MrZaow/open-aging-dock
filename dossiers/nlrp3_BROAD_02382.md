# Tier 1 Primary Audit: KD025 (Belumosudil) on NLRP3

## 1. Compound & Target Identity
- **Candidate:** KD025 / Belumosudil (`CHEMBL2005186`, mesylate salt `CHEMBL4802130`; PubChem CID `11950170`; CAS `911417-87-3`; MW `452.5 g/mol`, XLogP `4.8`, QED `0.327`).
- **Clinical & Commercial Status:** FDA-approved prescription-only ROCK2 inhibitor (**REZUROCK**, ChEMBL `max_phase = 4.0`, 200 mg oral tablets; `NCT02557139`, `NCT02852967`, `NCT05996627`, `NCT05806749`). **Not OTC**; research/commercial chemical availability verified under CAS `911417-87-3`.
- **Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`).

## 2. Computational Evidence & PubMed Novelty
- **Docking & MD Stability:** Consensus score `-10.003 kcal/mol` (`conf1 = -10.201 kcal/mol`, `conf2 = -9.804 kcal/mol`), `13` contacts (`2` polar) with canonical NACHT pocket residues (`ALA227_A`, `PRO352_A`, `PHE410_A`, `ILE411_A`, `ARG578_A`, `GLN624_A`, `SER626_A`, `LEU628_A`, `GLU629_A`, `MET661_A`). MD simulation classified as `STABLE_BINDER` (`md_rmsd_mean_A = 1.37 Å`, `md_interaction_kcal = -40.07 kcal/mol`).
- **Novelty:** High structural novelty relative to known NLRP3 ligands (`max_tanimoto = 0.2159`). NCBI PubMed E-utilities search for `(belumosudil OR KD025) AND NLRP3` returned **0 indexed publications**, confirming zero prior direct literature linking KD025 to NLRP3 inhibition (published literature centers on cGVHD/ROCK2 immunomodulation and safety, e.g., `PMID:43104938`, `PMID:43195895`, `PMID:43010866`).

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Mechanism:** Selective inhibitor of Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, `Ki = 100.0 nM`, `pChEMBL = 7.00`).
- **Known Off-Targets (`CHEMBL2005186`):**
  - Equipotent inhibition of **Casein kinase II subunit alpha** (`CHEMBL3629`, `Ki = 100.0 nM`, `pChEMBL = 7.00`).
  - Micromolar kinome activity (`CHEMBL1201862`): ALK (`CHEMBL4247`, `Ki = 1258.93 nM`), RET (`CHEMBL2041`, `Ki = 1258.93 nM`), NTRK3 (`CHEMBL5608`, `Ki = 1258.93 nM`), SYK (`CHEMBL2599`, `Ki = 1584.89 nM`), JAK2 (`CHEMBL2971`, `Ki = 1584.89 nM`), AMPKα1 (`CHEMBL4045`, `Ki = 1584.89 nM`), TYRO3 (`CHEMBL5314`, `Ki = 1995.26 nM`), AXL (`CHEMBL4895`, `Ki = 1995.26 nM`), PRKG1 (`CHEMBL4273`, `Ki = 1995.26 nM`), and CSF1R (`CHEMBL1844`, `Ki = 2511.89 nM`).

## 4. Human Oral PK & Free-Concentration Exposure vs. Predicted Affinity
- **Oral Bioavailability & Food Effect:** Mean absolute oral bioavailability `%F = 64%` (CV ~17%) in healthy subjects (`NCT02557139`); high-fat meals increase `Cmax` 2.2-fold and `AUC` 2.0-fold (`Tmax` 1.3–2.5 h fasted; steady-state accumulation ~1.4-fold).
- **Clinical Exposure (`200 mg QD` with food):** Steady-state total plasma `Cmax = 2,390 ng/mL` (`5.28 µM` at MW `452.5 g/mol`; `AUC = 22,700 h·ng/mL`).
- **Free Plasma Exposure vs. Potency:** Because plasma protein binding is **~99.9%** to human serum albumin (`98.6%` to α1-acid glycoprotein; `fu ≈ 0.001`), unbound steady-state `Cmax,u` is only **~5.28 nM** (`0.0053 µM`). Even allowing for theoretical `-10.0 kcal/mol` affinity (~46 nM), `Cmax,u` is ~9-fold below theoretical NLRP3 Kd and ~19-fold below its validated primary ROCK2/CK2α `Ki = 100.0 nM`, leaving systemic target engagement at NLRP3 unproven without direct biochemical IC50 data.

## 5. Clinical Safety & Regimen Classification
- **Warnings & Adverse Reactions:** No FDA black-box warning (`WARN: []` in ChEMBL), but labeled for **Embryo-Fetal Toxicity** (contraception required during treatment and ≥1 week post-dose) and CYP3A/PPI drug interactions (requiring `200 mg BID` dosing). Frequent clinical AEs (`≥20%`) include **infections** (including opportunistic/serious pneumonia and sepsis), **lymphopenia**, **hypertension**, and **AST/ALT/GGT elevations** requiring monthly LFT monitoring (`PMID:43104938`).
- **Cardiac / hERG:** *In vitro* **hERG** block `IC50 ≈ 0.6 µM` (`600 nM`, >110× unbound `Cmax,u` of `5.28 nM`), with no consistent clinical QT/arrhythmia signal at therapeutic doses.
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** (Not suitable as a `CHRONIC_DAILY_CANDIDATE` for preventive geroprotection due to prescription-only immunosuppressive/infection risk, lymphopenia, monthly LFT monitoring, and embryo-fetal toxicity).

## 6. Conclusion & Recommended Next Steps
**Verdict: `UNCERTAIN_NEEDS_DATA`** — KD025 is a novel, MD-stable virtual hit for NLRP3 (`Q96P20`) backed by an FDA-approved oral scaffold (`%F = 64%`), but lacks any empirical NLRP3 IC50/Ki validation, exhibits very low free plasma `Cmax,u` (`~5.3 nM` due to 99.9% protein binding), and carries chronic ROCK2/CK2α-driven immunosuppressive and hepatic monitoring burdens. Recommend cell-free NLRP3 ATPase and human macrophage IL-1β IC50 assays (with ROCK2 knockout/comparators) before further progression.