<!-- task_key=synthesis_dossier:15pgdh_BROAD_01797 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Sourcing & Wet-Lab Assay Dossier — Filgotinib (`15pgdh_BROAD_01797`)
### 1. Commercial Catalog Sourcing
- **CAS Number**: `1206161-97-8` (free base) / `1206101-20-3` (HCl) | **PubChem CID**: `49831257` | **ChEMBL ID**: `CHEMBL3301607` (`MW 425.51`).
- **Verified Vendors**: Off-the-shelf (>98% purity) from **MedChemExpress (HY-18300)**, **Selleckchem (S7605)**, and **Cayman Chemical**.
- **Note on IP/Safety Gate**: Because Galapagos/Gilead CoM patents run to ~2030 and `JAK1 IC50 = 10 nM`, treat filgotinib strictly as a **tool benchmark** to test whether the `[1,2,4]triazolo[1,5-a]pyridine` core binds 15-PGDH (`de_novo_design` should scaffold-hop away from the JAK1 hinge motif if active).

### 2. Biochemical 15-PGDH IC50 Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `50 mM Tris-HCl pH 7.5`, `0.01% Tween-20`, `1 mM NAD+`, `20 uM PGE2`, kinetic NADH fluorescence (`Ex 340 / Em 460 nm`) across `30 uM – 1.5 nM` vs **`SW033291`**.
- **Counter-Screen**: Parallel `JAK1` (`IC50 = 10 nM`) / `JAK2` (`IC50 = 25 nM`) kinase panel + `LC-MS/MS` stability check against hydrolytic cleavage of the cyclopropanecarboxamide to `GS-829845`.