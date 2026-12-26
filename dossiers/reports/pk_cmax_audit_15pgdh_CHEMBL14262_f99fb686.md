<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14262 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: `15pgdh_CHEMBL14262` (`CHEMBL14262`)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `15pgdh_CHEMBL14262` | **ChEMBL ID:** `CHEMBL14262` | **PubChem CID:** `54681367`
- **IUPAC Name:** 4-hydroxy-3-[(4-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one
- **SMILES:** `Cc1ccc(CSc2c(O)cc(-c3ccccc3)oc2=O)cc1`
- **InChIKey:** `PTTRVYOYJOLXDP-UHFFFAOYSA-N` | **Formula / MW:** `C19H16O3S` / `324.40 Da`
- **Development Phase:** **Catalog / Preclinical** (`max_phase: null` in ChEMBL; `0` ChEMBL drug mechanisms; no FDA or EMA approval/label; not an OTC or clinically tested agent).
- **Literature Provenance:** Described in 1995–1996 patent/medicinal chemistry literature (`WO-1995014013-A1`, `WO-1995014014-A2`, `US-6005103-A`, `EP-0729465-B1`; *Bioorg Med Chem Lett* 1996, DOI `10.1016/0960-894X(96)00185-0`, ChEMBL document `CHEMBL1149949`) as an early nonpeptidic 4-hydroxy-2-pyrone HIV-1 protease scaffold.

## 2. Human Clinical Dosing & Pharmacokinetics
Comprehensive queries across ChEMBL, PubChem (`CID 54681367`), EuropePMC/PubMed, and ClinicalTrials.gov confirm **zero human PK, ADME, or safety studies** for `CHEMBL14262`.

| PK Parameter | Verified Value | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **None (Preclinical/Catalog only)** | ChEMBL (`max_phase: null`), ClinicalTrials.gov (`0` trials) |
| **Oral Bioavailability (`%F`)** | **Not determined (N/A)** | EuropePMC / PubMed (`0` hits for InChIKey / name) |
| **Total Plasma `Cmax`** | **Not determined (N/A)** | No human or published animal PK data |
| **Plasma Protein Binding (`fu`)** | **Not determined (N/A)** | No experimental `fu` reported |
| **Unbound Plasma `Cmax,u`** | **Not determined (N/A)** | Cannot be computed without human PK & `fu` |
| **Half-life (`t1/2`)** | **Not determined (N/A)** | No PK characterization |
| **BBB Penetration** | **Not experimentally determined** | No in vivo brain/CSF PK data |

### Physicochemical & Exposure Assessment (Computed Properties Only)
- **ChEMBL / PubChem Descriptors:** `MW = 324.40 Da`, `ALogP = 4.61` (`XLogP = 4.4`), `PSA = 50.44 Å²` (`TPSA = 71.8 Å²` including thioether sulfur), `HBD = 1`, `HBA = 4`, `RTB = 4`, `0` Lipinski Ro5 violations, `QED = 0.71`.
- **Expected ADME liabilities (inferred from scaffold):** Despite Ro5 compliance, the 4-hydroxy-2-pyrone core is a vinylogous carboxylic acid (acidic enol `OH`) combined with a lipophilic `p`-tolylmethylthio and 6-phenyl substituent (`ALogP 4.61`). At physiological pH 7.4, ionization of the 4-hydroxypyrone coupled with high lipophilicity typically promotes high plasma protein binding (low `fu`), potential metabolic vulnerability at the benzylic thioether (`-CH2-S-`) and para-methyl group, and restricted passive BBB penetration.

## 3. Target Potency vs. Human Exposure & ClinicalTrials.gov Context
- **Experimental Bioactivity:** Only 1 ChEMBL/PubChem bioactivity record exists: inhibition of HIV-1 protease (`CHEMBL243`, UniProt `Q72874`) with `IC50 = 4,580 nM` (`4.58 µM`, `pChEMBL = 5.34`, PubChem `AID 162183`).
- **15-PGDH (`HPGD`) Context:** While computational docking (`consensus_kcal = -10.531`) and MD (`STABLE_BINDER`) suggest plausible binding to `15-PGDH`, **no biochemical `IC50` / `Kd` against human `15-PGDH` has been measured**, and **no human unbound `Cmax` exists** to achieve systemic `15-PGDH` target engagement (`Cmax,u / IC50` is unestablished / zero clinically accessible exposure).
- **ClinicalTrials.gov Check:**
  - `CHEMBL14262` / `4-hydroxypyran-2-one`: **0 studies**.
  - Target `15-PGDH` in aging/sarcopenia: Active clinical precedent exists for dedicated `15-PGDH` inhibitors rather than this catalog scaffold—specifically **MF-300** (Epirium Bio Inc.) in `NCT07613684` (Phase 1 SAD/MAD in healthy participants, `COMPLETED`) and `NCT07921420` (Phase 2 for age-related sarcopenia, `NOT_YET_RECRUITING`), alongside recent 2026 musculoskeletal aging reviews (`PMID:43176735`, `PMID:43017731`, `PMID:42680072`) and older biomarker trials (`NCT01465113`, `NCT01647776`).

## 4. Verdict Rationale
- **Verdict:** **`PK_LOW_EXPOSURE`**
- `CHEMBL14262` has never progressed beyond 1996 HIV-1 protease SAR screening (`IC50 = 4.58 µM`). With no human dosing regimen, no `%F`, no `Cmax` (total or unbound), and no experimental `15-PGDH` potency or preclinical PK, human systemic exposure at `15-PGDH` is unestablished and not clinically reachable without full preclinical ADME/PK/Tox and Phase 1 IND development.