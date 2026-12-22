# Primary Audit: Vecabrutinib (`BROAD_04596`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotection).
- **Summary Rationale:** Although vecabrutinib shows strong *in silico* docking (`-10.038 kcal/mol`) and stable MD binding (`0.985 Å` RMSD) to NLRP3 with zero prior PubMed co-publications, it is a **terminated investigational oncology kinase inhibitor** (`NCT03037645`) with **single-digit nanomolar potency against BTK (`1.1–4.6 nM`), RET (`1.01 nM`), and ITK (`~24 nM`)**. Its systemic immunosuppressive, hematologic (Grade ≥3 neutropenia/cytopenias), and off-target RET kinase liabilities preclude safe chronic or intermittent aging repurposing, and any cellular anti-inflammasome readout would be confounded by upstream BTK regulation of NLRP3.

---

## 2. Compound Identity, Physicochemistry & Commercial Status
- **Molecule:** Vecabrutinib (`SNS-062`, `BIIB-062`, `BROAD_04596`)
- **ChEMBL IDs:** `CHEMBL4297640` (parent, `max_phase = 2.0`); `CHEMBL4298148` (vecabrutinib succinate, `max_phase = 1.0`)
- **PubChem CID / CAS:** `CID 72547837` / CAS `1510829-06-7` (verified in PubChem)
- **Canonical Isomeric SMILES:** `NC(=O)[C@H]1CCN(c2ncnc(N)c2F)C[C@@H]1N1CCC[C@@H](Nc2cc(Cl)cc(C(F)(F)F)c2)C1=O`
- **Physicochemical Properties:** MW `529.9` Da, `XLogP = 2.7`, `RotatableBondCount = 5`, `QED = 0.5075`
- **Regulatory & OTC Availability:** **Not FDA/EMA approved and NOT available OTC.** Clinical development was discontinued; available solely as a laboratory research chemical (e.g., MedChemExpress, ProbeChem).

---

## 3. Structural & MD Binding Assessment (NLRP3)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`)
- **Docking Scores:** Consensus `-10.038 kcal/mol` (`conf1 = -10.449 kcal/mol`, `conf2 = -9.628 kcal/mol`); `max_tanimoto = 0.2222` (structurally distinct from known NLRP3 reference ligands)
- **Contact Profile:** `16` total contacts (`6` polar) across `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A`
- **Molecular Dynamics:** `STABLE_BINDER`, mean RMSD `0.985 Å`, MD interaction energy `-24.98 kcal/mol`

---

## 4. PubMed Novelty & Biological Confounding
- **Direct NLRP3 Novelty:** **Novel (`0` PubMed co-citations)** in pre-fetched `pubmed_novelty` and direct PubMed search (`vecabrutinib OR SNS-062` returns 13 oncology/hematology papers, e.g., `PMID:34937320`, `PMID:34662393`, `PMID:34498444`, `PMID:32170458`, with no direct NLRP3 binding studies).
- **Pathway Confounder:** BTK is a documented upstream positive regulator of the NLRP3 inflammasome in myeloid cells. Consequently, cellular IL-1β/inflammasome suppression by vecabrutinib would primarily reflect `~1–4.6 nM` BTK inhibition rather than direct NLRP3 engagement unless proven in BTK-deficient or cell-free recombinant NLRP3 assays.

---

## 5. ChEMBL Pharmacology & Off-Target Liability
ChEMBL bioactivity records for `CHEMBL4297640` and peer-reviewed kinome data demonstrate severe selectivity barriers against aging repurposing:
- **BTK (`CHEMBL5251`):** `IC50 = 1.1 nM`, `2.9 nM`, `4.5 nM`, and `4.6 nM` (`Kd = 0.3 nM` in literature; reversible inhibition of WT and C481S BTK).
- **RET (`CHEMBL2041`):** `IC50 = 1.01 nM` and `17.0 nM` — equipotent off-target inhibition of a critical proto-oncogene receptor tyrosine kinase.
- **ITK:** `IC50 ~24 nM` (`Kd = 2.2 nM`; `PMID:34662393`), altering CD8+ effector/memory T-cell pools and significantly reducing CD4+ regulatory T cells *in vivo*.
- **Broad Kinome:** Inhibits ~7 kinases with biochemical `IC50 < 100 nM` across a 234-kinase panel. Any systemic exposure high enough to test direct NLRP3 modulation would enforce near-complete systemic BTK, RET, and ITK blockade.

---

## 6. Human PK, Oral Bioavailability (%F) & Exposure vs. Affinity
- **Preclinical PK:** Oral bioavailability `%F >= 40%` in rats and dogs; terminal elimination half-life `t1/2 ~5–6 h`.
- **Human Clinical PK (`NCT03037645`, `PMID:34937320`):** Oral capsules dosed **25 mg BID** (20.5 mg free-base equivalent) up to **410 mg BID** exhibited approximately dose-proportional increases in `Cmax` and `AUC`, with steady-state trough concentrations (`Cmin`) scaling from tens to hundreds of ng/mL across cohorts and sustaining 12-hour coverage.
- **Data Gaps & Exposure Window:** Exact human absolute `%F`, plasma protein binding (`fu`), and exact `unbound Cmax` (nM) are not publicly reported (`NCT03037645` has `hasResults = False`). Regardless, human therapeutic exposures drive low-nanomolar BTK/RET engagement far below any unvalidated off-target NLRP3 threshold, leaving **zero selectivity window**.

---

## 7. Clinical Safety & Trial Status
- **Clinical Trial Outcome (`NCT03037645`):** Phase 1b/2 trial in B-lymphoid malignancies was **TERMINATED**. The sponsor completed Phase 1b (up to 410 mg BID) and declined to advance to Phase 2 due to **insufficient antitumor activity** at tested doses (`PMID:34937320`).
- **Observed Clinical Toxicities:** Although described as generally well-tolerated in heavily pretreated CLL/NHL patients without widespread DLTs, Grade ≥3 hematologic treatment-emergent adverse events occurred—notably **neutropenia** (~2.6% treatment-related Grade ≥3), **anemia**, and **thrombocytopenia** (`PMID:34937320`).
- **Unverified / Class Risks:** Quantitative human **hERG IC50** and **DILI** incidence are not published in open Phase 1b summaries. Chronic dual **BTK/ITK** immunosuppression (B-cell dysfunction, Treg depletion, infection risk) combined with **~1 nM RET** inhibition is incompatible with safe geroprotective dosing.