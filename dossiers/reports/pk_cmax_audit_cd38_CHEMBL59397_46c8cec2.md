<!-- task_key=pk_cmax_audit:cd38_CHEMBL59397 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: `CHEMBL59397` (`cd38_CHEMBL59397`)

### 1. Executive Verdict
**Verdict:** `PK_LOW_EXPOSURE`

`CHEMBL59397` is an unapproved, preclinical catalog small molecule (`max_phase: null`, PubChem `CID 14969530`, InChIKey `DKQSFOJXTNEPGS-UHFFFAOYSA-N`) with **zero human clinical, pharmacokinetic, or safety data** in FDA/EMA labels, PubMed, or ClinicalTrials.gov. Because no human dosing regimen, oral bioavailability (`%F`), plasma protein binding (`fu`), or plasma `Cmax` (total or unbound) has ever been established, systemic exposure at the target (`CD38`) cannot be verified as reachable.

---

### 2. Compound Identification & Physicochemical Profile
- **ChEMBL ID:** `CHEMBL59397` (`pref_name: null`, `max_phase: null`, `phase: Catalog`)
- **PubChem CID:** `14969530` (Synonyms: `CHEMBL59397`, `SCHEMBL27302473`, `BDBM50045159`; Patent xref: `CN-1036394-C`)
- **IUPAC Name:** `4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide`
- **SMILES:** `NC(=O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1`
- **Molecular Formula / Weight:** `C22H23N3O3` / `377.44 g/mol`
- **Descriptors (ChEMBL / PubChem):** `ALogP = 2.37` (`XLogP = 1.8`), `TPSA = 83.71 Å²`, `HBD = 1`, `HBA = 3`, `RTB = 3`, `Ro5 violations = 0`, `QED = 0.89`.

---

### 3. Human PK Parameters & Regulatory / Clinical Status

| Parameter | Verified Value | Source / Evidence |
| :--- | :--- | :--- |
| **Regulatory Approval / Labels** | None (`max_phase: null`) | ChEMBL `CHEMBL59397` |
| **Human Oral Dosing Regimen** | N/A (not dosed in humans) | PubMed (`0` PK hits), ClinicalTrials.gov (`0` trials) |
| **Oral Bioavailability (`%F`)** | Unknown / unmeasured in humans | No human PK data (only 1993 rat SAR paper PMID `8393113`) |
| **Plasma Protein Binding (`fu`)** | Unknown / unmeasured | No experimental ADME/PK records |
| **Peak Plasma `Cmax` (Total & Unbound)** | Unknown / unmeasured (`0` verified human exposure) | No human PK studies |
| **Elimination Half-Life (`t1/2`)** | Unknown / unmeasured | No human PK studies |
| **BBB Penetration** | Unknown / unmeasured (`TPSA = 83.71 Å²`, primary amide `HBD = 1` suggests moderate-to-low CNS likelihood vs <60–70 Å² CNS benchmarks, unverified) | ChEMBL / PubChem descriptors |

---

### 4. Target Potency Comparison (`CD38` vs. Known Bioactivity) & ClinicalTrials.gov
- **Preclinical Literature & Bioactivity (`CHEMBL1126733`, PMID `8393113`, DOI `10.1021/jm00066a010`, *J. Med. Chem.* 1993):**
  - `CHEMBL59397` belongs to a 1-(1-substituted 4-piperidyl)-3,4-dihydro-2(1H)-quinolinone series synthesized as nonpeptide arginine vasopressin (AVP) V1 receptor antagonists structurally related to OPC-21268.
  - Only **2 ChEMBL bioactivity records** exist (rat liver [³H]-AVP displacement):
    - **Vasopressin V1a receptor (`CHEMBL2868`):** `IC50 = 11,000 nM` (`11 µM`, `pChEMBL = 4.96`).
    - **Vasopressin V2 receptor (`CHEMBL3766`):** `IC50 > 100,000 nM` (`>100 µM`).
- **CD38 Target Potency vs. Human Unbound `Cmax`:**
  - `CHEMBL59397` has **no experimental CD38 IC50/Ki** data (candidate score relies solely on in silico docking `-10.579 kcal/mol` and MD `STABLE_BINDER`).
  - Even assuming sub-micromolar biochemical potency on CD38 were later demonstrated, **unbound human `Cmax` is unestablished (`N/A` / `0` verified exposure)**, preventing any `Cmax,u / IC50` coverage calculation. Furthermore, its weak `11 µM` V1a affinity offers no confirmed pharmacological starting point in humans.
- **ClinicalTrials.gov Check:**
  - Queries for `CHEMBL59397`, `DKQSFOJXTNEPGS`, and `4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide` returned **`0` studies** (`clinical_trials_count: 0`), confirming no aging or disease trials exist for this molecule.

---

### 5. Audit Conclusion
Because `CHEMBL59397` has no FDA/EMA label, no human clinical trials, and no measured human oral `%F`, `fu`, `t1/2`, BBB permeability, or plasma `Cmax`, human target engagement of CD38 cannot be supported. Classification: **`PK_LOW_EXPOSURE`**.