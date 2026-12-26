<!-- task_key=pk_cmax_audit:ephx2_CHEMBL3317853 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL3317853` (EPHX2 / sEH)

## 1. Candidate Identity & Development Status
- **Candidate ID:** `ephx2_CHEMBL3317853` (`CHEMBL3317853`, PubChem **CID 49852187**)
- **IUPAC Name:** 3-methyl-N-[3-[[4-(trifluoromethyl)benzoyl]amino]phenyl]benzamide
- **Synonyms:** `KUC108593N`, `BDBM50050535`, `KSC-19-197`
- **SMILES:** `Cc1cccc(C(=O)Nc2cccc(NC(=O)c3ccc(C(F)(F)F)cc3)c2)c1`
- **Molecular Formula / MW:** `C22H17F3N2O2` / `398.38 g/mol`
- **Development Phase:** `Catalog` (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null` in ChEMBL; no FDA or EMA label)
- **Target & Computational Prior:** Soluble epoxide hydrolase (`sEH / EPHX2`), docking `consensus_kcal = -11.13`, `md_verdict = null`.

---

## 2. Human Dosing, Oral Bioavailability (%F), & PK Parameters
No FDA/EMA prescribing information, Phase 1–3 clinical PK datasets, or PubMed/EuropePMC PK publications exist for `CHEMBL3317853` (`pubmed_pk_safety: []`, `pubmed_novelty: []`, EuropePMC exact-synonym hits: `0`).

| Parameter | Verified Human Value | Evidence / Notes |
| :--- | :--- | :--- |
| **Human Oral / OTC / Clinical Dose** | **None (Not dosed in humans)** | Preclinical catalog bis-amide (`Catalog`, `dosed_ingredient: false`) |
| **Oral Bioavailability (%F)** | **Not determined (N/A)** | No human or published animal PK data located |
| **Plasma Protein Binding (fu)** | **Not determined (N/A)** | High lipophilicity (`XLogP 4.8`, ChEMBL `ALogP 5.52`) suggests high protein binding / low `fu` |
| **Peak Plasma Cmax (Total)** | **Not determined (N/A)** | No human clinical PK exposure data |
| **Peak Plasma Cmax (Unbound)** | **Not determined (0 nM established)** | Cannot be verified in humans |
| **Half-life (t1/2)** | **Not determined (N/A)** | No human or preclinical clearance data published |
| **BBB Penetration (Kp,uu)** | **Not determined (N/A)** | Physicochemical profile: `PSA 58.20 A^2`, `HBD 2`, `HBA 2`, `MW 398.38`, `RTB 4` (within passive CNS bounds, but untested in vivo) |

---

## 3. Potency Comparison & Bioactivity Evidence
- **Experimentally Verified Bioactivity (`CHEMBL3317853`):**
  - Only one ChEMBL literature source exists: `CHEMBL3351482` (**PMID: 25017033**, Flaherty et al., *Bioorg. Med. Chem. Lett.* 2014, 24(16):3968–3973), describing optimization of bis-amide TASK-1 potassium channel inhibitors.
  - **Potassium channel subfamily K member 3 / TASK-1 (`CHEMBL2321613`):** `IC50 > 3000.0 nM` (`20.2%` inhibition at `3 uM` in CHO thallium flux assay).
  - **Potassium channel subfamily K member 9 / TASK-3 (`CHEMBL2321614`):** `IC50 > 30000.0 nM`.
  - **PubChem BioAssays (CID 49852187):** `Inactive` across confirmatory KCNK9, hERG, and KCNQ2 FluxOR screens (`AID 540321`, `AID 540322`, `AID 540323`, `AID 540324`, `AID 588800`).
- **EPHX2 (sEH) Potency vs. Unbound Human Cmax:**
  - **EPHX2 experimental IC50/Ki:** **None reported** (only in silico consensus score `-11.13 kcal/mol`; no biochemical or cellular sEH assay data).
  - **PK Margin Assessment:** Because `CHEMBL3317853` has **zero established human dosing or unbound plasma Cmax** (`N/A` / `0 nM`) and unverified biochemical potency against EPHX2, the unbound human `Cmax / IC50` ratio cannot meet chronic or pulse target engagement thresholds. Additionally, `ALogP = 5.52` (1 Lipinski Rule-of-5 violation) poses solubility and high plasma protein binding risks for oral formulation.

---

## 4. ClinicalTrials.gov Check
- **Compound-specific trials (`CHEMBL3317853` / `KUC108593N` / `KSC-19-197`):** **`0` trials** (`clinical_trials_count: 0`).
- **Target-class context (distinct sEH/EPHX2 inhibitors):** Other clinical sEH inhibitors have been evaluated in humans—e.g., `NCT00847899` (Phase 2, hypertension & impaired glucose tolerance), `NCT01762774` (Phase 1, GSK2256294 PK/PD), and `NCT03318783` (Phase 1/2, subarachnoid hemorrhage)—confirming clinical tractability for the EPHX2 target class, though none involve `CHEMBL3317853`.

---

## 5. Audit Conclusion
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL3317853` (CID 49852187) is a preclinical catalog bis-amide (`PMID: 25017033`) with no FDA/EMA approval, no human clinical trials, no published PK parameters (dose, `%F`, `fu`, `Cmax`, `t1/2`, BBB), and no experimental EPHX2 potency data. Absent any human exposure data and facing lipophilicity liability (`ALogP 5.52`), human unbound exposure is unestablished/insufficient for EPHX2 target engagement.