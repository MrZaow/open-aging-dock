# OpenAgingLab Tier 1 Audit: Ritanserin (`BROAD_03767`) × NLRP3 (`CHEMBL1741208`)

## Executive Verdict: `REJECTED_CLINICAL_SAFETY`

- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (fails both chronic daily *and* intermittent pulse criteria).
- **Summary:** Ritanserin (`R-55667`; CAS `87051-43-2`) is novel against NLRP3 and docks in the canonical MCC950/NACHT–HD2 pocket (`-9.346 kcal/mol`, MD `RMSD 2.291 Å`), but carries **disqualifying cardiac proarrhythmic risk**: potent human hERG blockade (`70.8 nM`, `AID 588834`; `213.1 nM`, `AID 1671200`) validated by **QTc prolongation across three RCTs**, peaking at **`+41 ± 11 ms` (SEM, `p<0.05`) at 10 mg BID** (`PMID:3142775`). Extreme chronic accumulation (`t1/2` up to `433 h`), nM `5-HT2A/2C` and `H1` polypharmacology (`75–82%` acute sedation/fatigue), low-`µM` cytotoxicity (`3.0–5.2 µM`), zero confirmed NLRP3 potency (`AID 743279` inconclusive; `AID 900/923` inactive), and **non-approved regulatory status** mandate rejection.

## 1. Identity, Physicochemical Profile & Commercial Access

| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| **Names / Codes** | Ritanserin; `R-55667`; *Tiserton* (unmarketed); `NSC-758470`; USAN 1985 (`-anserin`) | `CHEMBL267777`; CID `5074` |
| **CAS / GSRS / InChIKey** | `87051-43-2` / `145TFV465S` / `JUQLTPCYUFPYKE-UHFFFAOYSA-N` | PubChem CID `5074` |
| **Formula / MW** | `C27H25F2N3OS` / `477.58 Da` (`1 ng/mL = 2.094 nM`) | `CHEMBL267777` |
| **SMILES** | `Cc1nc2sccn2c(=O)c1CCN1CCC(=C(c2ccc(F)cc2)c2ccc(F)cc2)CC1` | Task JSON / ChEMBL |
| **LogP / TPSA / Ro5** | `ALogP 5.48` (1 Ro5 viol.); `XLogP 5.2`; `TPSA 37.6 Å²` (ChEMBL, excl. S) / `61.2 Å²` (PubChem) | ChEMBL / PubChem |
| **HBD / HBA / RotB / QED** | `0` / `5` (ChEMBL; `6` PubChem) / `5` / `4` arom. rings / `QED 0.38` | ChEMBL / PubChem |
| **MCC950 Benchmark** | `CHEMBL3183703` (NLRP3 `IC50 5.0–8.1 nM`, MDM/THP-1): `MW 404.49`, `ALogP 2.99`, `TPSA 108.6 Å²`, `HBD 3`, `QED 0.73` | ChEMBL `CHEMBL3183703` |
| **Approval / Phase** | **Never approved or marketed** (`first_approval=None`; OpenFDA `404`). ChEMBL/PubChem: **Max Phase 2** (`NCT00000187`, cocaine, COMPLETED); BroadHub tag lists Phase 3 (discrepancy—discontinued without authorization). | ChEMBL; CT.gov; OpenFDA |
| **OTC / Vendors** | **Not OTC / no generic.** Research only (`235` SIDs): Sigma-Aldrich, Tocris, MedChemExpress, TargetMol, Santa Cruz, Alfa Chemistry, ApexBio, AK Scientific, BLD Pharm, AChemBlock. GHS: `H315/H319/H335`. | PubChem / ECHA |

## 2. NLRP3 Novelty & Structural Assessment (UniProt `Q96P20`)

