## Target & Aging Context
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh` / HPGD, `CHEMBL1293255`). Inhibition restores tissue PGE2 signaling and promotes muscle/organ regeneration in aged tissues.
- **Candidate**: `BROAD_02382` — **Belumosudil (KD025 / SLx-2119)**, `CHEMBL2005186`, PubChem CID `11950170`, CAS `911417-87-3`, MW 452.52, ALogP 4.82, TPSA 104.82 A^2, HBD 3, HBA 6, RotB 7, QED 0.327.
- **Docking Summary**: Ensemble Vina `-10.977 kcal/mol` (`conf1=-11.303`, `conf2=-10.650`), `max_tanimoto=0.2022` vs known 15-PGDH actives, 15 pocket contacts, 2 polar contacts (`ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`).

## Verified ChEMBL Pharmacology & Off-Target Profile
- **Clinical Status**: FDA-approved (`max_phase = 4.0`, Rezurock, oral, `black_box_warning = 0`, `withdrawn_flag = false`) for chronic GVHD (200 mg QD with food).
- **ChEMBL Activities (`100` nM-unit records)**: Primary potencies are **ROCK2** (`CHEMBL2973`, `Ki = 100 nM`, `CHEMBL1201862`) and **Casein kinase II subunit alpha** (`CHEMBL3629`, `Ki = 100 nM`), with Blk (`CHEMBL2250`, `Ki = 1000 nM`) and selectivity (>1258 nM) across ALK, Kit, BTK, JAK2, SYK, Aurora A, AMPK. Direct `CHEMBL1293255` (15-PGDH) data: **0 records**; hERG (`CHEMBL240`) ChEMBL data: **0 records**.
- **PubChem BioAssay Cleanliness**: `0 / 278` active assays (non-promiscuous, non-cytotoxic profile).

## PubMed Novelty & Clinical Safety Check
- **PubMed Novelty**: Query `"KD025" AND ("15-PGDH" OR "15-hydroxyprostaglandin dehydrogenase" OR HPGD)` returned **0 results**; no published link between belumosudil and 15-PGDH.
- **Clinical Safety / PK Literature**: 12 PubMed hits including pivotal cGVHD trials (PMID `33877856`, J Clin Oncol 2021; PMID `40318736`, 2025). FDA label mandates **monthly LFT monitoring** (AST/ALT >5x ULN Grade 3 hepatotoxicity observed in a subset; avoid in Child-Pugh B/C without liver GVHD).

## Clinical PK & Unbound Cmax Realism
- At the FDA-approved 200 mg QD fed regimen, steady-state geometric mean total `Cmax` is **2,390 ng/mL** (~`5.28 uM`), `t1/2 ~19 h`, `AUC0-24 ~22,700 h*ng/mL`.
- However, human plasma protein binding is **99.8%–100%** (`fu <= 0.002`), yielding an estimated **unbound `Cmax,u <= 10.6 nM`** (likely 2–10 nM).
- **Translation Gap**: To engage 15-PGDH meaningfully in vivo without exceeding approved ROCK2 exposure, true biochemical `IC50` must be **<= 20–50 nM** (otherwise ROCK2/CK2 inhibition at `Ki = 100 nM` and transaminase risk dominate).

## Regimen Classification & Lab Access
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** (or low-dose repurposing only if sub-20 nM 15-PGDH IC50 is confirmed) — non-cytotoxic and FDA-approved oral drug, but monthly LFT monitoring requirement + ROCK2 immunomodulation + `fu <= 0.002` disfavor unmonitored chronic daily anti-aging dosing without target-potency validation.
- **Lab Access**: Readily available commercially under CAS **`911417-87-3`** (MedChemExpress, Selleckchem, Cayman Chemical, Sigma-Aldrich) for immediate recombinant 15-PGDH + NAD+ biochemical IC50 testing against SW033291.

## Final Verdict
- **`PROMISING_NOVEL`**: Clean scaffold, zero 15-PGDH literature overlap, strong consensus docking (`-10.977 kcal/mol`), and commercially accessible FDA-approved compound; advance to **OpenMM MD + wet-lab 15-PGDH IC50 assay** with attention to unbound exposure (`Cmax,u <= 10.6 nM`).