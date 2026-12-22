# Tier 1 Primary Audit: VAMAGLOXISTAT (`CHEMBL5314549`) vs. Monoamine Oxidase B (`MAO-B`, `CHEMBL2039`)

## 1. Executive Summary & Audit Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Provisional Regimen Fit:** `CHRONIC_DAILY_CANDIDATE` (provisional oral small-molecule enzyme-inhibitor profile based on MAD dosing in `NCT04876924`, pending experimental MAO-B `IC50`/`Ki`, human unbound `Cmax`, BBB exposure, and clinical safety readouts)
- **Compound Identity:** **Vamagloxistat** (INN; developmental codes **BBP-711**, **ORF-229**; `CHEMBL5314549`; PubChem `CID 147368503`; `CAS 2408241-62-1`; UNII `YV7H6F9E6V`; DrugBank `DB21666`; `CHEBI:759250`; InChIKey `DIQJDWGODFNEHC-UHFFFAOYSA-N`).
- **Structure & Physicochemical Properties:** 4-[4-[4-(3,3-difluorocyclobutyl)phenyl]phenoxy]-1H-triazole-5-carboxylic acid (`C19H15F2N3O3`, MW `371.34` g/mol, XLogP `4.2`, ALogP `4.47`, PSA `88.10` Å², HBD `2`, HBA `4`, rotatable bonds `5`, `0` Lipinski Ro5 violations, QED `0.6906`).

---

## 2. Target Validation & Literature Novelty (PubMed / EuropePMC)
- **Aging Target:** Human Monoamine Oxidase B (`MAO-B`, `CHEMBL2039`, `UniProt: P27338`), a mitochondrial outer-membrane flavoenzyme whose age-dependent upregulation increases CNS and peripheral $\text{H}_2\text{O}_2$ oxidative stress.
- **PubMed / EuropePMC Novelty:** Zero publications link vamagloxistat (`BBP-711` / `ORF-229`) to `MAO-B` (`UniProt: P27338`), monoamine oxidase inhibition, or aging/longevity (`0` hits in EuropePMC/PubMed). Across all biomedical literature, only **1** indexed record references vamagloxistat (`PMID:42582698` / `PMC13458456`, 2026), reviewing its 3,3-difluorocyclobutyl substituent in medicinal chemistry.
- **Structural Novelty & Docking Rationale:** Vamagloxistat exhibits a low max Tanimoto similarity (`0.2167`) to known MAO-B ligands alongside strong consensus docking (`-12.073 kcal/mol`; `conf1: -12.217 kcal/mol`, `conf2: -11.93 kcal/mol`), forming `12` contacts (`2` polar) with key MAO-B catalytic and gating residues: `FAD600_A`, `CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE103_A`, and `PHE168_A`.
- **In Silico Caveat:** Molecular dynamics validation has not yet been performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`), and the ionizable 1H-triazole-5-carboxylic acid headgroup may disfavor passive blood-brain barrier (BBB) permeation required for CNS MAO-B engagement.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **ChEMBL & PubChem Bioactivity:** `CHEMBL5314549` has `0` quantitative bioactivity records (`nM`/`uM`, `IC50`/`Ki`) and `0` curated mechanism entries in ChEMBL, and `0` PubChem BioAssay records.
- **Known Primary Pharmacology:** In drug-development registries and chemical vendor annotations, vamagloxistat (`BBP-711` / `ORF-229`, originated by Cantero Therapeutics / BridgeBio Pharma) is an investigational **competitive inhibitor of glycolate oxidase (GOX / HAO1)** designed to suppress hepatic glyoxylate/oxalate synthesis for Primary Hyperoxaluria Type 1 (PH1) and recurrent calcium oxalate nephrolithiasis.
- **Off-Target & Selectivity Gap:** Without experimental `IC50` or `Ki` measurements against `MAO-B` (`CHEMBL2039`), `MAO-A`, or broad safety panels (hERG, CYPs), both true MAO-B potency and selectivity over hepatic `HAO1` remain unverified. Potent `HAO1` inhibition at systemic exposures could also cause hyperglycolatemia/metabolic perturbation if repurposed chronically.

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F) & Exposure vs. Affinity
- **Clinical Trial Evidence:** ClinicalTrials.gov lists one completed Phase 1 trial, **`NCT04876924`** (*"A Study of BBP-711 (ORF-229) in Healthy Adult Volunteers"*, Cantero Therapeutics / Celerion, `COMPLETED`), evaluating oral single-ascending dose (SAD), multiple-ascending dose (MAD), and SAD food-effect cohorts over ~20 days per volunteer. ChEMBL lists `max_phase: 2.0`, but no Phase 2 trial for vamagloxistat is posted on ClinicalTrials.gov.
- **Critical PK Data Gaps:** `NCT04876924` has **no posted results** (`hasResults: False`), and `0` peer-reviewed PK papers exist. Consequently, human oral bioavailability (`%F`), gut-liver first-pass extraction, clinical dose range, plasma half-life, protein binding, and unbound plasma `Cmax` are **unpublished**.
- **Exposure-Affinity Ratio:** Because both human unbound `Cmax` and experimental MAO-B `IC50`/`Ki` (`nM`/`uM`) are unknown, a `Cmax,u / Ki` target-engagement margin cannot be calculated.

---

## 5. Clinical Safety & Commercial Availability
- **Safety Profile:** ChEMBL flags show `withdrawn_flag: false` and `black_box_warning: 0`. While Phase 1 `NCT04876924` completed without public termination notices, **no quantitative human or preclinical safety data** (DILI, hERG `IC50`, cytotoxicity, carcinogenicity, endocrine toxicity, or AE incidence) are publicly disclosed.
- **CAS & Commercial/OTC Status:** `CAS 2408241-62-1` is verified in PubChem (`CID 147368503`). Vamagloxistat is **not** an approved drug or OTC supplement; it is strictly an investigational clinical candidate sold only as a research reagent (e.g., MedChemExpress `HY-156648`).

---

## 6. Recommended Next Steps
1. Run MD simulation (`100 ns+`) of the docked `CHEMBL5314549`–`CHEMBL2039` (`UniProt: P27338`) complex to test stability of `FAD600_A` / `ILE199_A` / `GLN206_A` interactions.
2. Perform biochemical recombinant human `MAO-B` and `MAO-A` `IC50`/`Ki` assays (and `HAO1` counter-screen) to verify whether sub-micromolar (`nM`–low `uM`) activity exists.
3. Assess MDCK-MDR1 / PAMPA-BBB permeability and await public PK (`%F`, unbound `Cmax`) and safety data from `NCT04876924` / Phase 2 disclosures before advancing.