<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL28364 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL28364` (`15pgdh_CHEMBL28364`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Compound Identity & Development Status

| Property | Value | Source |
| :--- | :--- | :--- |
| **ChEMBL ID** | `CHEMBL28364` | ChEMBL API |
| **PubChem CID** | `13079670` | PubChem |
| **CAS Registry** | `61439-49-4` | PubChem |
| **DSSTox / Synonyms** | `DTXSID30517530`, `SCHEMBL11257944`, `AKOS002633715` | PubChem |
| **IUPAC Name** | `4-[(4-phenylphenyl)methylamino]benzoic acid` | PubChem |
| **SMILES** | `O=C(O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1` | Task / ChEMBL |
| **Formula / MW** | `C20H17NO2` / `303.36 g/mol` (`303.4`) | ChEMBL / PubChem |
| **Physicochemical** | `XLogP 4.6`, `ALogP 4.66`, `TPSA 49.33 Å²`, `HBD 2`, `HBA 2–3`, `RTB 5`, `QED 0.72` | ChEMBL / PubChem |
| **Clinical Phase** | `Catalog` (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`) | ChEMBL API |
| **In Silico Docking / MD** | Consensus `-10.168 kcal/mol`; `STABLE_BINDER` | Pre-fetched Task Data |

`CHEMBL28364` is a preclinical catalog/screening benzoic acid derivative (`0` Lipinski Ro5 violations). It is **not** an approved drug, OTC product, or clinical-stage candidate.

---

## 2. Human Dosing, Bioavailability (`%F`), Plasma `Cmax`, & BBB Penetration

| PK Parameter | Audit Finding | Evidence Basis |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **None / Not established** | `dosed_ingredient: false`; 0 FDA/EMA labels; 0 human studies |
| **Oral Bioavailability (`%F`)** | **Unknown / Unmeasured in humans** | No human or mammalian PK records in PubMed, EuropePMC, or ChEMBL |
| **Protein Binding (`fu`) & `t1/2`** | **Unknown / Unmeasured** | Carboxylic acid (`XLogP 4.6`) suggests likely high plasma protein binding, unquantified |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Unestablished (`0 nM` documented human exposure)** | Zero human PK datasets identified (`pubmed_pk_safety: []`, EuropePMC `hitCount: 0`) |
| **BBB Penetration** | **Unknown / Unmeasured** | Low `TPSA` (`49.33 Å²`) & MW (`303.36`), but ionized carboxylate at physiological pH typically restricts passive CNS entry; no experimental `Kp,uu` or CSF data |

### Preclinical Literature Trace
The sole primary publication linked to `CHEMBL28364` in ChEMBL (`CHEMBL1122501`) and PubChem BioAssays is **Albright et al., *J Med Chem* 1983, 26(10):1378–1393 (PMID `6604816`, DOI `10.1021/jm00364a009`)**, describing aralkylaminobenzoic acid analogues of **cetaben**. In that study:
- **Cetaben sodium**—not `CHEMBL28364`—was selected for further development as a hypolipidemic/antiatherosclerotic candidate.
- Only **7 preclinical records** exist for `CHEMBL28364`:
  - *In vivo* *Rattus norvegicus* dietary sterol-lowering (`0.025%`, `0.05%`, `0.10%` diet -> `98.0%`, `98.0%`, `90.0%` values; `CHEMBL778123`, `CHEMBL778134`, `CHEMBL778137` / PubChem AIDs `175056`, `175069`, `175072`).
  - *In vivo* *Rattus norvegicus* dietary triglyceride-lowering (`0.025%`, `0.05%`, `0.10%` diet -> `61.0%`, `70.0%`, `42.0%` values; `CHEMBL777352`, `CHEMBL778213`, `CHEMBL778215` / PubChem AIDs `175097`, `175247`, `175249`).
  - *In vitro* Sterol O-acyltransferase 1 (`ACAT`) inhibition: `7.0%` (`CHEMBL644792` / PubChem AID `31507`).
- No pharmacokinetic parameters (`Cmax`, `AUC`, `%F`, `fu`, `t1/2`, or tissue/brain distribution) were reported in PMID `6604816` or any subsequent indexed study.

---

## 3. Unbound `Cmax` vs. Target Potency (`15-PGDH`) & ClinicalTrials.gov Check

- **15-PGDH Potency Benchmark:** ChEMBL contains **`0` nM activity records** for `CHEMBL28364` against `15-PGDH` (or any human enzyme with `IC50`/`Ki`/`Kd`). Only computational docking (`-10.168 kcal/mol`) and MD (`STABLE_BINDER`) support target engagement; experimental `15-PGDH` `IC50` is **unmeasured**.
- **Exposure Margin (`Cmax,u / IC50`):** Cannot be satisfied or computed because human dosing does not exist (`Cmax,u` = unestablished / `0 nM` clinical exposure) and target `IC50` has not been experimentally determined.
- **ClinicalTrials.gov Audit:**
  - Queries for `CHEMBL28364`, `61439-49-4`, and `DTXSID30517530` returned **`0` clinical trials** (including `0` aging or age-related trials).
  - For target context, searching `"15-PGDH"` broadly on ClinicalTrials.gov returns 5 studies evaluating indirect modulators/biomarkers (`NCT01465113`, `NCT01661764`, `NCT01647776`, `NCT01403103`, `NCT00923949`), none involving `CHEMBL28364` or aging indications.

---

## 4. Conclusion & Verdict

**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL28364` (`CAS 61439-49-4`) is an unapproved, non-clinical catalog molecule whose sole literature evidence dates to a 1983 rat dietary lipid screen (PMID `6604816`) where a different analogue (cetaben sodium) was advanced. With no FDA/EMA label, no human clinical trials, no established oral dose, unknown `%F`, unknown `fu`, and zero measured human `Cmax` or `15-PGDH` `IC50`, human systemic and CNS exposure cannot be verified or achieved without full preclinical ADME/PK, enzymatic `15-PGDH` validation, and IND-enabling toxicology.