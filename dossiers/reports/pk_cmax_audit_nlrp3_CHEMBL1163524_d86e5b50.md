<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL1163524 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL1163524` (`nlrp3_CHEMBL1163524`)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `nlrp3_CHEMBL1163524`
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `nlrp3`)
- **Primary Identifiers:** `CHEMBL1163524` | PubChem CID `46906281` | BindingDB `BDBM50321136`
- **IUPAC Name:** `3-[4-(4-fluorobenzoyl)piperidine-1-carbonyl]benzenesulfonamide`
- **Canonical SMILES:** `NS(=O)(=O)c1cccc(C(=O)N2CCC(C(=O)c3ccc(F)cc3)CC2)c1`
- **CAS Number / INN:** None assigned (`pubchem_cas: []`; `molecule_pref_name: null`)
- **Development Phase:** Preclinical / Catalog (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null`, `availability_type: -1`, `black_box_warning: 0`)

---

## 2. Human Dosing & Clinical Pharmacokinetics (FDA / EMA / PubMed)
No FDA/EMA drug labels, clinical PK studies, or human dosing regimens exist for `CHEMBL1163524` (PubChem PUG View, ChEMBL, and EuropePMC queries returned `0` clinical PK publications).

| PK Parameter | Verified Human Value | Source / Status |
| :--- | :--- | :--- |
| **Human Oral / OTC / Clinical Dose** | Not applicable (unapproved catalog compound) | ChEMBL (`max_phase: null`, `dosed_ingredient: false`) |
| **Oral Bioavailability (`%F`)** | Not determined in humans | No FDA/EMA label or PubMed PK record |
| **Plasma Protein Binding (`fu`)** | Not determined in humans | No human PK data |
| **Peak Plasma `Cmax` (Total & Unbound)** | Not determined (`N/A`) | No human dosing or PK trials |
| **Terminal Half-Life (`t1/2`)** | Not determined in humans | No human PK data |
| **BBB Penetration** | Not determined experimentally | Computed `TPSA = 97.54 Å²` (borderline/unfavorable for passive CNS entry) |

### Available Preclinical ADME & Physicochemical Data
- **In Vitro Metabolic Stability (ChEMBL Assay `CHEMBL1169305`, Document `CHEMBL1165992`, PMID `20510621`, DOI `10.1016/j.bmc.2010.04.077`):** Intrinsic clearance in human liver microsomes (`CHEMBL613373`, tested at `0.2–1 µM` for `30 min` by HPLC) is **`CLint = 13.0 µL/min/mg`** (`13.0 mL·min⁻¹·g⁻¹`), reflecting low-to-moderate in vitro microsomal turnover.
- **Physicochemical Profile (ChEMBL / PubChem):** Formula `C19H19FN2O4S`, MW `390.44 Da` (`390.4`), `XLogP = 1.9` (`ALogP = 2.21`), `TPSA = 97.54 Å²`, `HBD = 1`, `HBA = 4`, `RotatableBondCount = 4`, `0` Lipinski Ro5 violations, `QED = 0.81`. While oral drug-likeness is favorable on paper, no in vivo animal or human PK (`%F`, `Cmax`, `fu`, `t1/2`, or brain/plasma Kp,uu) has been reported.

---

## 3. Target Potency vs. Unbound Exposure & ClinicalTrials.gov Check
- **Computational Docking / MD Status:** Consensus docking score `-9.251 kcal/mol`, MD verdict `STABLE_BINDER` against `NLRP3`.
- **Experimental Bioactivity (ChEMBL):** Only `1` nM target potency record exists in ChEMBL (`CHEMBL1169304`, PMID `20510621`): human 11-beta-hydroxysteroid dehydrogenase 1 (`CHEMBL4235`) competitive binding **`IC50 > 30,000 nM`** (`> 30 µM`). No experimental `NLRP3` IC50/EC50 or inflammasome IL-1β inhibition data exists for `CHEMBL1163524`.
- **Exposure Comparison:** Because `CHEMBL1163524` has never been dosed in humans, unbound plasma `Cmax` is unestablished (`0 nM` clinically). Thus, an unbound `Cmax / IC50` therapeutic margin against `NLRP3` cannot be achieved or verified without preclinical PK and experimental target validation.
- **ClinicalTrials.gov Audit:** `0` trials found (`clinical_trials_count: 0`; direct ClinicalTrials.gov API v2 query for `CHEMBL1163524 OR BDBM50321136` returned `0` studies, including zero aging or age-related trials).

---

## 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL1163524` (`CID 46906281`) is an unapproved catalog screening compound with no human dosing, `%F`, `fu`, `Cmax`, `t1/2`, BBB data, or clinical trials, and no experimental `NLRP3` potency validation. Although it shows acceptable physicochemical properties and low-to-moderate HLM `CLint` (`13.0 µL/min/mg`), systemic human exposure is completely absent/unestablished, resulting in a **`PK_LOW_EXPOSURE`** audit verdict.