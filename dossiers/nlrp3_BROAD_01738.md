# OpenAgingLab Tier 1 Primary Audit — `nlrp3_BROAD_01738` (`exatecan-mesylate` × NLRP3)

## Executive Verdict
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotection)*
- **Rationale:** Exatecan mesylate (**DX-8951f**, `CHEMBL3989759`; free base **exatecan / DX-8951**, `CHEMBL1614650`) is a hexacyclic, **cytotoxic, DNA-damaging topoisomerase I (TOP1) poison** (`CHEMBL1781`) developed solely for **IV oncology chemotherapy** (halted after Phase 3 failure, `NCT00023972`) and used today as an ADC payload (deruxtecan/DXd in Enhertu, Datroway). It shows **zero direct NLRP3 evidence** (`CHEMBL1741208`: 0 assays), an **inverted safety margin** (`GI50` `0.74–2.10 nM` vs. nominal docking `Kd` `~108 nM`), severe myelosuppression/genotoxicity, and no oral or OTC path.

---

## 1. Chemical Identity, Salt Audit & Access

| Field | Exatecan (Free Base — Docked) | Mesylate (Anhydrous) | Mesylate Dihydrate (Clinical) |
| :--- | :--- | :--- | :--- |
| **ChEMBL / ChEBI / KEGG** | `CHEMBL1614650` / `CHEBI:135709` | — *(parent-linked)* | `CHEMBL3989759` / `31587` / `D01432` |
| **CAS / UNII** | `171335-80-1` / `OC71PP0F89` | `169869-90-3` / `Y76278R9RJ` | `197720-53-9` *(USAN/JAN)* |
| **PubChem / DrugBank** | CID `151115` / `DB12185` | CID `6918249` | KEGG-linked `7848495` |
| **InChIKey** | `ZVYVPGLRVWUPMP-FYSMJZIKSA-N` | — | `FXQZOHBMBQTBMJ-MWPGLPCQSA-N` |
| **Formula / MW** | `C24H22FN3O4` / `435.46` | `C24H22FN3O4·CH4SO3` / `531.56` | `C25H30FN3O9S` / `567.59` |
| **Descriptors** | `ALogP` `2.47`; `TPSA` `107.44 Å²`; `HBD/HBA` `2/7`; `RTB` `1`; 3 arom. rings; `32` HA; `QED` `0.45` (Ro5: 0) | Water-soluble IV salt | Water-soluble IV salt |
| **Status** | Unapproved; Ph3 failed | Investigational IV | **No FDA/EMA approval** |

*Structure note:* The task SMILES encodes the neutral intact δ-lactone free base (`CHEMBL1614650`), omitting the mesylate/water of `exatecan-mesylate`. **Lab/OTC access:** **Not OTC, not a supplement, not a cheap generic**—available only from specialty research vendors requiring high-potency cytotoxic containment. ClinicalTrials.gov returns `55` exatecan/DX-8951f studies (`43` `exatecan mesylate`), spanning completed IV chemo trials (`NCT00003951`, `NCT00004045`, `NCT00004046`, `NCT00004060`, `NCT00005091`, `NCT00055952`, `NCT00023972`) and active **parenteral ADC/conjugate oncology trials** (`NCT06657222`, `NCT07638891`, `NCT07454642`, `NCT07549412` Ph3, `NCT07892274` Ph3; `NCT06685068` terminated).

---

## 2. Target Novelty & Structural Assessment

- **Direct NLRP3 Novelty (`CHEMBL1741208`, UniProt `Q96P20`):**
  - **PubMed/EuropePMC:** **0 publications** demonstrating direct exatecan/DX-8951f NLRP3 binding or inhibition (13 broad co-mentions are oncology/ADC reviews).
  - **ChEMBL:** **0 NLRP3 records** for `CHEMBL1614650`/`CHEMBL3989759`. Validated NLRP3 inhibitors act sub-nanomolarly (`NT-0796` [`CHEMBL5409389`] `IC50 = 0.32 nM`, `CHEMBL5370650`; `CHEMBL5419955` `0.07 nM` THP-1 IL-1β; tool **MCC950** [`CHEMBL4288808`], `PMID:25686105`).
- **Two-Faced TOP1–NLRP3 Biology:**
  - *Pro-inflammatory risk:* Analog TOP1 poisons (irinotecan/SN-38) **activate** DNA-damage/TLR9-MyD88-NF-κB signaling (`PMID:26440613`), hepatic **NLRP3/caspase-1/IL-1β** injury (`PMID:37085612`), and NLRP3-linked mucositis/diarrhea (`PMID:41932664`, `PMID:42653689`), while TOP1i payloads drive DAMP/cGAS-STING immunogenic cell death (`PMID:41276688`, `PMID:42991053`).
  - *Acute transcriptional suppression:* Conversely, TOP1 inhibition blunts Pol II elongation of acute inflammatory genes in lethal sepsis (`PMID:27127234`, Rialdi *Science* 2016), and camptothecin reduced pyroptosis/NLRP3 markers in mouse spinal cord injury (`PMID:35579890`). Both reflect **acute TOP1 effects**, not direct NACHT binding.
