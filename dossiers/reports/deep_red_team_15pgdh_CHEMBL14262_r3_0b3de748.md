<!-- task_key=deep_red_team:15pgdh_CHEMBL14262:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL14262` (`CHEMBL14262` / PubChem `CID 54681367`)

- **Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `HPGD`, `CHEMBL1293255`, UniProt `P15428`, `ENSG00000164120`, `HGNC:5154`)
- **Candidate:** `4-hydroxy-3-[(4-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one` | `C19H16O3S` | MW `324.40` | InChIKey `PTTRVYOYJOLXDP-UHFFFAOYSA-N` | Synonyms: `SCHEMBL6964708`, `BDBM50287013`
- **SMILES:** `Cc1ccc(CSc2c(O)cc(-c3ccccc3)oc2=O)cc1`
- **Tier 6 Verdict:** **`DOWNGRADE_RISK`** *(overturns Tier 5 `PROMISING_NOVEL`)*

## 1. Executive Summary
`CHEMBL14262` should **not** advance as a `PROMISING_NOVEL` lead without urgent de-risking. Its PubChem-linked composition-of-matter (CoM) patents (`EP-0729466-A1` / `WO-1995014013-A1` Parke-Davis HIV-1 protease lineage, priority `1993-11-19`, filing `1994-10-26`) are **past their 20-year statutory term (~`2014-10-26`)**, so **no CoM `PATENT_BLOCK` applies**—however, this dense 1993–1996 prior art eliminates CoM patentability for `CHEMBL14262` itself. Critically, `CHEMBL14262` carries **zero experimental 15-PGDH data**, **misses the canonical `Ser138`/`Tyr151` catalytic H-bond anchors**, sits inside a **sub-micromolar HIV-1 PR series (`CHEMBL14437`, IC50 `250 nM`, 18.3× more potent)** with **zero human off-target profiling**, and combines **two unflagged medicinal-chemistry liabilities** (acidic **4-hydroxy-2-pyrone** class bleeding/DILI/QTcF risks + **benzylic *p*-tolyl thioether** S-oxidation/reactive-metabolite liability) with **severe lipophilic-acid `Cmax,u` compression** and **on-target `HPGD` chronic-dosing hazards** (colon tumorigenesis, PHOAR1).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

PubChem `CID 54681367` links **10 patent publications** belonging to one Parke-Davis & Co HIV-1 aspartyl protease program (and `≥90%` 2D-similar PubChem neighbors, 8/8 non-rate-limited samples, each hit **7–10 patents** in the same family).

| Patent / Family | Assignee / Inventors | Key Dates & Status | Scaffold / Scope & FTO Impact |
| :--- | :--- | :--- | :--- |
| `EP-0729466-A1`, `WO-1995014014-A2` *(+ `EP-0729465-A1/B1`, `WO-1995014013-A1`, `US-5808062`, `US-6005103`, `RU-2136674-C1`)* | **Parke-Davis & Co (US)**; Domagala, Lunney, Para, Prasad, Tait *(+ Ellsworth, Ortwine, Sawyer on `'466/`'014)* | Priority `1993-11-19`; filing `1994-10-26`; published `1995–1996`; **20-yr term expired ~`2014-10-26`** *(note: Google Patents HTTP 503 / FPO HTTP 403 prevented live legal-register scraping; max 5-yr PTE would still expire ~`2019`)* | Tri-/tetrasubstituted **4-hydroxy-2-pyrones** as HIV aspartyl protease inhibitors. **CoM FTO: Clear (public domain).** **IP upside: Blocked by 30-yr prior art** (novel analogs or 15-PGDH method-of-use claims required). |
| `US-9789116-B2` (`CHEMBL5726493`), `US-9790233-B2` (`CHEMBL5726509`), `US-10301320-B2` (`CHEMBL5727011`), `US-10869871-B2` (`CHEMBL5728183`) | Case Western Reserve Univ., Univ. Texas, Univ. Kentucky *(Markowitz/Ready)* | Granted `2017–2020` (**ACTIVE**; term ~`2034–2039`) | 15-PGDH / SDR modulators (primarily `SW033291` thienopyridine-sulfoxide & analogs). Structurally distinct (`max_tanimoto 0.2239`), **but broad method-of-use claims require legal claim-chart review** before aging/regenerative indications. |
| `US-11345702-B1` (`CHEMBL5729136`) | **Myoforte Therapeutics Inc (US)** | Granted `2022` (**ACTIVE**) | Amide/piperidine 15-PGDH inhibitors (e.g., `CHEMBL5915247`, IC50 `0.5 nM`). Structurally distinct; monitor broad therapeutic-use claims. |
| `US2010284989`, `WO2010129712`; `US2006034786`/`US7705041` | Markowitz/Bertagnolli (upregulators); L'Oréal (hair/pigmentation inhibitors) | `2006–2011` | **Prior-art context:** early 15-PGDH *upregulators* (CRC chemoprevention) vs cosmetic inhibitors (tetrazole/styrylpyrazole/phenylfuran, not 2-pyrones). |
| Recent Patent Highlight `PMID:40104792` (`CHEMBL6115043`) | Rong & Liang, *ACS Med Chem Lett* `2025` | Published `2025` (**ACTIVE frontier**) | 5,6-/6,6-fused bicyclic 15-PGDH modulators reaching **`0.05 nM` A549 IC50** (`0.22 nM` rh15-PGDH). Shows severe competitive bar vs unvalidated docking hits. |

**Clinical Landscape (`ClinicalTrials.gov` v2):** `9–12` trials mention `15-PGDH`/`HPGD` (e.g., `NCT01465113` Vitamin D, `NCT01403103` withdrawn CRC, `NCT06778538` ccRCC expression, `NCT07751263` OA/AS observational); **0 interventional trials** test a small-molecule 15-PGDH inhibitor (`SW033291`: `0` trials).

---

## 3. Structural Validity, Binding-Mode Critique & Close-Analog Selectivity (`ChEMBL ≥ 0.70`)

### 3.1 Docking / MD Reality Check vs `15-PGDH` Crystallography (`UniProt P15428`)
- `CHEMBL1293255` currently holds **26,086** ChEMBL bioactivities (**723** exact `IC50`/`Ki` records; top hits **`0.05–1.4 nM`**: `CHEMBL6170291` A549 `IC50 = 0.05 nM`, `CHEMBL4070789` `Ki = 0.06 nM`, `SW033291` / `CHEMBL4061483` `Ki = 0.1 nM` [`PMID:28398755`], `IC50 = 0.76–1.23 nM`, `ALogP 6.18`, `QED 0.38`) and **7 human PDB structures** (`2GDZ` 1.65 Å, `8CVN` 2.4 Å, `8CWL` 2.9 Å, `8FD8` 3.3 Å, `9PFL` 1.65 Å, `9PFM` 1.88 Å, `12YV` 1.9 Å [`PMID:43097690`]).
- **Missing catalytic-triad anchor:** In `CHEMBL14262`'s docked/MD contact list (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`), **`SER138`**, **`TYR151`** (catalytic proton acceptor), and **`LYS155`** are **absent**. By contrast, `(R)-S(O)-SW033291` forms critical H-bonds to **`Ser138`, `Tyr151`, and `Gln148`** (`PMID:34641449`), and `12YV` highlights ordered active-site waters driving sub-nanomolar potency (`PMID:43097690`). Furthermore, `CHEMBL14262` is hyper-flat and lipophilic (**`Fsp³ = 2/19 = 0.105`**, `89.5%` sp² carbons, `3` aromatic rings, `XLogP 4.4`, `ALogP 4.61`, `TPSA 71.8 Å²` PubChem / `50.44 Å²` ChEMBL, `QED 0.71`), risking enthalpy/hydrophobic-burial inflation of `consensus_kcal = -10.531` and `md_interaction_kcal = -39.41`.
- **Historical lactone/coumarin benchmark:** In MLPCN/PubChem dataset `CHEMBL1201862`, lactone/coumarin hits on `15-PGDH` are very weak (`CHEMBL1359371` `28.2 µM`, `CHEMBL1412146` `20.0 µM`, `CHEMBL1448312` `25.1 µM`).

### 3.2 ChEMBL Close-Analog SAR (`≥ 0.70` Tanimoto; *n* = 10; plus notable `0.64–0.69` hits)
All **19** ChEMBL analogs `≥ 0.60` Tanimoto originate exclusively from **one 1996 Parke-Davis paper** (`CHEMBL1149949`, Vara Prasad et al., *Bioorg Med Chem Lett* 1996, `DOI:10.1016/0960-894X(96)00185-0`; assay `CHEMBL763239` / PubChem `AID 162183`, target `CHEMBL243`, HIV-1 protease, `Q72874`; see also `PMID:7699705`, `PMID:8630044`, `PMID:9371244`). **Zero** analogs have any non-HIV-1 PR human assay data!

| ChEMBL ID | Tanimoto | Key Substitution vs `CHEMBL14262` | HIV-1 PR `IC50` (nM) | pChEMBL | Potency vs `CHEMBL14262` | ChEMBL Alerts |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`CHEMBL14262`** | **100.0%** | **S-benzyl *p*-Me, 6-Ph** | **4,580** | **5.34** | **1.00×** | None |
| `CHEMBL14931` | 90.5% | S-benzyl, 6-(*p*-Me-Ph) *(regioisomer)* | 12,260 | 4.91 | 0.37× | None |
| `CHEMBL15001` | 78.3% | S-benzyl *m*-Me, 6-Ph | 8,540 | 5.07 | 0.54× | None |
| **`CHEMBL14792`** | **78.3%** | S-benzyl, 6-(*m*-Me-Ph) *(regioisomer)* | **860** | **6.07** | **5.33×** | None |
| **`CHEMBL14751`** | **77.8%** | S-benzyl, 6-(3,5-diMe-Ph) | **260** | **6.58** | **17.62×** | None |
| `CHEMBL280520` | 76.1% | S-benzyl *p*-COOH *(likely metabolite)* | 10,210 | 4.99 | 0.45× | None |
| **`CHEMBL14437`** | **72.3%** | S-benzyl, 6-(3,5-diMe-4-OH-Ph) | **250** | **6.60** | **18.32×** | None |
| `CHEMBL14482` | 72.0% | S-benzyl *p*-COOMe | >10,000 | — | <0.46× | Ester (`MLSMR`) |
| `CHEMBL15246` | 70.8% | S-benzyl, 6-(*m*-Et-Ph) | 2,040 | 5.69 | 2.25× | None |
| `CHEMBL278942` | 70.2% | S-benzyl *o*-Me, 6-Ph | 5,370 | 5.27 | 0.85× | None |
| `CHEMBL14859` *(0.69)* / `14298` *(0.64)* / `14828` *(0.67)* | 64–69% | S-benzyl / 6-aryl variants | **360 / 740 / 990** | 6.44–6.00 | **4.6–12.7×** | — |

**Key takeaway:** Labeling HIV-1 PR as a "weak `4.58 µM` off-target" understates the risk: minor aromatic edits drive potency **18.3× tighter (`250 nM`)**, and **mammalian aspartyl proteases** (BACE1, cathepsin D, renin, pepsin) plus **human SDR dehydrogenases** (11β-HSD1/2, 17β-HSD, CBR1, DHRS) remain completely untested.

---

## 4. Structural Alerts, Reactive Metabolites, Assay Interference & Class Liability Table

ChEMBL's stored alert table returns **`0` alerts** for `CHEMBL14262` (consistent with "PAINS-free"), but automated filters miss **4-hydroxy-2-pyrone enolic/coumarin pharmacology**, **benzylic thioether metabolic activation**, and **lipophilic-acid aggregation/PPB**:

| Liability Domain | Finding / Evidence Status | Risk | Mechanistic Rationale & Required De-risking Assay |
| :--- | :--- | :---: | :--- |
| **FTO / CoM IP** | Parke-Davis `1993–1994` priority family (`EP-0729466-A1` etc.) expired ~`2014`; active `US-9789116-B2`–`US-11345702-B1` on distinct chemotypes | **MODERATE** *(No CoM Block)* | Clear of CoM block; **no CoM patentability** on `CHEMBL14262`. Legal review of broad 15-PGDH method-of-use claims mandatory. |
| **Hepatotoxicity / DILI** | **Class proxy (`CHEMBL222559` tipranavir, FDA label `20261113`):** **Boxed Warning** for fatal clinical hepatitis/decompensation; mouse hepatocellular adenomas/carcinomas at exposures `<` human. Direct data: **none**. | **HIGH** | Benzylic *p*-tolyl thioether CYP/FMO S-oxidation (`PMID:16719389`, `PMID:36169207`) + reactive metabolite potential. Run HLM/RLM clearance, **GSH/KCN trapping**, hepatocyte cytotoxicity, BSEP inhibition. |
| **Bleeding / VKORC1 / Coagulation** | **Dual class proxy:** (1) Tipranavir FDA **Boxed Warning**: fatal/non-fatal **intracranial hemorrhage**; (2) **Sodium dehydroacetate** (4-hydroxy-2-pyrone): Vitamin K1 depletion, prolonged **PT/APTT**, multi-organ hemorrhage at `50–200 mg/kg` p.o. (`PMID:28387309`). | **HIGH** | 4-hydroxy-2-pyrone mimics 4-hydroxycoumarin/enol pharmacophore. Screen **VKORC1**, PT/aPTT, platelet aggregation, and warfarin/CYP2C9 DDI. |
| **hERG / QTc / CV** | **Tipranavir FDA label:** QTcF **+3.2 ms** (UCI `+5.6 ms`) at `500/200 mg` BID; **+8.3 ms** (UCI **`+10.9 ms`**, breaches ICH E14 `10 ms` threshold) at `750/200 mg` BID. Acidic ionization partially reduces hERG. | **MOD–HIGH** | Run manual **patch-clamp hERG** (`IC50` vs `Cmax,u`; target ≥30–100× margin), Nav1.5, Cav1.2. |
| **AMES / Genotoxicity** | Tipranavir **negative** across 5 tests (Ames, UDS, CHO, human lymphocytes, mouse MN); direct data for `CHEMBL14262`: **none**. | **LOW–MOD** | Verify **Ames (±S9)** + micronucleus after checking for thioether/benzylic oxidative mutagens. |
| **DDI / CYP / P-gp** | Tipranavir: **29× lower trough** without ritonavir boosting (CYP3A4 + intestinal P-gp); steady-state CYP2D6/3A4 inhibition & P-gp/CYP1A2/2C19 induction. Lipophilic acids frequently inhibit **CYP2C9**. | **HIGH** | Run CYP1A2/2C8/2C9/2C19/2D6/3A4 IC50 + TDI, MDR1/P-gp & BCRP efflux, UGT glucuronidation of enol `OH`. |
| **Metabolic Soft Spots** | `Ar-CH2-S-C3` sulfide → **chiral sulfoxide / sulfone**; *p*-Me → benzylic alcohol/`-COOH` (`CHEMBL280520`). | **HIGH** | Oxidation changes charge/geometry/potency unpredictably (note `SW033291` requires `(R)`-sulfoxide for `Ser138/Tyr151` H-bond). |
| **Assay Interference** | Planar `Fsp³ 0.105` lipophilic acid + conjugated 6-phenyl-2-pyrone chromophore + redox-active sulfide. | **HIGH** | Risk of **colloidal aggregation** and **UV/fluorescence quenching** in `340 nm` NADH 15-PGDH assays. Require **±0.01% Triton X-100**, orthogonal **LC-MS (`15-oxo-PGE2`)**, **SPR/ITC/DSF**. |
| **On-Target `HPGD` (Chronic)** | `Hpgd⁻/⁻`: **7.6× colon tumors** in *Apc^Min* & AOM adenomas/carcinomas (`PMID:16880406`). Human `HPGD` LoF (`rs121434480` at **`Ala140`**): **PHOAR1 / cranioosteoarthropathy**, digital clubbing (`PMID:40140750`, `PMID:39840454`). Placental NAD⁺/15-PGDH regulates labor (`PMID:42275500`). | **HIGH (Chronic)** | Incompatible with continuous systemic longevity dosing; mandates **intermittent/pulse or local/topical** regimen (`PMID:41308124`, `PMID:42748895`). |

---

## 5. PK, Ionization & Unbound Free-Concentration (`Cmax,u`) Liability Math

Measured `pKa`, `fu`, `CL`, and `t1/2` are **unavailable** for `CHEMBL14262`. Assuming an illustrative **4-hydroxy-2-pyrone enol `pKa` range of `4.0–5.5`** *(class assumption — verify experimentally)*, Henderson-Hasselbalch yields **`98.8%–99.96%` anionic ionization at pH 7.4**, dropping `LogD7.4` from `XLogP 4.4` to **`1.00–2.49`** (`1.21–2.70` from `ALogP 4.61`). Classic lipophilic-acid PK (exemplified by **tipranavir/ritonavir `500/200 mg BID`**, FDA label `20261113`: **>99.9% PPB**, `fu < 0.001`, `V = 7.7–10.2 L`, `t1/2 = 5.5–6.0 h`, total `Cmax = 77.6 ± 16.6 µM` male / `94.8 ± 22.8 µM` female → **`Cmax,u < 77.6–94.8 nM`**, `Cmin,u < 35.6–41.6 nM`) demonstrates how extreme PPB crushes free target coverage.

| Hypothetical `CHEMBL14262` `15-PGDH` `IC50` | Required Total `Cmax` (`µM` \| `mg/L`) at `fu = 0.001` *(TPV-like)* | Required Total `Cmax` at `fu = 0.005` | Required Total `Cmax` at `fu = 0.01` *(99% PPB)* | Required Total `Cmax` at `fu = 0.05` *(95% PPB)* |
| :--- | :---: | :---: | :---: | :---: |
| `1 nM` *(SW033291-class target)* | `1.00 µM` (`0.32 mg/L`) | `0.20 µM` (`0.06 mg/L`) | `0.10 µM` (`0.03 mg/L`) | `0.02 µM` (`0.006 mg/L`) |
| `10 nM` *(lead-opt floor)* | `10.0 µM` (`3.24 mg/L`) | `2.00 µM` (`0.65 mg/L`) | `1.00 µM` (`0.32 mg/L`) | `0.20 µM` (`0.06 mg/L`) |
| `100 nM` *(optimistic hit)* | **`100 µM` (`32.4 mg/L`)** | `20.0 µM` (`6.49 mg/L`) | `10.0 µM` (`3.24 mg/L`) | `2.00 µM` (`0.65 mg/L`) |
| `1,000 nM` *(typical docking hit)* | **`1,000 µM` (`324 mg/L`)** | **`200 µM` (`64.9 mg/L`)** | **`100 µM` (`32.4 mg/L`)** | `20.0 µM` (`6.49 mg/L`) |
| `4,580 nM` *(HIV-1 PR `IC50` parity)* | `4,580 µM` (`1,486 mg/L`) | `916 µM` (`297 mg/L`) | `458 µM` (`149 mg/L`) | `91.6 µM` (`29.7 mg/L`) |

**Translational verdict on dose/regimen:** To match even `1×` biochemical `IC50` (not accounting for intracellular `NAD+`/PGE2 competition or `10×` trough coverage), any potency weaker than `~10 nM` pushes total plasma exposure into the `10–1,000 µM` range—**directly overlapping toxic/DDI/QT/bleeding space** seen at boosted `77.6–94.8 µM` tipranavir. Chronic systemic aging dosing (sarcopenia `PMID:33303683`, GLP-1 lean-mass rescue `PMID:42228536`, musculoskeletal review `PMID:43176735`) is untenable for this scaffold; **only validated sub-nanomolar scaffolds** via **pulse/intermittent or localized delivery** (e.g., intra-articular cartilage `PMID:41308124`, sustained-release microparticles `PMID:35056981`, oral quinoxaline series `PMID:36322935`) warrant translational advancement.

---

## 6. Recommended Go / No-Go Gate Experiments (Before Any Medicinal Chemistry Investment)
1. **Biochemical & Orthogonal Validation (STOP if `IC50 > 1 µM` or detergent-sensitive):** Recombinant human `15-PGDH` IC50/Ki `± 0.01% Triton X-100`, plus **LC-MS `15-oxo-PGE2` readout** and **SPR/ITC**; test isolated **sulfoxide/sulfone metabolites** (S-oxidation check) and **co-crystal / HDX** to verify `Ser138`/`Tyr151` engagement.
2. **Primary Selectivity & Off-Target Panel:** Mammalian **aspartyl proteases** (BACE1, cathepsin D, renin), **SDR panel** (11β-HSD1/2, 17β-HSD1/2, CBR1), **VKORC1**, **hERG** manual patch-clamp, and **CYP2C9/3A4/2D6** + TDI.
3. **ADME / Reactive Metabolite / Genotox:** Measured **pKa, `LogD7.4`, human `fu`**, HLM/hepatocyte `t1/2` + **MetID / GSH trapping**, **Ames (±S9)**, and PT/aPTT coagulation screen.
4. **In Vivo Strategy:** Reject chronic systemic dosing; require **intermittent pulse** PK/PD (`PGE2` elevation + colon polyp surveillance in *Apc^Min* or long-term safety) or **compartment-restricted** formulation.

**Key Verified Citations:** `CHEMBL14262`, `CHEMBL1293255`, `CHEMBL1149949` (`10.1016/0960-894X(96)00185-0`), `CHEMBL4061483`, `CHEMBL222559` (FDA Aptivus label `20261113`), `UniProt:P15428`, PDB `2GDZ`/`8CVN`/`8CWL`/`8FD8`/`9PFL`/`9PFM`/`12YV`, `PMID:7699705`, `PMID:8630044`, `PMID:9371244`, `PMID:16719389`, `PMID:16880406`, `PMID:20122835`, `PMID:26068857`, `PMID:28387309`, `PMID:28398755`, `PMID:32669620`, `PMID:33303683`, `PMID:34641449`, `PMID:35056981`, `PMID:36169207`, `PMID:36322935`, `PMID:39840454`, `PMID:40104792`, `PMID:40140750`, `PMID:41308124`, `PMID:42228536`, `PMID:42275500`, `PMID:43097690`, `PMID:43176735`.