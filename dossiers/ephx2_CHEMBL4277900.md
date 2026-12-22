# Primary Audit: Crozbaciclib (`CHEMBL4277900`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or intermittent geroprotective pulsing)*

---

## 1. Compound & Target Identity
- **Candidate:** **Crozbaciclib** (`CHEMBL4277900`, development code **GLR2007** / `GLR2007-237FA`), PubChem `CID 129202507`, `CAS 2099128-41-1`, formula `C28H30F2N6`, MW `488.59 Da` (`XLogP = 4.6`, ChEMBL `alogp = 6.29`, `PSA = 66.30 Å²`, `QED = 0.4677`, `4` rotatable bonds, `1` Lipinski Ro5 violation).
- **Commercial / OTC Status:** **Investigational Phase 1b/2 oncology drug** (unapproved; no OTC or dietary supplement availability; available only as a chemical research reagent).
- **Target:** **Soluble epoxide hydrolase (sEH / EPHX2)** (`CHEMBL2409`, UniProt `P34913`), a bifunctional enzyme whose inhibition stabilizes anti-inflammatory epoxyeicosatrienoic acids (EETs) and has been studied in neuroinflammation/Alzheimer's models (`PMID:33298560`, `PMID:23020295`) and neuropathic pain (`PMID:33550801`).

---

## 2. Novelty & Computational Binding Profile
- **Literature Novelty:** EuropePMC search confirms **0 prior publications** linking `GLR2007` or `crozbaciclib` with `EPHX2`, `soluble epoxide hydrolase`, or `sEH`. In ChEMBL, `CHEMBL4277900` has **0 recorded bioassays** against `CHEMBL2409`.
- **In Silico Docking & MD:**
  - Consensus docking score: **`-12.334 kcal/mol`** (`conf1 = -12.112 kcal/mol`, `conf2 = -12.556 kcal/mol`) with high structural novelty (`max_tanimoto = 0.1474`).
  - Binding interface: `13` contacts (`5` polar) engaging key pocket residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `TRP336_A`, `SER412_A`, `MET419_A`, `PHE497_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`).
  - MD simulation: `STABLE_BINDER` (`RMSD mean = 1.935 Å`, `md_interaction_kcal = -40.76 kcal/mol`).

---

## 3. Pharmacology & Off-Target Liability (ChEMBL)
Crozbaciclib is a **sub-nanomolar/low-nanomolar CNS-penetrant CDK4/6 inhibitor** engineered for glioblastoma and solid tumors (`PMID:36033522`), with major canonical and off-target kinase activities in ChEMBL (`26` nM records total):

| Target | ChEMBL ID | Metric | Potency (`nM`) | `pChEMBL` |
| :--- | :--- | :--- | :--- | :--- |
| **CDK6 / cyclin D3** | `CHEMBL2111448` | `IC50` | `0.73–1.0 nM` | `9.00–9.14` |
| **CDK4 / cyclin D1** | `CHEMBL1907601` | `IC50` | `3.0 nM` | `8.52` |
| **U-87 MG (GBM cell proliferation)** | `CHEMBL614247` | `IC50` / `Emax` | `15.3 nM` / `41.15 nM` | `7.82` |
| **MAP3K14 (NIK)** | `CHEMBL5888` | `IC50` | `45.0 nM` | `7.35` |
| **JAK3** | `CHEMBL2148` | `IC50` | `154.0 nM` | `6.81` |
| **CDK2 / cyclin E1** | `CHEMBL1907605` | `IC50` | `2,321.0 nM` | `5.63` |
| **CDK1 / Cyclin A & CDK2 / Cyclin E2** | `CHEMBL3038467` / `CHEMBL4523633` | `IC50` | `2,707.0 nM` | `5.57` |

**Implication:** Even if Crozbaciclib inhibits `EPHX2` in vitro at sub-micromolar or micromolar concentrations (currently unverified experimentally), any exposure achieving `EPHX2` occupancy would completely saturate **CDK6 (`0.73 nM`)** and **CDK4 (`3.0 nM`)**, induce potent cell-cycle arrest (`15.3 nM` in U-87 MG), and cross-inhibit **MAP3K14 (`45 nM`)** and **JAK3 (`154 nM`)**.

---

## 4. Pharmacokinetics, Bioavailability & Clinical Trial Status
- **Preclinical PK:** ChEMBL records rodent `Cmax = 274.26 nM` (`CHEMBL376` rat, `CHEMBL375` mouse) and ADMET `Cmax = 1,674.21 nM` (`CHEMBL612558`). In `PMID:36033522`, oral GLR2007 (`50 mg/kg`) suppressed orthotopic GBM xenografts by `95.9%` (`P < 0.001`) and showed radiolabeled **brain-to-plasma total ratios of `2.3–4.5-fold`** at 2–6 h in rats.
- **Human PK Gap:** ClinicalTrials.gov trial **`NCT04444427`** (*Phase 1b/2, Gan and Lee Pharmaceuticals, USA; NSCLC & GBM; oral once daily for 21 days followed by a 7-day treatment holiday*) is marked `COMPLETED`, but **`HasResults: False`** and no peer-reviewed human oral bioavailability (`%F`), unbound plasma `Cmax`, human `fu`, MTD, or clinical adverse event tables have been published (`PMID:43026898` notes clinical CDK4/6i progress in GBM remains limited).

---

## 5. Safety & Regimen Assessment
1. **Severe Mechanism-Based Toxicity Risk:** As a potent CDK4/6 inhibitor (`0.73–3.0 nM`) requiring a `21-day on / 7-day off` oncology holiday in `NCT04444427` to allow bone marrow recovery, Crozbaciclib carries class-defining **myelosuppression (neutropenia, leukopenia)** and gastrointestinal toxicity, compounded by **`45 nM` MAP3K14** and **`154 nM` JAK3** immune-signaling off-targets and active CNS accumulation (`2.3–4.5×` brain/plasma in rats).
2. **Unacceptable Repurposing Window:** Dedicated, non-cytostatic clinical sEH inhibitors (e.g., `EC5026`, `PMID:33550801`) exist without nanomolar CDK4/6 cell-cycle arrest.
3. **Conclusion:** Classified as **`REJECTED_CLINICAL_SAFETY`** for both chronic daily and intermittent aging/geroprotective regimens. Only structure-based scaffold hopping (removing the aminopyrimidine CDK4/6 hinge-binding motif while retaining the `max_tanimoto = 0.1474` sEH pharmacophore) could merit future exploratory chemistry.