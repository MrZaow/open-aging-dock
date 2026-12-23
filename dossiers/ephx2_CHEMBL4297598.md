# Tier 1 Primary Audit: Linrodostat (CHEMBL4297598) vs. Soluble Epoxide Hydrolase (EPHX2 / CHEMBL2409)

## 1. Executive Summary & Regimen Classification
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Verdict Rationale:** Although linrodostat shows strong *in silico* docking (`-11.274 kcal/mol`) and MD stability (`0.832 Å` RMSD, `-44.39 kcal/mol` interaction energy) against human soluble epoxide hydrolase (`EPHX2`, `UniProt: P34913`, `CHEMBL2409`), it is an **unapproved investigational oncology drug** whose primary mechanism is **irreversible picomolar/low-nanomolar inhibition of IDO1 (`CHEMBL4685`, `IC50 = 0.5–1.7 nM`)**, accompanied by clinical **dose-limiting transaminase elevations / hepatotoxicity**, **immune-related adverse events**, and a ***p*-chloroaniline-linked methemoglobinemia risk**.

---

## 2. Novelty Against Target & Computational Profile
- **PubMed Novelty:** A direct PubMed query for `(linrodostat OR BMS-986205) AND (EPHX2 OR "epoxide hydrolase" OR sEH)` returned **0 publications**, confirming that `EPHX2` binding is computationally novel and experimentally unvalidated (0 `CHEMBL2409` bioactivity records).
- **Docking & Molecular Dynamics:**
  - Consensus docking score: `-11.274 kcal/mol` (`conf1 = -10.637 kcal/mol`, `conf2 = -11.911 kcal/mol`).
  - Scaffold novelty vs. known `EPHX2` ligands: `max_tanimoto = 0.3239` (`QED = 0.5276`).
  - Binding site geometry (`12` contacts, `6` polar): engages catalytic/pocket residues of `UniProt: P34913` (`ASP335_A`, `ASP496_A`, `TRP336_A`, `GLN384_A`, `GLY523_A`, `LYS495_A`, `MET419_A`, `PHE267_A`, `PHE497_A`, `SER412_A`).
  - MD trajectory: `STABLE_BINDER` with low backbone/ligand fluctuation (`md_rmsd_mean_A = 0.832 Å`) and favorable interaction energy (`-44.39 kcal/mol`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Potency (`CHEMBL4685`):** Linrodostat (`BMS-986205`, `ONO-7701`) is a potent, irreversible heme-displacing inhibitor of **Indoleamine 2,3-dioxygenase 1 (IDO1)** with cellular `IC50 = 0.5 nM` (`pChEMBL = 9.30`) and `1.7 nM` (`pChEMBL = 8.77`) in ChEMBL (`~1.1 nM` in HEK293-IDO1 assays).
- **Repurposing Conflict:** Because IDO1 inhibition is irreversible and occurs at `0.5–1.7 nM`, any systemic exposure intended to engage `EPHX2` will concurrently ablate tryptophan-to-kynurenine catabolism and perturb systemic immune homeostasis.

---

## 4. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Physicochemical & Preclinical PK:** PubChem `CID 121328278` (`MW = 410.9 g/mol`, `XLogP = 6.5`, `4` rotatable bonds) exhibits high lipophilicity, consistent with extensive plasma protein binding and hepatic metabolism. In mouse preclinical PK, oral bioavailability `%F` was `~68%` (`t1/2 = 3.8–5.3 h`; 10 mg/kg PO `Cmax = 1,420 ng/mL` ≈ `3.46 µM` total).
- **Human Clinical Dosing & Exposure:** Evaluated orally at `25–400 mg` once daily (QD), with `50–100 mg` QD as typical expansion/recommended Phase 2 doses and `200 mg` QD as MTD (`PMID: 39670852`, `PMID: 42189896`). In Phase 1/2 (`PMID: 39670852`), linrodostat exposures exceeded predicted therapeutic IDO1 target concentrations starting at `50 mg` QD, producing robust serum kynurenine suppression at `25–100 mg` QD.
- **Unbound Cmax vs. Affinity Gap:** Exact human oral `%F` and human unbound fraction (`fu`) are not publicly disclosed in PubMed/ClinicalTrials summaries; however, high lipophilicity (`XLogP = 6.5`) implies low `fu`. Even though clinical exposures surpass the `0.5–1.7 nM` IDO1 cellular `IC50` at `50 mg` QD, **no `EPHX2` enzymatic `IC50`/`Ki` exists** to establish a selective therapeutic window over irreversible IDO1 blockade.

---

## 5. Clinical Safety, Regulatory Status & Commercial Availability
- **Hepatotoxicity / DILI Signals:**
  - In newly diagnosed glioblastoma (`PMID: 42189896`, BMS-986205 + RT + nivolumab), **grade 3 transaminase elevations** were dose-limiting toxicities (DLTs) in 2 patients at `50 mg` QD and 3 patients at `100 mg` QD.
  - In hepatocellular carcinoma (`PMID: 38038862`, 50–100 mg QD + nivolumab, `n = 8`), AST/ALT elevations occurred in 3 patients, with grade 3 AST elevation (1 patient) and pancreatitis requiring discontinuation (1 patient).
  - In the large Phase 1/2 trial (`PMID: 39670852`, `n = 590` across parts 1–3 with nivolumab ± ipilimumab), grade 3/4 adverse events occurred in `50.1%–63.4%` of patients, with immune-related DLTs (including autoimmune hepatitis) establishing `200 mg` QD as MTD.
- **Structural / Hematologic Risk:** Contains a *p*-chloroaniline amide moiety (`Nc1ccc(Cl)cc1`); clinical protocols mandated baseline/ongoing **methemoglobinemia** monitoring and excluded G6PD and cytochrome b5 reductase deficiencies.
- **Development Attrition:** Multiple Phase 2/3 trials were terminated or withdrawn (`NCT02750514`, `NCT03854032` terminated; `NCT03417037`, `NCT03386838` Phase 3 withdrawn; `NCT03329846` Phase 3 completed), without regulatory approval.
- **CAS & Availability:** `CAS 1923833-60-6` (free base; clinical mesylate salt). **Not FDA-approved and not available OTC**; sold strictly as a preclinical research reagent (e.g., Cayman Chemical, MedChemExpress, Selleck Chemicals).