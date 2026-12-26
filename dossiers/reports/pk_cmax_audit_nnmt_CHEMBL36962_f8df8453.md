<!-- task_key=pk_cmax_audit:nnmt_CHEMBL36962 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL36962` (NNMT)

## 1. Compound Identity & Regulatory Status
- **Candidate / ChEMBL ID:** `CHEMBL36962` (Task ID: `nnmt_CHEMBL36962`, Queue: `tier_c_promising_followup`)
- **PubChem CID:** `44284966` | **InChIKey:** `DYKVUGYTSFVGRF-UHFFFAOYSA-N`
- **IUPAC Name:** `2-(8-chloro-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid`
- **SMILES:** `O=C(O)Cc1cc(Cl)c2c(c1)CCCN2`
- **Physicochemical Properties:** MW `225.67` Da, XLogP `2.4` (ChEMBL ALogP `2.33`), TPSA `49.33` Å², HBD `2`, HBA `2` (ChEMBL) / `3` (PubChem), rotatable bonds `2`, Ro5 violations `0`, QED `0.81`.
- **Development Phase:** `Catalog` (`max_phase: null`, `first_approval: null`, no CAS number in PubChem, no FDA or EMA drug label, no OTC/clinical registration).

## 2. Human Clinical Dosing & Pharmacokinetic Parameters
A cross-database audit of ChEMBL, PubChem, EuropePMC, and ClinicalTrials.gov confirms **no human clinical studies, no regulatory label, and no published human or preclinical PK data** for `CHEMBL36962`:

| PK Parameter | Verified Human / Preclinical Evidence | Source / Status |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | None (not approved; never entered clinical trials) | ChEMBL (`max_phase: null`), ClinicalTrials.gov (`0` hits) |
| **Oral Bioavailability (`%F`)** | Not reported in human or animal PK literature | EuropePMC (`0` hits), PubChem PUG-View |
| **Plasma Protein Binding (`fu`)** | Not reported (carboxylic acid chemotype likely highly protein-bound) | No experimental data |
| **Peak Plasma `Cmax` (Total & Unbound)** | Not reported (`0` human PK records) | EuropePMC / ChEMBL / PubChem |
| **Elimination Half-Life (`t1/2`)** | Not reported | No experimental data |
| **BBB Penetration (`Kp,uu`)** | Not reported; ionized phenylacetic acid moiety at pH 7.4 typically limits passive CNS permeation despite low MW (`225.67` Da) and TPSA (`49.33` Å²) | No experimental data |

## 3. Target Potency vs. Exposure Comparison (NNMT)
- **Experimental NNMT Potency:** `0` nM-scale target bioactivity records in ChEMBL (`chembl_total_nM_records: 0`). The link to Nicotinamide N-methyltransferase (NNMT) rests solely on *in silico* docking (`consensus_kcal: -8.695` kcal/mol; `md_verdict: null`).
- **Preclinical Literature (`CHEMBL1130455`):** The only ChEMBL-indexed publication is Kohno Y et al. (*Bioorg Med Chem Lett* 1997; 7(12):1519–1524; DOI `10.1016/S0960-894X(97)00262-X`, *"Synthesis and antirheumatic activity of novel tetrahydro-6-quinolineacetic acid derivatives"*). In that study, `CHEMBL36962` was tested only in phenotypic rodent inflammation assays—showing `1.44%` relative inhibition vs. diclofenac-Na (`25` mg/kg PO) in mouse vascular permeability at `100` mg/kg PO (`CHEMBL720148`), and `27.0%`, `20.0%`, and `55.0%` inhibition in rat adjuvant arthritis at `10`, `50`, and `100` mg/kg (`CHEMBL787339`, `CHEMBL878808`, `CHEMBL787338`). The series lead advanced in that paper was `(S)-(+)-8-chloro-1,2,3,4-tetrahydro-2-trifluoromethyl-6-quinolineacetic acid` (`IRA-378`), not `CHEMBL36962`.
- **Exposure-Potency Assessment:** With no human dosing, unknown `%F`, unknown unbound human `Cmax`, and no measured NNMT `IC50`/`Ki`, systemic and CNS target coverage in humans is completely unestablished. Moreover, rodent phenotypic effects required high oral doses (`100` mg/kg PO), consistent with low potency or high clearance.

## 4. ClinicalTrials.gov Audit (Aging & NNMT)
- **Compound Trials:** `0` studies for `CHEMBL36962` or `8-chloro-1,2,3,4-tetrahydroquinolin-6-yl`.
- **Target (`NNMT`) Trials:** Only `2` unrelated/observational records exist for `NNMT`: `NCT04052464` (endometrial biopsy gene expression, Completed) and `NCT01144169` (hydroxychloroquine before surgery in primary renal cell carcinoma, Terminated, Phase 1). No interventional trials test an NNMT inhibitor for aging or age-related indications.

## 5. Audit Verdict
**`PK_LOW_EXPOSURE`** — `CHEMBL36962` is an unapproved catalog/preclinical compound with zero human clinical dosing, unknown oral bioavailability (`%F`), zero reported human total or unbound `Cmax`, no BBB data, and no experimental NNMT potency. It cannot support chronic human target engagement without de novo ADME/PK and biochemical validation.