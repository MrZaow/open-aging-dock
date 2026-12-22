# Tier 1 Primary Audit: PF-477736 (`ephx2_BROAD_03371`)

**Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`)  
**Candidate:** PF-477736 (`PF-00477736`, `BROAD_03371`, `CHEMBL3990456`, PubChem CID `135565545`)  
**CAS Numbers:** `952021-60-2` (free base), `1071848-28-6`  
**SMILES:** `Cn1cc(-c2[nH]c3cc(NC(=O)[C@H](N)C4CCCCC4)cc4c3c2C=NNC4=O)cn1`  
**Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**

---

## 1. Executive Summary

PF-477736 is a Phase 1–terminated intravenous oncology chemopotentiator developed by Pfizer (`NCT00437203`) that potently inhibits Checkpoint Kinase 1 (Chk1, $K_i = 0.49\text{ nM}$, `PMID:18723486`). Although in silico consensus docking predicts strong binding to the EPHX2 catalytic pocket (`-11.919 kcal/mol`) on a novel scaffold (`max_tanimoto = 0.2025`), PF-477736 is unsuitable for geroscience or EPHX2 repurposing due to: (1) sub-nanomolar inhibition of an essential DNA-damage checkpoint kinase (Chk1) and multi-kinase off-target activity (VEGFR2, Aurora-A, Flt3, Ret, Yes, Fms, Chk2), (2) lack of any oral human formulation or human oral bioavailability/Cmax data (tested exclusively via 3–24 h IV infusion), and (3) an unacceptable risk-benefit profile for chronic or intermittent aging use.

---

## 2. Structural & Docking Assessment (EPHX2 / `CHEMBL2409`)

- **Physicochemical Profile (PubChem CID `135565545`):** MW `419.5` g/mol, XLogP `1.5`, `4` rotatable bonds, QED `0.5174`.
- **Docking & Pocket Engagement:** Consensus score `-11.919 kcal/mol` (`conf1`: `-12.091 kcal/mol`, `conf2`: `-11.748 kcal/mol`), forming `13` contacts (`3` polar) with `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, `TRP336_A`, and `TRP525_A`. Notably, `ASP335_A` and `ASP496_A` belong to the canonical sEH epoxide hydrolase catalytic triad, indicating plausible pocket complementarity, though no molecular dynamics (`md_verdict: null`) or biochemical EPHX2 IC50/Ki assay exists.
- **Scaffold Novelty:** Low similarity (`max_tanimoto = 0.2025`) to known EPHX2 ligands.

---

## 3. Literature & PubMed Novelty

- **EPHX2 Novelty:** PubMed queries for `PF-477736` combined with `EPHX2` or `epoxide hydrolase` return **0 publications** (`pubmed_novelty: []`), confirming the EPHX2 hypothesis is purely computational and experimentally unvalidated.
- **Aging / Senescence Context:** PubMed queries for `PF-477736` with `aging`, `longevity`, or `senescence` return 1 oncology SCLC transcriptome paper (`PMID:29138515`, ATR/CHK1 axis). Recent non-oncology literature (`PMID:39689385`, 2025) reports that PF-477736 modulates vascular smooth muscle cell phenotypic transition via the Chk1/p53/CD44 pathway rather than sEH lipid signaling.

---

## 4. Known Pharmacology, Off-Targets & Exposure Mismatch

- **Primary Target (`PMID:18723486`):** Potent ATP-competitive **Chk1** inhibitor ($K_i = 0.49\text{ nM}$) that abrogates S and $G_2/M$ DNA-damage cell-cycle checkpoints and sensitizes cells to DNA-damaging cytotoxics (`gemcitabine`, `carboplatin`, `docetaxel`).
- **Off-Target Kinase Panel:** Biochemical profiling (chemical supplier/literature summaries; `CHEMBL3990456` has no populated ChEMBL activity rows) reports secondary inhibition of **Chk2** ($K_i = 47\text{ nM}$) and <100-fold selectivity over **VEGFR2**, **Fms**, **Yes**, **Aurora-A**, **FGFR3**, **Flt3**, and **Ret** (~8–39 nM).
- **PK / Oral Bioavailability (%F) & Unbound Cmax:**
  - In `NCT00437203`, PF-00477736 was administered **exclusively intravenously** (3-hour or 24-hour IV infusion at 50–340 mg per dose).
  - **Human oral bioavailability (%F) and human Cmax/t1/2 are missing/unreported:** Although `Cmax`, `AUC`, and `t1/2` were listed as secondary endpoints in `NCT00437203`, the posted ClinicalTrials.gov results tables contain empty measurement arrays (`CLASSES: []`).
  - Even assuming micromolar or nanomolar systemic exposure via IV dosing, any free plasma concentration sufficient to engage a putative unvalidated off-target like EPHX2 would completely saturate Chk1 ($K_i = 0.49\text{ nM}$) and cross-react with VEGFR2/Aurora-A/Flt3/Chk2.

---

## 5. Clinical Safety & Commercial Status

- **Clinical Trial History (`NCT00437203`):** Phase 1 dose-escalation study (Pfizer, N=43 actual enrollment) evaluating IV PF-00477736 + IV gemcitabine (`750` or `1000 mg/m^2`) in advanced solid tumors. **Status: `TERMINATED`** (closed to enrollment May 17, 2010 due to sponsor business reasons; MTD established at `270 mg` over 24-hour IV infusion with gemcitabine `750 mg/m^2`).
- **Adverse Events & Class Liabilities:** Across the 10 cohorts of `NCT00437203`, 18/43 participants experienced serious adverse events (22 SAE terms including `Coronary artery disease`, `Pancreatitis acute`, `Sudden death`, `Non-cardiac chest pain`, `Hypersensitivity`, and `Extravasation`), though confounded by co-administered gemcitabine. Mechanistically, Chk1 inhibition induces replication fork collapse (`PMID:39239809`), impairs DNA-damage repair (`PMID:18723486`), promotes apoptosis in UV-stressed primary human keratinocytes (`PMID:19242509`), and carries class liabilities of myelosuppression (neutropenia, thrombocytopenia), genomic instability, and teratogenicity, compounded by VEGFR2/Aurora-A off-target toxicity.
- **Commercial Availability:** Verified CAS `952021-60-2` is available strictly as a laboratory research tool compound (e.g., MedChemExpress, Selleckchem, Sigma-Aldrich); it is **not FDA/EMA-approved** and **not available OTC**.

---

## 6. Regimen Fit Conclusion

- **Classification:** **`REJECTED_CLINICAL_SAFETY`** (not a `CHRONIC_DAILY_CANDIDATE` and not suitable for `INTERMITTENT_PULSE_ONLY`).
- **Rationale:** Abrogating Chk1 genome-integrity checkpoints at $0.49\text{ nM}$ alongside VEGFR2/Aurora-A off-target inhibition and IV-only clinical formulation is incompatible with safe geroprotective EPHX2 modulation in humans.