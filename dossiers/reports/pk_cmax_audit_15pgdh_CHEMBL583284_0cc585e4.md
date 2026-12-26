<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL583284 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: `15pgdh_CHEMBL583284` (`CHEMBL583284`)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `15pgdh_CHEMBL583284` (`CHEMBL583284`, PubChem `CID 24178187`, InChIKey `OTPRETHMSRRHTI-UHFFFAOYSA-N`, depositor alias `MLS-0202011.0001` / `BDBM50299543`)
- **IUPAC Name:** `5-fluoro-2-methoxy-N-quinolin-3-ylbenzenesulfonamide` *(Note: PubChem synonyms also carry a conflicting depositor string `5-Chloro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide`, whereas the canonical SMILES `COc1ccc(F)cc1S(=O)(=O)Nc1cnc2ccccc2c1` and formula `C16H13FN2O3S` confirm the 5-fluoro analog.)*
- **Development Phase:** `Catalog` (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`). No FDA or EMA drug label exists.
- **Physicochemical Profile (ChEMBL / PubChem):** MW `332.36` g/mol (`332.4`), `XLogP 2.8` (`ALogP 3.18`), `TPSA 68.29 Å²`, `HBD 1`, `HBA 4`, `RotBonds 4`, Lipinski `Ro5 violations: 0`, `QED 0.80`.

## 2. Human Dosing, Bioavailability (`%F`), `Cmax`, and BBB Penetration
No human clinical, OTC, or animal pharmacokinetic studies were found in PubMed, ChEMBL, PubChem, or FDA/EMA repositories for `CHEMBL583284` / `CID 24178187`:

| PK Parameter | Verified Value / Status | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | None established (preclinical catalog compound) | ChEMBL (`max_phase: null`), ClinicalTrials.gov (`0` trials) |
| **Oral Bioavailability (`%F`)** | Unknown / unmeasured | No PubMed PK or FDA/EMA label data |
| **Plasma Protein Binding (`fu`)** | Unknown / unmeasured | No ADME/PK studies identified |
| **Total Human `Cmax`** | Unestablished (`0 nM` clinical exposure) | No human dosing or PK data |
| **Unbound Human `Cmax`** | Unestablished (`0 nM` clinical exposure) | No human dosing or `fu` data |
| **Elimination Half-Life (`t1/2`)** | Unknown / unmeasured | No *in vivo* PK data |
| **BBB Penetration (`Kp,uu` / CSF)** | Unknown / unmeasured (`TPSA 68.29 Å²`, `MW 332.36`, `XLogP 2.8` are permissive in principle, but unverified *in vivo*) | Calculated descriptors only; no brain PK measurements |

## 3. Potency Comparison vs. Unbound Human `Cmax` & Literature Evidence
- **Primary Screening / Literature History:** Only **3** ChEMBL bioactivity records exist for `CHEMBL583284`, all showing lack of activity (`IC50 > 10,000 nM`):
  - Tissue-nonspecific alkaline phosphatase (`CHEMBL5979`): `IC50 > 10000.0 nM` in COS1 cells (`CHEMBL1054557`, `CHEMBL1154612`, PMID `19821572`, *J. Med. Chem.* 2009, DOI `10.1021/jm900383s`) and in a PubChem BioAssay luminescent SAR screen (`CHEMBL1738510` / `CHEMBL1201862`).
  - Glyceraldehyde-3-phosphate dehydrogenase (`CHEMBL2284`): `IC50 > 10000.0 nM` (`CHEMBL1614063`, PubChem `AID1227`, Inconclusive).
- **15-PGDH (`HPGD`) Potency Gap:** Zero biochemical or cellular `IC50`/`Ki` measurements exist for `CHEMBL583284` against `15-PGDH`. Target engagement is currently supported only by *in silico* docking (`consensus_kcal = -9.776`) and MD (`STABLE_BINDER`).
- **PK-to-Potency Comparison:** Because both human unbound `Cmax` (unestablished / `0 nM`) and experimental `15-PGDH` `IC50` (unmeasured) are absent, target coverage (`Cmax,u / IC50`) cannot be demonstrated and is effectively zero in humans without *de novo* ADME/PK optimization and IND-enabling development.

## 4. ClinicalTrials.gov Check (Compound & Aging/15-PGDH Target)
- **Compound Trials (`CHEMBL583284` / `MLS-0202011`):** `0` registered trials.
- **Target Landscape (`15-PGDH`):** While `CHEMBL583284` has never entered clinical testing, ClinicalTrials.gov lists active translational interest in pharmacological 15-PGDH inhibition for aging, notably **MF-300** (`NCT07613684`: SAD/MAD in healthy participants; `NCT07921420`: MF-300 for age-related sarcopenia), alongside observational/biomarker studies (`NCT01465113`, `NCT07751263`, `NCT01425476`).

## 5. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL583284` is an unapproved, non-clinical catalog screening compound (`PMID 19821572` negative TNAP analog) with **no human dosing regimen, unknown `%F`, unknown `fu`, unestablished (`0 nM`) human total/unbound `Cmax`, and no measured `15-PGDH` `IC50`**. Before any translational assessment for chronic aging indications, it requires experimental `15-PGDH` enzymatic/cellular `IC50` validation, *in vitro* ADME (solubility, microsomal stability, `fu`), and *in vivo* rodent PK.