- **Docking Pose Critique:** All 9 contact residues match human **NLRP3 (`Q96P20`, 1,036 aa)** across **Walker A** (`aa 226–234`: `ALA227`, `ALA228`, NACHT `220–536`) and the **MCC950/CRID3 allosteric pocket** (`ILE411`, `PHE575`, `ARG578`, `SER626`, `LEU628`, `TYR632`, `ASP662`; `PMID:41461937`, `PMID:43042108`, `PDB: 7ALV/6NPY/7PZC`). Despite scaffold novelty (`max_tanimoto = 0.1731`) and MD stability (`2.36 Å`, `-23.17 kcal/mol`), **rigid planar polycycles** (`RTB = 1`, 3 aromatic rings) produce high hydrophobic/π-stacking docking bias (`LE = 0.297 kcal/mol/HA`), and docking omits physiological **δ-lactone hydrolysis** (~85% open carboxylate at 10 h, `PMID:11595695`).

---

## 3. Primary & Off-Target Potencies

| Target / Cell Line | Source | Metric | Value | Molar (Free Base / Dihydrate) |
| :--- | :--- | :--- | :--- | :--- |
| **DNA topoisomerase I** | `CHEMBL1781` | Inhibition | ~3× > SN-38 *(SUIT-2)* | `PMID:9330608`; `PMID:7559102` |
| **MCF7** (72 h MTT) | `CHEMBL387`/`5528075` | `GI50` | `0.322 ng/mL` | **`0.74 nM`** / `0.57 nM` |
| **HCT-116** (72 h MTT) | `CHEMBL394`/`5528075` | `GI50` | `0.347 ng/mL` | **`0.80 nM`** / `0.61 nM` |
| **A549** (72 h MTT) | `CHEMBL392`/`5528075` | `GI50` | `0.914 ng/mL` | **`2.10 nM`** / `1.61 nM` |
| **K562** (72 h MTT) | `CHEMBL385`/`5528075` | `GI50` | `10.4 ng/mL` | **`23.9 nM`** / `18.3 nM` |
| **32 tumor lines** | `PMID:7559102` | Mean `GI50` | ~6× > SN-38; ~28× > TPT | Low-nM cytotoxic |
| **NLRP3** *(in silico only)* | `CHEMBL1741208` | `ΔG` cons. | `-9.504` (`-9.335/-9.673`) | **Nominal `Kd = 108 nM`** (`81–144 nM`) |

---

## 4. Quantitative Human PK, Delivery & Free-Concentration Math

| Parameter | Free `DX-8951f` (IV) | `DXd` Payload (Enhertu FDA Label) |
| :--- | :--- | :--- |
| **Route / Oral `%F`** | **IV only**; human oral `%F` **unreported / undeveloped** | **IV ADC** (`5.4`/`6.4 mg/kg` q3w); non-oral |
| **MTD / RP2D** | `0.3–0.5 mg/m²/d ×5` q3w (`PMID:10963644`); `5.0–5.33 mg/m²` 30-min IV (`PMID:11595695`, `11099328`); `2.4 mg/m²` 24-h CIVI (`11230496`); `0.15 mg/m²/d` 21-d CIVI (`12855627`) | `5.4 mg/kg` q3w *(breast/NSCLC/pan-tumor)*; `6.4 mg/kg` *(gastric)* |
| **PPB (`fu`)** | Human `%` **unreported in abstracts** *(data gap)* | **`97%` (`fu = 0.03`)**; blood:plasma `0.6` |
| **Total `Css` / `Cmax`** | 21-d CIVI MTD: **`6.88 ng/mL` (`15.8 nM`)**; `0.30 mg/m²/d`: `19.41 ng/mL` (`44.6 nM`, `12855627`). 24-h CIVI est. (BSA `1.73 m²`): `~57.7 ng/mL` (`~132 nM`) | `5.4 mg/kg`: **`Cmax,ss = 4.7 ng/mL` (`9.52 nM`)**, `AUC,ss = 29 ng·d/mL`; `6.4 mg/kg`: `5.2 ng/mL` (`10.5 nM`) |
| **Unbound `Cu`** | *DXd-proxy (`fu = 0.03`):* 21-d CIVI **`~0.47 nM`**; 24-h CIVI **`~4.0 nM`** *(peak IV `Cmax` unreported)* | **`0.29 nM`** (`5.4 mg/kg`) / **`0.32 nM`** (`6.4 mg/kg`) |
| **CL / `V` / `t1/2`** | `CL_tot = 1.39–2.1 L/h/m²`; `CL_lac = 6.8 ± 2.8 L/h/m²`; `V = 12–20 L/m²` (`40 L`); **`t1/2 = 7.15–14 h`** (`11099328`, `11230496`, `11595695`, `12942555`, `14586557`) | Payload `CL = 18 L/h`; ADC `Vc = 2.7 L`; **`t1/2 = 5.4–6.1 d`** *(flip-flop)* |
| **Lactone / `AUC`** | `5 mg/m²` IV: `AUC_tot ≈ 2,381`, **`AUC_lac ≈ 735 ng·h/mL`** (`ratio = 0.30 ± 0.08`; `0.81` EOI → `0.15` at 10 h, `11595695`) | Cleavable linker releases DXd intracellularly |
| **Metab. / Excretion** | Hepatic **CYP3A4/1A2** → `UM-1` (4-CH₂OH), `UM-2` (3-OH) (`11193901`, `11304942`); **fecal/biliary** | **CYP3A4**; biliary/fecal + urinary; **non-UGT** (`42265973`) |
| **BBB / CNS** | High `TPSA` (`107.44 Å²`) + amine + efflux → **poor** *(human CSF/`Kp,uu` unreported)* | T-DXd active in brain mets (disrupted BTB; `43225291`, `NCT06048718`) |

