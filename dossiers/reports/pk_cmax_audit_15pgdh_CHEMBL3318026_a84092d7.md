<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318026 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL3318026` -> `15PGDH` (`15pgdh_CHEMBL3318026`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human PK
- **Development & Registry Status**: Preclinical (7-aryl-1,5-naphthyridin-2-yl)urea oncology tool (`CHEMBL3318026`, PubChem `CID 136065882`, InChIKey `ZCHJWXKREFTWSX-UHFFFAOYSA-N`, `PMID:25022204`, 2014); `max_phase=None`, `oral=False`, `parenteral=False`.
- **Human PK & Trials**: ClinicalTrials.gov v2 returned `0` studies; OpenFDA returned `404`; EuropePMC returned `0` hits for `CHEMBL3318026`/InChIKey. ChEMBL lists only in vitro RP-HPLC `LogD = 2.7` (`CHI = 79.3`); **human dose, `%F`, `Cmax`, `fu`, `t1/2`, and CSF PK are `0`**.

## 2. RDKit Properties, ChEMBL Bioactivities, and Safety
- **RDKit Physicochemistry (`C20H22N4O3`)**: `MW 366.42`, `ALogP 3.93`, `TPSA 96.37 A2`, `HBD 3`, `HBA 5`, `RotB 3`, `0` Ro5 violations, `QED 0.6525`, `PAINS=[]`, `Brenk=[]`.
- **ChEMBL Bioactivities (`15` records, `PMID:25022204`)**: Potent dual inhibitor of mitotic **`Aurora kinase B` (`CHEMBL2185`, `IC50 = 227.0 nM`, `pChEMBL = 6.64`)** and **`ERK2` (`CHEMBL4040`, `IC50 = 702.0 nM`, `pChEMBL = 6.15`)**, with weaker `YES` (`42,900 nM`) and `TrkA` (`80,630 nM`) activity (`PIM1/HIPK1/KDR/ABL1 > 100 uM`). **Pan-cancer antiproliferative cytotoxicity**: `MDA-MB-468` (`IC50 = 3,890.0 nM`), `HCT116` (`4,590.0 nM`), `PC3` (`4,910.0 nM`), `U87MG` (`9,680.0 nM`), and `A549` (`14,150.0 nM`). `0` `15-PGDH` data (docking `-10.056 kcal/mol`).
- **Safety Blocker**: Sub-micromolar mitotic kinase (`Aurora B`) + `ERK2` inhibition causing broad mammalian cell cytotoxicity (`3.89–14.15 uM`) is incompatible with chronic non-oncology aging use.

## 3. Audit Conclusion
Potent `Aurora kinase B` (`227 nM`) and `ERK2` (`702 nM`) inhibition coupled with multi-line human cytotoxicity (`3.89–14.15 uM`) enforces `PK_SAFETY_BLOCK`.