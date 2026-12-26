<!-- task_key=pk_cmax_audit:cd38_CHEMBL125343 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Executive Summary & Verdict

- **Candidate:** `CHEMBL125343` (PubChem `CID 44351048`, BindingDB `BDBM50001388`)
- **Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`)
- **Development Phase:** `Catalog` (Preclinical SAR compound; `max_phase: null`, no CAS number assigned in PubChem, no FDA/EMA label)
- **Computational Profile:** `consensus_kcal = -11.672 kcal/mol` (`STABLE_BINDER`)
- **Verdict:** **`PK_LOW_EXPOSURE`**

`CHEMBL125343` is an unapproved, non-clinical camphorsulfonyl spiroindenepiperidine derivative reported once in medicinal chemistry literature (`PMID: 1331449`). Because it has never entered human clinical development, there is no established human oral dose, oral bioavailability (`%F`), plasma protein binding (`fu`), peak plasma `Cmax` (total or unbound), half-life, or BBB penetration data.

---

## 1. Human Dosing, Oral Bioavailability (`%F`), and Regulatory Status

| Parameter | Observed Data | Source / Verification |
| :--- | :--- | :--- |
| **FDA / EMA Label** | None (`max_phase: null`, `pref_name: null`) | ChEMBL API (`CHEMBL125343`) |
| **Typical Human Oral Dose** | None established (preclinical catalog/SAR compound) | ChEMBL / PubMed / ClinicalTrials.gov |
| **Oral Bioavailability (`%F`)** | Not determined in humans or published preclinical PK | `pubmed_pk_safety: []`; `PMID: 1331449` |
| **Clinical Trials (Aging / General)** | `0` trials registered | ClinicalTrials.gov (`clinical_trials_count: 0`) |

**Literature Origin (`CHEMBL1125325` / `PMID: 1331449`):**  
`CHEMBL125343` (`7,7-dimethyl-1-[3-phenylspiro[1H-indene-1,4'-(hexahydropyridine)]-1-ylsulfonylmethyl]-(1S,4R)-bicyclo[2.2.1]heptan-2-one`) comes from Evans et al. (*J. Med. Chem.* 1992, `DOI: 10.1021/jm00099a020`, `PMID: 1331449`), Merck's discovery series on nonpeptide spiroindenepiperidine oxytocin receptor antagonists (which later yielded orally bioavailable leads such as `L-366,509`). In that study, `CHEMBL125343` itself showed no meaningful receptor affinity:
- **Oxytocin receptor** (`CHEMBL3996`, rat uterine tissue): `IC50 > 10,000 nM`
- **Vasopressin V1 receptor** (`CHEMBL2096622`, rat liver): `IC50 > 100,000 nM`
- **Vasopressin V2 receptor** (`CHEMBL2096622`, rat kidney): `IC50 > 100,000 nM`

No follow-up PubMed publications or clinical PK studies exist for `CHEMBL125343`.

---

## 2. Plasma `Cmax`, Protein Binding, Half-Life, and BBB Penetration

- **Human Total & Unbound `Cmax`:** **Unknown / Not applicable** (0 human dosing records; no PK assays reported in PubMed or ChEMBL).
- **Protein Binding (`fu`) & Half-Life (`t1/2`):** **Not experimentally measured.**
- **Physicochemical & BBB Risk Profile:**
  - Formula: `C29H33NO3S` | MW: `475.65 g/mol` (`475.6`)
  - Lipophilicity: `XLogP = 4.9` (PubChem) / `ALogP = 5.19` (ChEMBL; 1 Lipinski Ro5 violation)
  - Polar Surface Area: `PSA = 54.45 Å²` | `HBD = 0` | `HBA = 3` | `RotatableBondCount = 4`
  - **PK/BBB Assessment:** Although low `PSA` (`54.45 Å²`) and `HBD = 0` are permissive for passive membrane diffusion, high lipophilicity (`XLogP 4.9`, `ALogP 5.19`) predicts poor aqueous solubility, extensive plasma protein binding (very low `fu`), and high susceptibility to hepatic CYP-mediated first-pass clearance. No experimental brain-to-plasma (`Kp` or `Kp,uu`) data exist.

---

## 3. Unbound `Cmax` vs. Predicted CD38 Potency & Next Steps

- **Potency Gap:** `CHEMBL125343` scored `-11.672 kcal/mol` (`STABLE_BINDER`) against `CD38` in docking/MD, which theoretically corresponds to low-nanomolar binding if confirmed biochemically, yet **no experimental CD38 IC50/Ki exists** and **verified human unbound `Cmax` is absent (`0 nM` clinically)**.
- **Workarounds & De-risking Recommendations:**
  1. **Experimental Target Validation:** Run a direct human `CD38` enzymatic/NADase inhibition assay (and cytotoxicity counter-screen) to confirm whether the `-11.672 kcal/mol` pose translates to sub-micromolar potency.
  2. **Preclinical ADME/PK Triage:** Measure kinetic aqueous solubility, human liver microsome (HLM) intrinsic clearance, `fu,plasma`, and Caco-2/MDCK permeability before animal dosing.
  3. **Formulation / MedChem Workaround:** Due to `XLogP 4.9` / `ALogP 5.19`, oral administration in preclinical models would likely require lipid-based vehicles or amorphous solid dispersion (ASD), or polarity-improving structural optimization to reduce LogP below `3.5`.