<!-- task_key=pk_cmax_audit:cd38_BROAD_00960 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CD-437 (`AHPN` / `CHEMBL1180`) -> CD38 (`cd38_BROAD_00960`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical experimental antitumor toxin (`CHEMBL1180`, `O-DEMETHYLATED ADAPALENE`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC or ClinicalTrials.gov (`MW 398.50`, **`ALogP = 6.38`**, `1` Ro5 violation, `PSA = 57.53 Å²`, `HBA = 2`, `HBD = 2`, `QED = 0.54`).

## 2. ChEMBL Potency, Cytotoxicity, and Safety Blockers
- **ChEMBL (`CHEMBL1180`)**: `1,206` total bioactivity records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `CD38` bioactivity** (docking `-10.787 kcal/mol`, `STABLE_BINDER`, `RMSD 2.1 Å`) and zero `hERG` records.
- **Verified Potencies & Broad Sub-Micromolar Cytotoxicity**:
  - **RARγ** (`CHEMBL2003`): `Ki = 77.0 nM` (`pChEMBL = 7.11`, `PMID:8544175`); F9 teratocarcinoma `AC50 = 33.0 nM`.
  - **Human Endothelial & Cancer Cytotoxicity**: **`OVCAR-3 IC50 = 130 nM`** (`PMID:21548569`), **`DU-145 IC50 = 280 nM`** (`PMID:12620066`), **human microvascular endothelial cells (`HMVE`) `IC50 = 300–330 nM`** (`PMID:17489579`, `PMID:18759424`), `LNCaP 320 nM`, `IGROV-1 350 nM`, `NB-4 400 nM` (`PMID:16033272`), `PC-3/NCI-H460 430 nM`, `U2OS 440 nM`, `LoVo 490 nM`, `A-431 510 nM`, `GBM 550 nM`, `HCT-116 680 nM` (`PMID:12620066`).
- **Cytotoxic Mechanisms**: Directly inhibits **DNA polymerase α (`POLA1`)**, blocking S-phase DNA synthesis (`PMID:27182663`); directly permeabilizes the mitochondrial **adenine nucleotide translocator (ANT) / permeability transition pore complex** (`PMID:10880547`, `PMID:11753636`); triggers Nur77 mitochondrial apoptosis (`PMID:9671482`, `PMID:17150035`); and disrupts lipid bilayers (`PMID:29590091`).

## 3. Audit Conclusion
- Direct `POLA1` DNA-replication toxin, mitochondrial pore permeabilizer, and `130–330 nM` cytotoxic agent against human endothelial and tumor cells with zero human PK (`PK_SAFETY_BLOCK`).