- **Free-Concentration Math:** Nominal NLRP3 `Kd` (`108 nM`) vs. cytotoxic `GI50` (`0.74–2.10 nM`) yields **`TI = 0.007–0.019 (<< 0.02)`**—engaging 1× `Kd` demands **~50–150× lethal `GI50`**. Proxy MTD `Css,u / Kd ≈ 0.47 / 108 = 0.0044` (**~230× below `Kd`**); Enhertu DXd `Cmax,u / Kd ≈ 0.29 / 108 = 0.0027` (**~370× below `Kd`**).
- **Delivery:** Parenteral liposomes/NPs/ADCs/SMDCs (`PMID:41599111`, `42799068`, `42540690`) target tumors for cytotoxic killing. Phytosome, liposomal, or sublingual reformulation for aging is **invalid and unsafe**: intrinsic cytotoxicity—not absorption—is disqualifying.

---

## 5. Clinical Safety, Toxicity & DDI Summary

| Domain | Verified Finding | Source |
| :--- | :--- | :--- |
| **Myelosuppression (DLT)** | **Gr3–4 neutropenia** (`30%` vs `15%` Ph3; `50%` Ph2 ovarian; `11/15` CRC), **thrombocytopenia** (`15%` Ph3), anemia (`25%`), febrile neutropenia. Enhertu: `65%` neutropenia (`19%` Gr3–4 @ `5.4 mg/kg`; `51%` @ `6.4 mg/kg`) | `PMID:16983112`, `14586557`, `14707494`, `10963644`, `11230496`, Enhertu §5.2 |
| **ILD / Boxed Warning** | Free exatecan unapproved (no label). **Enhertu (DXd) Boxed Warning:** fatal/severe **ILD/pneumonitis (`12%`; `0.9%` fatal)**. Datroway: ILD + keratitis | Enhertu §5.1, Datroway label, `PMID:40864501` |
| **Genotoxicity** | **DXd clastogenic** (*in vivo* rat micronucleus, *in vitro* CHL aberration); Ames neg. No carcinogenicity studies | Enhertu §13.1 |
| **Reproductive Tox** | **Boxed Warning:** embryo-fetal harm; rat/monkey testicular atrophy, spermatid retention, ↓ sperm | Enhertu Boxed, §8.1, §13.1 |
| **Hepatic / GI / Pancreas** | **DLT liver dysfunction** @ `6.65 mg/m²`; ↑ AST/ALT/ALP (≥20% Enhertu); nausea/diarrhea/stomatitis; **2 acute pancreatitis cases** | `PMID:11193901`, `11595695`, `12114413`, `14586557` |
| **hERG / QTc / Cardiac** | Free exatecan hERG `IC50`: **data gap**. Enhertu DXd (`6.4 mg/kg`): no ΔQTc `>20 ms`; LVD warning | Enhertu §5.3, §12.2 |
| **CYP / Efflux DDI** | DXd: no CYP/transporter inhibition/induction; itraconazole/ritonavir ↑ DXd only `1.2×`. Substrate of `OATP1B1/3`, `MATE2-K`, `P-gp`, `MRP1`, `BCRP`. Exatecan: **weaker P-gp/BCRP substrate** (`RF 9.3` vs `47` SN-38) | Enhertu §12.3, `PMID:42265973`, `12237778`, `10912951`, `40762235`, `42832380` |
| **Ph3 Failure** | `NCT00023972` (N=349 PDAC): exatecan `2.0 mg/m²` + gem vs gem → **mOS `6.7` vs `6.2` mo (`P = 0.52`)**, 2× Gr3–4 neutropenia | `PMID:16983112` |

---

## 6. Conclusion
**Do NOT advance `BROAD_01738` (exatecan mesylate)** for NLRP3 aging, wet-lab assays, or pulse repurposing. It fails target validation, selectivity (`TI << 0.02`), exposure (`~230–370×` below `Kd`), route/access (IV-only non-OTC cytotoxin), and safety (myelosuppression, hepatotoxicity, clastogenicity, reproductive toxicity, fatal ILD class risk). Prioritize non-cytotoxic, oral NACHT allosteric inhibitors without DNA-damage liabilities.