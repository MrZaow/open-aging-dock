<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14342 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL14342` (Target: `15-PGDH`)

### 1. Compound Identity & Development Stage
- **ChEMBL ID / Phase:** `CHEMBL14342` (`max_phase`: `null`, `Catalog` / preclinical discovery compound; no INN/USAN `pref_name`, no CAS registry number in PubChem, and no FDA/EMA label).
- **Chemical Name & Tautomerism:** `3-(2,3-dihydro-1,4-benzodioxin-6-ylmethylsulfanyl)-2-hydroxy-6-phenylpyran-4-one` (PubChem CID `462865`, InChIKey `GGCDFMJEDCGRMB-UHFFFAOYSA-N`, canonical SMILES `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccc2c(c1)OCCO2`) and its 4-hydroxy-2-pyrone tautomer `3-(2,3-dihydro-1,4-benzodioxin-6-ylmethylsulfanyl)-4-hydroxy-6-phenylpyran-2-one` (PubChem CID `54720011`, InChIKey `SINWSMZELBFKDU-UHFFFAOYSA-N`, synonym `BDBM50287008`).
- **Physicochemical Profile:** Formula `C20H16O5S`, MW `368.41 g/mol`, ChEMBL ALogP `4.08` (PubChem XLogP `3.5–3.7`), PSA `68.90 Å²` (ChEMBL) / TPSA `90.3 Å²` (PubChem, including S), HBD `1`, HBA `6`, rotatable bonds `4`, Ro5 violations `0`, QED `0.70`.
- **In Silico Docking Context (`15-PGDH`):** Consensus docking `-10.306 kcal/mol`, MD verdict `STABLE_BINDER` (unvalidated experimentally against `15-PGDH`).

### 2. Human Dosing, Oral Bioavailability (`%F`), and PK Parameters
Direct queries across FDA/EMA sources, ChEMBL (`CHEMBL14342`), PubChem (CID `462865` / `54720011`), PubMed, and EuropePMC confirm **zero clinical or *in vivo* pharmacokinetic data** for `CHEMBL14342`:

| PK Parameter | Verified Value for `CHEMBL14342` | Evidence Basis |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | None (N/A) | Never tested in humans (`max_phase = null`, `Catalog`) |
| **Oral Bioavailability (`%F`)** | Unknown / N/A | No human or animal PK studies published |
| **Total Plasma `Cmax`** | Unknown / N/A (`0 nM` clinical exposure) | No FDA/EMA label or PubMed/EuropePMC PK reports |
| **Unbound Plasma `Cmax` & `fu`** | Unknown / N/A | No human plasma protein binding (`fu`) or `Cmax,u` measured |
| **Half-life (`t1/2`)** | Unknown / N/A | No clearance or elimination PK data reported |
| **BBB Penetration (`Kp,uu`)** | Unknown / N/A | No CNS/CSF exposure data reported |

> **Medicinal Chemistry Note:** Although the 4-hydroxy-2-pyrone core (`CHEMBL1149949`, *Bioorg. Med. Chem. Lett.* 1996, DOI `10.1016/0960-894X(96)00185-0`) belongs to the early historical SAR lineage of non-peptidic HIV-1 protease inhibitors, `CHEMBL14342` is a distinct, much smaller (`368.41 Da`) S-benzyl-benzodioxane analog lacking the sulfonamide and metabolic stabilization motifs of later clinical dihydropyrones. Pharmacokinetic parameters cannot be extrapolated from later clinical agents.

### 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Experimental Bioactivity:** ChEMBL records only a single biochemical assay (`CHEMBL763239`, document `CHEMBL1149949`) showing weak micromolar inhibition of HIV-1 protease (`CHEMBL243`, `IC50 = 3,420.0 nM`, `pChEMBL = 5.47`). No experimental `IC50` or `Ki` exists for `15-PGDH`.
- **Unbound `Cmax` vs. Potency:** Because `CHEMBL14342` has never been dosed in humans, unbound `Cmax` is **unestablished (0 nM clinical exposure)** and cannot be compared against any putative `15-PGDH` IC50. Moreover, the presence of a benzylic thioether (`-S-CH2-aryl`) and electron-rich 1,4-benzodioxane ring poses potential first-pass metabolic liability (sulfoxidation / O-dealkylation), creating substantial uncertainty around oral `%F` and free exposure.
- **ClinicalTrials.gov:** `0` trials exist for `CHEMBL14342` or `BDBM50287008`. Searches for `15-PGDH` return only unrelated biomarker/chemoprevention trials (e.g., `NCT01403103`, `NCT01465113`, `NCT01647776`, `NCT00923949`, `NCT01661764`), with no trials evaluating `CHEMBL14342` or an aging intervention with this scaffold.

### 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL14342` is a `Catalog`-stage 1996 screening/SAR analog with **no human dosing, no established `%F`, no measured total or unbound `Cmax`, no BBB data, and no clinical trials**. Without *in vitro* ADME (`fu`, microsomal/hepatocyte stability, Caco-2 permeability) and rodent PK profiling, clinically reachable unbound exposure at `15-PGDH` is entirely unsubstantiated.