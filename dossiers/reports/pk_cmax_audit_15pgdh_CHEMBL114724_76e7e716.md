<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114724 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL114724` -> `15PGDH` (`15pgdh_CHEMBL114724`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical alpha,beta-unsaturated trifluoromethyl ketone (`CHEMBL114724`, PubChem `CID 44342958`, InChIKey `OGMNYARRJXSLKI-DHZHZOJOSA-N`, `PMID:12419380`, 2002; `PMID:14613312`, 2003); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL114724`/InChIKey. **Human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0` (unpublished)**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C18H14F3NO3`)**: `MW 349.31`, `ALogP 3.85`, `TPSA 55.40 A2`, `HBD 1`, `HBA 3`, `RotB 6`, `0` Ro5 violations, `QED 0.8062`, `PAINS=[]`, `Brenk=['Michael_acceptor_1']`.
- **ChEMBL Bioactivities (`2` records, `PMID:12419380`, `PMID:14613312`)**: Inhibits human `Histone deacetylase` (`CHEMBL2093865`) and K562 **`HDAC1/HDAC2` (`CHEMBL2111429`) at `IC50 = 2,200.0 nM` (`pChEMBL = 5.66`)**; the optimized series shows antiproliferative cytotoxicity in HT1080/MDA-435 cells (`PMID:12419380`). `0` `15-PGDH` bioactivities (docking `-10.042 kcal/mol`).
- **Structural Alerts & Safety Blockers**: RDKit flags **`Brenk: Michael_acceptor_1`** on the highly electrophilic trifluoromethyl-enone (`-CH=CH-C(=O)CF3`), compounded by epigenetic `HDAC1/2` inhibition (`2.2 uM`) and zero human PK/toxicology.

## 3. Audit Conclusion
Highly reactive `Michael_acceptor_1` trifluoromethyl-enone warhead, `HDAC1/2` epigenetic inhibition (`2.2 uM`), and zero human PK/safety establish `PK_SAFETY_BLOCK`.