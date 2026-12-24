<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124589 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL124589` (CHEMBL124589)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `JNKDRWSECNAOEB-UHFFFAOYSA-N` | **PubChem CID**: `470510`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `284.75` Da | **ALogP**: `3.48` | **TPSA**: `63.83` A2
- **HBD / HBA / RotB**: `2 / 4 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7229`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `MLSMR:4-halopyridine; MLSMR:2-halopyridine`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Human immunodeficiency virus type 1 reverse transcriptase` (`CHEMBL247`, Human immunodeficiency virus 1): `Inhibition = 9.0 %` — Inhibitory activity against HIV-1 reverse transcriptase (wild type) at 10 uM dose (PMID:9748354)
  - `Human immunodeficiency virus type 1 reverse transcriptase` (`CHEMBL247`, Human immunodeficiency virus 1): `Inhibition = 17.0 %` — Inhibitory activity against HIV-1 reverse transcriptase (P236L) at 10 uM dose (PMID:9748354)

#### 4. Exposure Assessment & Next Steps
Preclinical 6-chloro-2,4-diaminopyrimidine catalog derivative (`CHEMBL124589`, `CID:470510`) from `PMID:9748354` (1998) with 0 human PK/trials. While RDKit PAINS/Brenk alerts are 0 (MW 284.75, ALogP 3.48, TPSA 63.83 A2, Ro5=0, QED 0.7229), ChEMBL flags **2 MLSMR structural alerts** (`4-halopyridine` and `2-halopyridine`) on the electrophilic 6-chloropyrimidine ring, representing a nucleophilic aromatic substitution (SNAr) reactive-halide risk alongside an unscreened 2,4-diaminopyrimidine antifolate/DHFR pharmacophore. ChEMBL records only two negative HIV-1 reverse transcriptase assays at 10 uM (9.0% WT inhibition, 17.0% P236L inhibition) and zero 15-PGDH or mammalian safety data.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — replace the reactive 6-chloropyrimidine halide with a non-electrophilic substituent and counter-screen against human DHFR and GSH trapping before PK progression.