- **PubMed / EuropePMC:** Pre-fetched PubMed: `0` hits. EuropePMC `TITLE_ABS` (`ritanserin` × `NLRP3/inflammasome/pyroptosis/IL-1β/caspase-1/GSDMD`): `1` hit (`PMID:10683495`, 2000), showing ritanserin did not alter exogenous IL-1β-induced hypophagia (not inflammasome inhibition). Broad full-text hits (`80`) mention 5-HT/DGKα/MAPK separately alongside NLRP3 in reviews—**zero** papers report direct NLRP3 binding/inhibition. `DGKα/DGKA` × `NLRP3` `TITLE_ABS`: `0` hits.
- **Bioassays:** ChEMBL `CHEMBL1741208` (`2,478` records): **`0`** for `CHEMBL267777`. PubChem (`2,775` assays for CID `5074`): **`AID 743279`** (IL-1β AlphaLISA inflammasome qHTS) = **`Inconclusive`**; **`AID 900` & `923`** (Caspase-1 qHTS/counterscreen) = **`Inactive`**.
- **Analogs & CNS Neuroinflammation:** Scaffold `max_tanimoto = 0.19` vs known NLRP3 inhibitors. Indirect inflammasome modulation is reported for trazodone (`PMID:35273086`), clozapine (`PMID:32121312`), and paliperidone (`PMID:33290967`), while some antipsychotics *trigger* astrocyte NLRP3 pyroptosis (`PMID:35615587`). In `SOD1*G93A` ALS mice, ritanserin **increased** microglial/astrocytic activation, TDP-43 mislocalization, and motor decline (`PMID:36926731`, 2023).
- **Docking/MD Critique:** Pose (`consensus -9.346`, `conf1 -9.405`, `conf2 -9.287 kcal/mol`; MD `STABLE_BINDER`, `RMSD 2.291 Å`, interaction `-41.13 kcal/mol`) contacts `ALA227, ARG578, LEU628, PHE410, PHE575, PRO352, VAL353`—the canonical **MCC950/NACHT–HD2 pocket** (UniProt `Q96P20`: NACHT `220–536`, Walker A `226–234`; mutagenesis at `228`, `351`, **`578`** abolishes MCC950 binding/activation). However, with **`HBD = 0`** and **`ALogP = 5.48`**, ritanserin lacks MCC950's acidic sulfonylurea H-bond clamp (`HBD = 3`, `TPSA = 108.6 Å²`), indicating high **hydrophobic desolvation-bias risk**.

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL267777`)

The `bis(4-fluorophenyl)methylidene-piperidine` tertiary amine confers sub-nM aminergic affinity and a classic hERG-binding pharmacophore:

| Target (`ChEMBL ID`) | Species | Metric | Potency | Source / Note |
| :--- | :--- | :--- | :--- | :--- |
| `5-HT2` (`CHEMBL2093870`) | Rat | `Ki`/`IC50`/`Kd` | `0.26`/`0.4`/`1.59 nM` | `PMID:1346653`, `8410990` |
| `5-HT2A` (`CHEMBL224`) | Human/unsp. | `Ki` | `0.45–4.22 nM` | PDSP `4.22 nM` (`CHEMBL5442175`); `RT 68 min` (`PMID:42108579`) |
| `5-HT2C` (`CHEMBL225`) | Human | `Ki` | `1.8–4.09 nM` | `CHEMBL3734659`/`5442175` |
| `5-HT2B` (`CHEMBL1833`) | Human | Inhib. (`10 µM`) | `89.4%` (inv. ag.) | `CHEMBL5442219`; cryo-EM `PMID:42313494` |
| `H1` (`CHEMBL231`) / `D3` (`CHEMBL234`) | Human | `Ki` | `12.17 nM` / `35.54 nM` | `CHEMBL5442175` (`H1` drives sedation) |
| **`hERG` (`CHEMBL240`)** | **Human** | **qHTS FluxOR** | **`70.8 nM` (Active)** | **`AID 588834` (`PMID:35205076`)** |
| **`hERG` (`KCNH2`)** | **Human** | **qHTS fluor.** | **`213.1 nM` (Active)** | **`AID 1671200`** |
| `α1A` (`CHEMBL229`) / `D2` (`CHEMBL217`) | Human | `Ki` | `172.4` / `184.0 nM` | `CHEMBL5442175` (rat `D2` `3.0 nM`, `α1` `29 nM`) |
| `D4`/`DAT`/`D1A`/`α2A`/`SERT` | Human | `Ki` | `238–568 nM` | `CHEMBL5442175` |
| `CaV1.2` (`I_Ca1.2`) | Rat artery | `Ki` (inact.) / `Kr` | `1.58` / `3.61 µM` | `PMID:32132658` (2020) |
| `CYP2D6` / `CYP3A7` | Human | qHTS antag. | `3.09–15.5` / `15.5 µM` | `AID 1645840`, `1671196`, `1963596` |
| `CYP3A4` / `CYP2C9` / `CYP2C19` | Human | qHTS | `19.95–43.65 µM` | Inconc./inact. (`CHEMBL1201862`) |
| `DGKα` (`CHEMBL4105787`) | Human | `IC50` | `>5,000 nM` (β/γ/ζ/ι `>10 µM`) | `PMID:37465293`; dual DGKα (`PMID:27974147`, `30158316`) |

*5-HT2B note:* Mitral valvulopathy stems from `5-HT2B` **agonism** (`PMID:28806488`); inverse agonism (`PMID:42313494`) reduces adult valve risk, though `5-HT2B` disruption is teratogenic (`PMID:40667631`).

## 4. Human Oral PK & Free-Concentration (`Cmax,u`) Math

- **Absorption / `%F`:** Absolute `%F` from IV/PO crossover is **not publicly reported** in accessible indexed abstracts. Robust absorption occurs (`10 mg` healthy `AUC = 3,867 ± 1,413 ng·h/mL`, `PMID:1910052`), while antacids/uremia delay `Tmax` (`+2.5 h`) and cut `Cmax` `-39%` (`73.6 ± 26.9 ng/mL`) and `AUC` `-47%` (`2,031 ± 636 ng·h/mL`, `PMID:1910052`).
- **Metabolism / Clearance:** Extensive hepatic metabolism; minimal renal clearance (hemodialysis `t1/2 = 39 ± 23 h` vs healthy `41 ± 14 h`, `PMID:1910052`). Specific UGT/SULT/CYP mass-balance fractions are unavailable in public abstracts. Cimetidine `800 mg/day` slightly lowered `Cmax` (`105.0 ± 9.2` vs `125.0 ± 13.8 ng/mL`, `p=0.0039`) with unchanged `AUC`/`t1/2` (`PMID:8473547`), consistent with slowed absorption rather than potent CYP3A4 victim kinetics.
- **Accumulation:** Chronic `10 mg/day × 28 d` (`n=10`, `PMID:7565034`) showed extreme variability (`CV = 65%` initial, `52%` ss), accumulation factor **`R = 6.9 ± 8.3` (SEM)**, and two outliers with **`t1/2 = 279 h` and `433 h` (11.6–18.0 d)** due to expanded `Vd` and low clearance.
- **CNS/BBB:** Confirmed functionally (`5 mg` PO increased SWS `+51.4%`, `PMID:7984285`; `10–20 mg` gave `75–81.8%` somnolence/fatigue, `PMID:3095082`; CSF assay `PMID:2888936`).
- **Protein Binding (`fu`) Gap:** Exact experimental human `fu` was **not retrievable** in accessible databases/abstracts; sensitivity math spans `fu = 0.005–0.05` (typical for `ALogP 5.2–5.5` basic amines).

| Regimen (Source) | Total `Cmax` (`ng/mL` / `nM`) | `Cmax,u` (`fu=0.005`) | `Cmax,u` (`fu=0.01`) | `Cmax,u` (`fu=0.02`) | `hERG 70.8 nM / Cmax,u` (`fu=0.01`)* | `hERG 213 nM / Cmax,u` (`fu=0.01`)* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `5 mg` SD est. | `62.5` / `130.9 nM` | `0.65 nM` | `1.31 nM` | `2.62 nM` | `54.1×` | `162.8×` |
| `10 mg` SD (`PMID:8473547`) | `125.0` / `261.7 nM` | `1.31 nM` | `2.62 nM` | `5.23 nM` | **`27.1×` (<30× FAIL)** | `81.4×` |
| `10 mg`+EtOH (`PMID:8590616`) | `143.0` / `299.4 nM` | `1.50 nM` | `2.99 nM` | `5.99 nM` | **`23.6×` (<30× FAIL)** | `71.2×` |
| `20 mg` SD est. (`PMID:3095082`) | `250.0` / `523.5 nM` | `2.62 nM` | `5.23 nM` | `10.47 nM` | **`13.5×` (FAIL)** | `40.7×` |
| `10 mg` QD ss (`R≈2×` est.) | `250.0` / `523.5 nM` | `2.62 nM` | `5.23 nM` | `10.47 nM` | **`13.5×` (FAIL)** | `40.7×` |
| `10 mg` QD ss (`R≈5×` est.) | `625.0` / `1,308.7 nM` | `6.54 nM` | `13.09 nM` | `26.17 nM` | **`5.4×` (SEVERE)** | **`16.3×` (FAIL)** |

*\*Redfern/ICH target: `hERG IC50 / Cmax,u ≥ 30×`. Steady-state peaks are order-of-magnitude estimates from SD `Cmax` and `R = 6.9 ± 8.3` (`PMID:7565034`).*

- **Exposure-to-Target:** Achieving `Cmax,u=100 nM` (`fu=0.01`, if NLRP3 `IC50=100 nM`) requires **`10 µM` total (`4,776 ng/mL`)**—**`38.2×` > `10 mg` SD `Cmax`**, **`1.4×` > hERG `70.8 nM` (unbound)** (`141.2×` total), **`3.3×` > HEK293 cytotox (`3.01 µM`)**, and **`23.7×` > `5-HT2A` `Ki` (`4.22 nM`, unbound)**. Liposomal/sublingual delivery would worsen QTc risk.

## 5. Safety & Toxicology Matrix

| Domain | Verified Evidence | Risk |
| :--- | :--- | :--- |
| **hERG / QTc / Cardiac** | Human hERG active at **`70.8 nM`** (`AID 588834`) & **`213.1 nM`** (`AID 1671200`). **Three RCTs show QTc prolongation:** HTN (`n=18`, `10 mg BID × 4 wk`): **`ΔQTc = +41 ± 11 ms` (SEM, `p<0.05`)**, QRS unchanged (`PMID:3142775`); alcohol (`n=423`, `2.5–5 mg/d × 11 wk`): **dose-related QTc ↑** (`PMID:8956382`); cocaine (`n=65`, `10 mg/d × 10 wk`): **significant QTc ↑** (`PMID:9359980`). `CaV1.2` `Ki=1.58 µM` (`PMID:32132658`); canine Purkinje depression `10–40 mg/L` (`PMID:1728042`). | **CRITICAL (DISQUALIFYING)** — `8×` ICH E14 `5 ms` flag |
| **Cytotox. / Genotox.** | HEK293 **`3.01–4.25 µM`** (`AID 1224868/1224872/1224874/1224886/1224887`); HMLE `5.23 µM` (`AID 463074`); U251/GL261/JWL578 `5 µM` (`AID 1620151–1620153`); VMM39/B16 `10 µM` (`AID 1620154–1620155`). DT40 DDR: WT `7.50 µM`, Rev3/Rad54-Ku70 `13.33 µM` (`AID 743012/743014/743015`). DGKα/c-RAF apoptosis (`PMID:30158316`, `37392305`, `41227366`). | **HIGH** |
| **CNS / Neuro** | Acute `10–20 mg` AEs `75–81.8%` vs `25%` placebo (somnolence/fatigue, `PMID:3095082`). Worsened ALS mice (`PMID:36926731`) and blocked post-stroke motor recovery (`PMID:29135714`, 2018). | **HIGH** |
| **DILI / Liver** | No clinical DILI label (unmarketed); acute rat study protected vs CdCl2 liver injury at `3 mg/kg i.p.` (`PMID:17420952`). | **LOW / DATA GAP** |
| **Dev. / Repro.** | Zebrafish (`5–10 µM`): microphthalmia, pericardial edema, craniofacial defects (`PMID:41412499`, 2026); `5-HT2B` disruption is cardiac neural crest teratogen (`PMID:40667631`). | **HIGH** |
| **CYP / DDI / Washout** | `CYP2D6` (`3.09–15.5 µM`), `CYP3A7` (`15.5 µM`); extreme `t1/2` (`279–433 h`) complicates washout & additive QTc DDIs. No FDA boxed warning solely due to non-approval. | **HIGH** |

## 6. Conclusion

**`REJECTED_CLINICAL_SAFETY`.** Do **not** advance ritanserin to NLRP3 assays or in vivo aging studies. Long/erratic elimination (`41 h` mean; `279–433 h` outliers) rules out intermittent pulsing, while therapeutic exposures (`262–1,309 nM` total) directly breach the `30×` hERG margin and drive clinically significant QTc prolongation (`+41 ± 11 ms`). Any future scaffold exploration would require removing the basic piperidine and introducing polar Walker A/`ARG578` H-bond anchors—creating a distinct non-ritanserin chemotype.