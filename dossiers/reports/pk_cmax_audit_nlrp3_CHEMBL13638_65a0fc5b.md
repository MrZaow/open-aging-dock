<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL13638 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL13638` (NLRP3)

## 1. Compound Identity & Development Status
- **Candidate / ChEMBL ID**: `CHEMBL13638` (PubChem CID `11036845`)
- **IUPAC Name**: `1-(3-cyanophenyl)-3-[3-[(3-cyanophenyl)carbamoylamino]cyclohexyl]urea`
- **InChIKey**: `QNTKYCSCAPMCNS-UHFFFAOYSA-N`
- **SMILES**: `N#Cc1cccc(NC(=O)NC2CCCC(NC(=O)Nc3cccc(C#N)c3)C2)c1`
- **Clinical Phase / Regulatory Status**: `Catalog` (`max_phase = null`); no FDA/EMA drug label, no CAS registry number indexed in PubChem, and no clinical or OTC status.
- **Physicochemical Profile (ChEMBL / PubChem)**:
  - Molecular Formula / Weight: `C22H22N6O2` / `402.46 g/mol`
  - Lipophilicity: `XLogP = 2.4` (PubChem), `ALogP = 3.68` (ChEMBL)
  - Polar Surface Area / H-Bonding: `TPSA = 129.84 Å²`, `HBD = 4`, `HBA = 4`, `Rotatable Bonds = 4` (`0` Lipinski Ro5 violations, `QED = 0.62`)

---

## 2. Human Dosing, Oral Bioavailability (%F), and Plasma PK (`Cmax` & BBB)
A search across ChEMBL, PubChem, PubMed, and FDA/EMA records found **zero clinical or animal pharmacokinetic studies** for `CHEMBL13638` (`QNTKYCSCAPMCNS-UHFFFAOYSA-N`):

| PK Parameter | Verified Value | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **None / N/A** (never tested in humans) | ChEMBL (`max_phase = null`), ClinicalTrials.gov |
| **Oral Bioavailability (`%F`)** | **Unknown / Not reported** | No human or preclinical PK data in PubMed/ChEMBL |
| **Plasma Protein Binding (`fu`)** | **Unknown / Not reported** | No ADME/PK dataset indexed |
| **Human Peak Plasma `Cmax` (Total)** | **N/A (0 nM established)** | No clinical exposure data |
| **Human Peak Plasma `Cmax` (Unbound)** | **N/A (0 nM established)** | Cannot be calculated without human dosing/`%F`/`fu` |
| **Half-Life (`t1/2`)** | **Unknown / Not reported** | No PK publications found |
| **BBB Penetration** | **Unmeasured; predicted low** | `TPSA = 129.84 Å²` and `HBD = 4` exceed typical CNS MPO thresholds (`TPSA < 90 Å²`, `HBD ≤ 2–3`) |

---

## 3. Target Potency vs. Unbound `Cmax` & ClinicalTrials.gov Check
- **Experimental Bioactivity**: ChEMBL contains **0 nM potency records** (`chembl_total_nM_records = 0`) and only **1 experimental record** total (Document `CHEMBL1136731`, PubChem AID `54729`; Wu et al., *J. Med. Chem.* 2003, 46(7):1112–1115, PMID `12646018`, DOI `10.1021/jm020409u`), showing weak **22.0% inhibition of Peptidyl-prolyl cis-trans isomerase A (cyclophilin A)** with no IC50/Ki determined.
- **NLRP3 Potency Comparison**: There is **no experimentally validated NLRP3 IC50/Kd** for `CHEMBL13638`; target association rests solely on in silico screening (`consensus_kcal = -9.356`, `md_verdict = STABLE_BINDER`). Because human unbound `Cmax` is non-existent/unestablished (`N/A`), unbound exposure cannot be confirmed to cover any plausible nanomolar/micromolar NLRP3 potency threshold.
- **ClinicalTrials.gov**: **0 trials** (`clinical_trials_count = 0`) identified for `CHEMBL13638`, `QNTKYCSCAPMCNS-UHFFFAOYSA-N`, or its IUPAC name across aging or age-related indications.

---

## 4. Audit Conclusion & Verdict
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **Rationale**: `CHEMBL13638` is an unapproved, non-clinical catalog bis-arylurea (`max_phase = null`) lacking any human dosing, oral bioavailability (`%F`), protein binding (`fu`), or plasma `Cmax` data, and has zero ClinicalTrials.gov entries. Additionally, its high polar surface area (`129.84 Å²`) and `4` H-bond donors (symmetrical bis-urea scaffold) represent unfavorable physicochemical liabilities for oral absorption and BBB penetration required for central/systemic NLRP3 engagement.