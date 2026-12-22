<!-- task_key=pk_cmax_audit:cd38_BROAD_01549 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: E-2001 (`BROAD_01549`) -> CD38 (`cd38_BROAD_01549`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Chemical Identity Correction & Human PK Gaps
- **SMILES Resolution**: Name-based lookup (`"E-2001"`) mis-maps to unrelated entries (`PubChem CID 129686`, `CHEMBL601796`, `NCT02056951` rehab study). Exact **input SMILES resolution** identifies **`PubChem CID 129687`** (`InChIKey=WPFPDSUMDURRRW-UHFFFAOYSA-N`, `2-[4-(4-fluorobenzoyl)piperidin-1-yl]-1-(naphthalen-2-yl)ethan-1-one`, UNII `P8U36CRW43`, free base of the HCl neuroprotectant `E-2001`).
- **Database & Clinical Status**: **Absent from ChEMBL** (`0` exact or ≥85% similar records), **OpenFDA returned `0` records**, and **ClinicalTrials.gov has `0` drug trials** for this structure.
- **Human PK Gaps**: Across targeted PubMed `[tiab]` searches (`4` total hits, `2` genuine chemical matches: `PMID:2751730` [1989], `PMID:12706462` [2003]), **zero human dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** exist. Lipophilic `4-(4-fluorobenzoyl)piperidine` scaffold (`MW 375.4`, `XLogP 4.9`, `TPSA 37.4 Å²`, `HBD 0`, `HBA 4`).

## 2. Pharmacology, CD38 Activity, and Safety Notes
- **Experimental Bioactivity**: **Zero ChEMBL bioactivity** and **zero `CD38` potency** (`docking -10.538 kcal/mol`, **`MARGINAL_BINDER`, `RMSD = 4.188 Å`**). Preclinical gerbil/mouse ischemia studies (`PMID:2751730`, `PMID:12706462`) showed inhibition of K+-evoked hippocampal glutamate release, Ca2+-antagonistic rat aortic relaxation, and radical scavenging.
- **Safety Context**: No hERG or human safety profiling exists, though its `4-(4-fluorobenzoyl)piperidine` butyrophenone-like moiety (`XLogP 4.9`, `TPSA 37.4`) carries uncharacterized monoaminergic/cardiac ion-channel risk.

## 3. Audit Conclusion
- Uncharacterized legacy preclinical tool absent from ChEMBL/OpenFDA/CT.gov with zero human PK, zero `CD38` activity, and marginal MD stability (`4.19 Å`) mandates `PK_LOW_EXPOSURE`.