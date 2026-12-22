# Tier 1 Primary Audit: PF-00477736 (`CHEMBL3545137`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*

PF-00477736 (`CHEMBL3545137`, PubChem `CID:135565545`, CAS `952021-60-2` / `1071848-28-6`) is an intravenous (IV) Phase 1 oncology drug candidate and sub-nanomolar **Checkpoint kinase 1 (CHK1)** inhibitor (`Ki = 0.49 nM`). Despite favorable in silico docking against Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`), it carries unacceptable clinical and mechanistic safety liabilities for aging/longevity repurposing, lacks human oral bioavailability data, and has no confirmed biochemical potency against ROCK2.

---

## 2. Computational Docking & Structural Profile
- **Consensus Docking Score (ROCK2, `CHEMBL2973`):** `-10.073 kcal/mol` (Conformer 1: `-10.253 kcal/mol`; Conformer 2: `-9.894 kcal/mol`)
- **Binding Interactions:** `12` total contacts, `4` polar contacts across ATP-binding pocket residues (`ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLY101_A`, `ILE98_A`, `LEU221_A`, `MET169_A`, `PHE103_A`)
- **Novelty & Physicochemical Metrics:** `max_tanimoto = 0.2099` vs. known ROCK2 ligands; MW `419.5 g/mol`, XLogP `1.5`, QED `0.6029`, `4` rotatable bonds
- **MD Status:** Not performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`)

---

## 3. Target Novelty & Known Pharmacology / Off-Targets
- **ROCK2 / Aging Novelty:** PubMed queries returned **0 publications** linking PF-00477736 to ROCK2 inhibition or lifespan/healthspan extension. A recent 2025 study (`PMID:39689385`) reported that PF-477736 modulates vascular smooth muscle cell phenotypic transition via the **Chk1/p53/CD44** pathway, while `PMID:35862656` references computational kinase screening for LIM kinase-1. No experimental ROCK2 `IC50` or `Ki` has been reported in ChEMBL/PubMed (ChEMBL REST API returned HTTP 500/timeout during lookup).
- **Primary Pharmacology & Off-Targets:** PF-00477736 is a potent, ATP-competitive **CHK1** inhibitor (`Ki = 0.49 nM`, `PMID:18723486`) with ~100-fold selectivity over **CHK2** (`Ki = 47 nM`, `PMID:18723486`) and documented off-target inhibition of **VEGFR2**, **Fms**, and **Aurora-A** at higher concentrations (`PMID:18723486`, `PMID:19584159`). Any hypothetical micromolar/nanomolar ROCK2 binding would occur alongside complete systemic CHK1 blockade.

---

## 4. Pharmacokinetics, Oral Bioavailability (%F), and Exposure vs. Affinity
- **Route of Administration & Human Oral %F:** Human oral bioavailability (`%F`) and oral plasma `Cmax` are **unknown / unestablished** because PF-00477736 was developed exclusively for **intravenous (IV) infusion**.
- **Clinical Dosing (`NCT00437203`):** Administered as a 3-hour or 24-hour IV infusion on Days 1 & 8 (14- or 21-day cycles) as monotherapy in Cycle 0, or on Days 2 & 9 with IV gemcitabine (750–1250 mg/m²) in 21-day cycles (N=43 enrolled, advanced solid tumors). The Phase 1 maximum tolerated dose (MTD) in combination with gemcitabine over a 24-hour IV infusion was reported at `270 mg`.
- **Unbound Cmax vs. ROCK2 Affinity:** Without human oral PK or measured ROCK2 `Ki`/`IC50`, therapeutic window modeling for oral aging regimens is not possible; furthermore, even low systemic exposure sufficient to engage a sub-nanomolar target like CHK1 (`Ki = 0.49 nM`) precludes safe non-oncology dosing.

---

## 5. Clinical Safety, Trial Status & Commercial Availability
- **Clinical Development Status:** `NCT00437203` (Phase 1) is **`TERMINATED`** (closed to enrollment May 17, 2010 for Pfizer business reasons; one patient continued until April 19, 2011 for complete response, with closure notes stating it was not prompted by safety/efficacy concerns).
- **Cytotoxicity & Genome-Stability Risk:** Abrogation of S and G2/M DNA-damage checkpoints via CHK1 inhibition forces cells with replication stress or DNA lesions prematurely into mitosis, causing replication fork collapse and mitotic catastrophe (`PMID:18723486`, `PMID:39239809`, `PMID:38965423`). In Phase 1 clinical testing (`NCT00437203`), dose-limiting toxicities included **neutropenia**, **thrombocytopenia**, and **elevated lipase**; myelosuppression is a recognized class toxicity of CHK1/DDR inhibitors due to high turnover in hematopoietic progenitors (`PMID:38965423`). Chronic or intermittent checkpoint abrogation is antithetical to tissue homeostasis and genomic integrity in aging organisms.
- **Commercial / OTC Status:** Discontinued investigational oncology drug (`CAS 952021-60-2`, `1071848-28-6`); **not approved** and **not available OTC**, sold solely as a laboratory research chemical.

---

## 6. Key References
- `PMID:18723486` — Blasina A et al., *Mol Cancer Ther* (2008): Biochemical characterization (`CHK1 Ki = 0.49 nM`, `CHK2 Ki = 47 nM`) and DNA-damage checkpoint abrogation.
- `PMID:19584159` — Zhang C et al., *Clin Cancer Res* (2009): Preclinical PK/PD and docetaxel potentiation in xenografts.
- `PMID:39689385` — *Tissue Cell* (2025): PF-477736 modulation of VSMC phenotypic transition via Chk1/p53/CD44.
- `PMID:39239809` — *Int J Cancer* (2025) & `PMID:38965423` — *Br J Cancer* (2024): CHK1 inhibition triggering replication fork collapse and HRD/DDR cytotoxicity.
- `PMID:35862656` — *J Biomol Struct Dyn* (2023): Kinase pharmacophore/docking context.
- `NCT00437203` — ClinicalTrials.gov Phase 1 IV PF-00477736 + gemcitabine trial (`TERMINATED`).