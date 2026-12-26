<!-- task_key=pk_cmax_audit:maob_CHEMBL4297498 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: SSR-150106 (`maob_CHEMBL4297498`)

## 1. Compound & Target Identity
- **Candidate:** **SSR-150106** (`SSR150106`, `SSR150106XB`, `SR150106`)
- **Identifiers:** ChEMBL `CHEMBL4297498` | PubChem `CID 9842945` | CAS `335267-09-9` | DrugBank `DB16204` | InChIKey `ZXXHOPNSTZKWRI-UHFFFAOYSA-N`
- **Target Evaluated:** Monoamine oxidase B (MAO-B) — computational screening hit (`consensus_kcal = -12.561`, `md_verdict = STABLE_BINDER`)
- **Canonical Mechanism:** Investigational Sanofi small-molecule anti-inflammatory / chemokine receptor antagonist (reported CCR1/CCR2 and TNF-α/MCP-1 pathway inhibitor; max clinical phase: **Phase 2**, discontinued/inactive).
- **Physicochemistry:** MW `382.43` g/mol (`C23H21F3N2`), `XLogP = 5.2` (ChEMBL `ALogP = 5.59`), `PSA = 16.13` Å², `HBD = 0`, `HBA = 2`, `Rotatable Bonds = 4` (1 Lipinski Ro5 violation due to lipophilicity).

---

## 2. Human Dosing Regimen & Oral Bioavailability (`%F`)
- **Clinical Dosing Regimen:** Verified in ClinicalTrials.gov **`NCT00545454`** (*ACCORD-RA*, Phase 2, Active Rheumatoid Arthritis, N=79, 4-week double-blind placebo-controlled study):
  - **90 µg (0.09 mg) oral solution once daily (QD)**
  - **90 µg (0.09 mg) oral solution once every other day (OEQD)**
  - Exploratory acute pain clinical literature also references a single **120 µg (0.12 mg)** oral dose.
- **Oral Bioavailability (`%F`):** **Not publicly disclosed.** No FDA/EMA drug label exists (compound was never approved) and PubMed contains **0** peer-reviewed PK publications (`pubmed_pk_safety = []`).

---

## 3. Human Peak Plasma `Cmax`, Protein Binding (`fu`), `t1/2`, and BBB Penetration
- **Published Human PK Parameters:** **Unpublished / proprietary.** Although `NCT00545454` included a secondary outcome tracking weekly *"Plasma levels of SSR150106 and its first metabolite"*, results were never posted on ClinicalTrials.gov (study completed June 2008; last update August 2017) and no quantitative `Cmax`, `AUC`, `%F`, `fu`, or `t1/2` values are available in PubMed, ChEMBL, or PubChem.
- **Theoretical Exposure Ceiling (Upper-Bound Check, Inferred):**
  - A **90 µg** oral dose corresponds to only **235 nmol** (`0.235 µmol`) total administered mass.
  - Even under physically implausible assumptions (`%F = 100%`, zero tissue partitioning, distribution restricted to ~3 L plasma), total plasma concentration could not exceed ~78 nM. For a lipophilic basic amine (`XLogP = 5.2`, `ALogP = 5.59`), typical volumes of distribution are large (`Vd >> 100 L`) and free fraction in plasma (`fu`) is typically very low (`< 0.01–0.02`), implying **total `Cmax` is likely sub-nanomolar to low-nanomolar** and **unbound `Cmax` (`Cmax,u`) is plausibly sub-nanomolar / picomolar (`<< 1 nM`)**.
- **BBB Penetration:** **Unverified (no published human CSF or preclinical `Kp,uu` data).** While low PSA (`16.13` Å²), `HBD = 0`, and MW `382.4` favor passive membrane permeability, high lipophilicity (`XLogP = 5.2`) predicts extensive nonspecific plasma/brain lipid binding and low unbound brain concentration (`Cbrain,u`) at a 90 µg dose.

---

## 4. Target Potency Comparison & ClinicalTrials.gov Aging Audit
- **MAO-B Potency Data:** **None verified.** ChEMBL reports **`0` bioactivity records** (`chembl_total_nM_records = 0`) and `0` curated mechanism records for `CHEMBL4297498`; PubChem BioAssay summary returned no deposited assay data (`404`). SSR-150106 is **not** a validated MAO-B inhibitor, and no experimental `IC50`/`Ki` exists to compare against human `Cmax,u`. Even assuming nanomolar potency, a 90 µg/day oral regimen provides an insufficient exposure margin for chronic CNS MAO-B engagement without verified picomolar potency and high `%F`/`fu`.
- **ClinicalTrials.gov Aging / Age-Related Trials:**
  - **`NCT00545454`** (Phase 2, Rheumatoid Arthritis, COMPLETED, no posted results) is the **only** study on ClinicalTrials.gov (`clinical_trials_count = 1`).
  - **0 trials** exist in neurodegenerative, Parkinson's, cognitive, or aging-specific indications (PubChem notes 2 EU Clinical Trials Register table links, neither with published aging or PK readouts).

---

## 5. Verdict: `PK_LOW_EXPOSURE`
SSR-150106 is assigned **`PK_LOW_EXPOSURE`**: human PK parameters (`%F`, `Cmax`, `fu`, `t1/2`, BBB `Kp,uu`) are completely unpublished, the only verified Phase 2 chronic oral regimen is ultra-low (**90 µg/day** in `NCT00545454`) with high lipophilicity (`XLogP = 5.2`) predicting negligible unbound plasma/CNS concentrations, and **zero** experimental MAO-B potency records exist (`0` ChEMBL activities) to justify target engagement at microgram-scale dosing.