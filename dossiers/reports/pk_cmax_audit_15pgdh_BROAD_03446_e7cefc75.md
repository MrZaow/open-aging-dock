<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03446 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PIM-1-Inhibitor-2 (`BROAD_03446`) -> 15-PGDH (`15pgdh_BROAD_03446`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Early preclinical structure-based hit (`CHEMBL409038`, PubChem `CID 2765355`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK Gaps**: Only `8` total EuropePMC mentions exist (`0` pharmacokinetic studies). **Zero human or animal in vivo PK, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB data** are published. Physicochemical properties: `MW 322.76`, `ALogP 4.19`, `PSA 77.83 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.60`.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL409038`)**: **Zero `15-PGDH` bioactivity** (docking `-10.866 kcal/mol`, `STABLE_BINDER`, `RMSD 1.039 Å`). Documented exclusively as an ATP-competitive **proto-oncogene serine/threonine-protein kinase `PIM-1` (`CHEMBL2147`) inhibitor** with **`Ki = 91.0 nM`** and **`IC50 = 91.0 nM`** (`pChEMBL = 7.04`, `PMID:18290603`).
- **Cellular & Safety Notes**: Non-cytotoxic in ChEMBL viral screens (`-4.6%` Caco-2 and `0.83%` Vero-6 at `10 µM`), but identified in a 152-compound screen as an **NRF2-ARE oxidative/electrophilic stress activator** in MCF7-AREc32 cells (`PMID:25427220`), and `PIM-1` inhibition alters senescence heterochromatin (`PMID:25040935`) and IL-27 T-cell proliferation (`PMID:21669870`).

## 3. Audit Conclusion
- Unoptimized preclinical `91 nM` PIM-1 screening hit with zero in vivo/human PK (`Cmax`, `%F`, `fu`) and zero `15-PGDH` bioactivity mandates `PK_LOW_EXPOSURE`.