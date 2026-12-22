<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04777 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ZM-323881 (`BROAD_04777`) -> 15-PGDH (`15pgdh_BROAD_04777`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical anilinoquinazoline tool (`CHEMBL1558704`, PubChem `CID 16759369`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK Gaps**: Across `29` PubMed `[tiab]` articles (`613` total EuropePMC hits), **zero human clinical PK, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist; in vivo animal use is primarily local/topical application (`20 µg/mL` gingival drip, `PMID:19722804`, `PMID:26561995`). Lipophilic **`ALogP = 5.11`** (`XLogP = 5.0`, `MW 375.40`, `PSA 67.27 Å²`, `HBD 2`, `1` Ro5 violation, `QED 0.51`).

## 2. ChEMBL Bioactivity and Off-Target Liabilities
- **ChEMBL (`CHEMBL1558704`)**: **Zero `15-PGDH` bioactivity** (docking `-10.852 kcal/mol`, `md_verdict: null`) and `0` ChEMBL cytotoxicity/hERG records. Ultra-potently inhibits human **`VEGFR2` (`KDR`, `CHEMBL279`, `IC50 = 2.0 nM`, `pChEMBL = 8.70`)** (`PMID:14626450`, `PMID:21306896`), with weak micromolar screening hits on tau (`6.3 µM`), cruzipain (`25.1 µM`), and Menin/MLL (`25.1 µM`).
- **Vascular Endothelial Liability**: At `2 nM` VEGFR2 `IC50`, ZM-323881 blocks VEGF-stimulated ERK1/2, Akt, and **eNOS activation** in human aortic endothelial cells (`PMID:14626450`), blocks lymphangiogenesis (`PMID:25222747`), and induces venular vasoconstriction in diabetic rats (`PMID:26561995`), consistent with VEGFR2 TKI endothelial dysfunction and hypertension risks (`PMID:39895626`).

## 3. Audit Conclusion
- Preclinical local/in-vitro probe with zero systemic human PK (`Cmax`, `%F`, `fu`), `ALogP 5.11` (`1` Ro5 violation), zero `15-PGDH` activity, and `2.0 nM` VEGFR2 vascular blockade classifies as `PK_LOW_EXPOSURE`.