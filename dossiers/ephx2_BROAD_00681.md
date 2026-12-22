## Tier 1 Primary Audit: BFH772 (`ephx2_BROAD_00681`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `sEH`)

### 1. Candidate & Target Identity
- **Compound**: **BFH772** (`BFH-772`, `BROAD_00681`, `CHEMBL4080062`, PubChem `CID 24756034`, CAS `890128-81-1`)
- **Formula / Physicochemical Profile**: `C23H16F3N3O3`, MW `439.39` (`439.4`), `XLogP 4.2` (ChEMBL `alogp 5.19`), `PSA 84.34`, `HBD 2`, `HBA 5`, `RotatableBondCount 5`, `QED 0.4474` (1 Ro5 violation).
- **Aging Target**: **Bifunctional/Soluble epoxide hydrolase 2 (`EPHX2` / `sEH`)**, `CHEMBL2409`, UniProt `P34913` (*Homo sapiens*).
- **Computational Docking**: Consensus `-11.771 kcal/mol` (`conf1 = -11.384`, `conf2 = -12.159`), `max_tanimoto = 0.2195`, `15` contacts (`7` polar) engaging active-site residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `GLY523_A`, `LEU408_A`, `LEU499_A`, `LYS495_A`, `MET339_A`, `MET419_A`, `PHE267_A`). `md_verdict = null` (no MD validation).

---

### 2. PubMed Novelty & Experimental Target Evidence
- **Zero prior `EPHX2`/`sEH` association**: Literature searches in PubMed/EuropePMC for `("BFH772" OR "BFH-772") AND ("EPHX2" OR "epoxide hydrolase" OR "sEH")` returned **0 hits**, and `CHEMBL4080062` has **0 bioactivity entries** against `CHEMBL2409` (`EPHX2`).
- Existing literature describes BFH772 exclusively as a Novartis VEGFR2 kinase inhibitor (`PMID:26629594`, `PMID:29400470`), topical dermatology candidate for rosacea/psoriasis (`PMID:25919144`, `PMID:39168013`), and endothelial barrier tool (`PMID:39158072`). No experimental `EPHX2` `IC50` or `Ki` exists.

---

### 3. ChEMBL Pharmacology & Off-Target Liability
BFH772 is an extremely potent, ATP-competitive **VEGFR2 (`CHEMBL279`) kinase inhibitor** with sub-100 nM off-target activity on other receptor tyrosine kinases (`CHEMBL5252510`, `PMID:26629594`; `CHEMBL4052831`, `PMID:29400470`):
- **Human VEGFR2 (`CHEMBL279`)**: Biochemical `IC50 = 1.3–2.7 nM`; CHO cellular autophosphorylation `IC50 = 4.6 nM`; HUVEC autophosphorylation `IC50 = 3.0 nM`; BaF3 Tel-KDR proliferation `IC50 = 2.0 nM`; VEGF-stimulated HUVEC proliferation **`IC50 < 0.01 nM`** (`< 10 pM`).
- **Critical Species Selectivity Trap**: Mouse VEGFR2 (`CHEMBL3337`) biochemical `IC50 = 1500.0 nM` (`500`-fold weaker than human VEGFR2), meaning preclinical mouse oral tolerability (`3 mg/kg po qd`) drastically underestimates human systemic anti-VEGFR2 toxicity.
- **Sub-100 nM Kinase Off-Targets (`PMID:26629594`)**:
  - **PDGFR-beta (`CHEMBL1913`)**: `IC50 = 30.0 nM` (BALB/3T3 autophosphorylation) and `27.0 nM` (BaF3 Tel-PDGFRbeta).
  - **RET (`CHEMBL2041`)**: `IC50 = 30.0 nM` (NIH3T3 autophosphorylation) and `104.0 nM` (BaF3 PTC3-RET).
  - **c-KIT K642E (`CHEMBL1936`)**: `IC50 = 30.0 nM` (GIST882 cells; WT recombinant `IC50 > 2000.0 nM`).
  - Selectivity >500–1000 nM against VEGFR3 (`1100.0 nM`), VEGFR1 (`1700.0 nM`), EGFR, ERBB2, INSR, IGF1R, and BCR-ABL (`> 500.0 nM`).

---

### 4. Pharmacokinetics, Bioavailability (`%F`), and Unbound `Cmax` vs. Affinity
- **Human Oral PK**: **Unpublished / absent**. Both clinical trials (`NCT00987870`, Phase 1/2 in psoriasis, `n = 15`; `NCT01449591`, Phase 2 in rosacea, `n = 36`) evaluated **topical 1% cream/ointment** formulations rather than oral dosing, and neither trial posted results (`hasResults: False`).
- **Preclinical Rat PK (`PMID:26629594`, `CHEMBL5252510`)**:
  - OFA rat (`1 mg/kg IV`): `T1/2 = 2.5 hr`, `CL = 3.0 mL/min/kg`, `Vdss = 0.63 L/kg`.
  - OFA rat (`3 mg/kg PO`): oral bioavailability **`F = 46.0%`**, `Tmax = 2.0 hr`, `T1/2 = 4.1 hr`, `Cmax/dose = 1.57 uM` (`1570 nM`), `AUC/dose = 13.2 uM·hr`.
- **Exposure vs. Target/Off-Target Comparison**: Even if human plasma protein binding (`fu`) is low (`~0.01–0.05` given `alogp = 5.19` / `XLogP 4.2`), low-milligram oral dosing generating ~15–200 nM unbound plasma `Cmax` would completely saturate human VEGFR2 (`IC50 = 2.7–3.0 nM`, HUVEC `< 0.01 nM`) and engage PDGFR-beta/RET/KIT (`30 nM`), well before any unverified `EPHX2` engagement could be safely achieved.

---

### 5. Clinical Safety, Commercial Status, and Regimen Classification
- **Safety & Mechanistic Conflict**: Although ChEMBL lists `black_box_warning = 0` and no human hERG or DILI dataset is published (chemical SDS notes GHS Oral Cat. 4 `H302` and skin/eye irritation), **systemic VEGFR2/PDGFR-beta/RET/KIT inhibition is a severe clinical safety liability** (hypertension, proteinuria, microvascular rarefaction, impaired wound healing, GI/cardiac toxicity). Furthermore, blocking VEGFR2 (`< 0.01 nM` endothelial antiproliferative potency) directly opposes the vascular/endothelial-protective biology of `EPHX2` (`sEH`) inhibition.
- **Commercial / OTC Availability**: BFH772 (CAS `890128-81-1`) is **not an approved drug and not OTC**; it was discontinued after topical Phase 2 trials and is sold only as a preclinical chemical probe by research suppliers.
- **Regimen Classification**: **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).