# OpenAgingLab Tier 1 Primary Audit — Ezetimibe (`BROAD_01743`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Safety Classification:** `CHRONIC_DAILY_CANDIDATE` (approved 10 mg PO QD; clean chronic CVOT safety, no boxed warning)  
**Primary Bottleneck:** Unverified direct NLRP3 binding (`MD = null`, 0 biophysical assays), severe free-concentration deficit of unchanged parent ezetimibe (`Cmax,u ≤ 1.34 nM` SD / `≤ 3.71 nM` SS fed vs. `~125–230 nM` uncalibrated docking `Kd`), rapid intestinal/hepatic UGT glucuronidation (80–90% circulating as undocked, poorly cell-permeable `SCH 60663`), and published *indirect* NLRP3 pathway modulation confounding translation.

---

## 1. Compound Identity, Chemistry & Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Brand** | Ezetimibe / Zetia® (Merck/Organon; first FDA approval 2002) | OpenFDA Zetia label (`PMID:32596471`) |
| **Chemical Name** | `1-(4-fluorophenyl)-3(R)-[3-(4-fluorophenyl)-3(S)-hydroxypropyl]-4(S)-(4-hydroxyphenyl)-2-azetidinone` | OpenFDA Zetia label |
| **Formula / MW** | `C24H21F2NO3`, `409.43 g/mol` (FDA label: `409.4`); glucuronide `C30H29F2NO9`, `585.56 g/mol` | OpenFDA; exact stoichiometric calc. |
| **SMILES (task)** | `O=C1[C@H](CC[C@H](O)c2ccc(F)cc2)[C@@H](c2ccc(O)cc2)N1c1ccc(F)cc1` | Task JSON (matches `3R,3S,4S` β-lactam) |
| **Identifiers** | `CHEMBL1138` · `CAS: 163222-33-1` · `PubChem CID: 150311` · `DrugBank: DB00973` · `UNII: EOR26LQQ24` · `RXCUI: 349556 / 352304` · `NDC: 78206-178-01` | OpenTargets; OpenFDA; `PMID:41304737` |
| **Target / Ref.** | Human NLRP3 (`CHEMBL1741208`, `UniProt:Q96P20`, aliases `CIAS1`/`NALP3`/`PYPAF1`); ref. MCC950/CRID3 (`CHEMBL3183703`, `PMID:25686105`) | OpenTargets; UniProt |
| **Access / Status** | **Prescription-only (Rx-only)** in US/UK/CA/AU; **NOT OTC**. Widely available cheap generic 10 mg oral tablets (61 DailyMed SPLs) and commercial chemical standard. | OpenFDA; DailyMed API |
| **Physicochemical** | Practically insoluble in water (BCS-II-like dissolution limits); freely soluble in EtOH/MeOH/acetone; `QED = 0.5702`; mp ~163 °C. | OpenFDA; Task JSON |

---

## 2. Structural Docking & Pocket Verification

| Metric | Value | Assessment |
| :--- | :--- | :--- |
| **Docking Energy** | Consensus `-9.42 kcal/mol` (`conf1: -8.752`, `conf2: -10.088 kcal/mol`) | Strong score; 1.34 kcal/mol inter-conformer spread |
| **Theoretical `Kd`*** | `125 nM` (25 °C) / `230 nM` (37 °C); range `40–681 nM` | *Uncalibrated `ΔG = RT ln(Kd)` order-of-magnitude only* |
| **Interactions** | `12` contacts, `4` polar contacts | Consistent with H-bonding + π/hydrophobic packing |
| **Scaffold Novelty** | `max_tanimoto = 0.1618` vs. known NLRP3 ligands | Orthogonal 2-azetidinone vs. MCC950 diarylsulfonylurea |
| **Pocket Match** | `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, ILE574_A, MET661_A, PHE575_A, THR439_A, TYR443_A` | **9/10 residues** lie within 4.5 Å of `RM5` in `PDB:7ALV` |
| **MD Stability** | `md_verdict: null` · `RMSD: null` · `E_int: null` | **Major gap:** no dynamic validation or MM-GBSA/PBSA |

Direct geometric inspection of `PDB:7ALV` (2.835 Å X-ray of human NLRP3 NACHT domain bound to sulfonylurea inhibitor `RM5` + ADP; `PMID:34687713`, `DOI:10.1016/j.jmb.2021.167309`) confirms **9 of 10** docked residues (`ALA227_A`, `ALA228_A`, `ARG578_A`, `ILE411_A`, `ILE574_A`, `MET661_A`, `PHE575_A`, `THR439_A`, `TYR443_A`) directly line the canonical MCC950/CRID3 (`8GI` in `PDB:7PZC`, `PMID:35114687`, `DOI:10.1038/s41586-022-04467-w`) intramolecular-glue pocket; `ASP662_A` sits immediately adjacent to `MET661_A`. Ezetimibe's `4`-hydroxyphenyl or secondary benzylic alcohol likely forms polar contacts near `ARG578`/`THR439`, while its bis-(4-fluorophenyl) core occupies the hydrophobic cleft—**but `SCH 60663` (phenolic glucuronide, the 80–90% circulating species) was never docked.**

---

## 3. PubMed / EuropePMC Novelty & Pharmacology Audit

### 3.1 Direct Binding vs. Indirect Pathway Novelty
- **Direct NLRP3 binding novelty: HIGH (unvalidated).** EuropePMC `TITLE_ABS:ezetimibe AND (docking OR "direct binding" OR SPR OR CETSA) AND (NLRP3 OR inflammasome)` returned **0 hits**. No published `IC50`, `Ki`, `Kd`, SPR, ITC, CETSA, ATPase, or mutagenesis evidence links ezetimibe (or `SCH 60663`) to direct NLRP3 NACHT engagement. *(Transparency note: direct ChEMBL REST queries to `ebi.ac.uk/chembl/api` timed out during this audit; `CHEMBL1138` and `CHEMBL3183703` were verified via OpenTargets GraphQL, and quantitative potencies below are sourced directly from PubMed/EuropePMC.)*
- **Indirect NLRP3 inflammasome modulation: ALREADY PUBLISHED (9 `TIAB` hits in PubMed; 8 in EuropePMC).** Crucially, **every mechanistic study attributes NLRP3 suppression to upstream signaling or lipid clearance**, and none tests NLRP3 binding directly:
  - **`PMID:28933629`** (*Autophagy* 2017; cited 204): Mouse MCD-diet steatohepatitis (`10 mg/kg/day` PO, 4 wk) + primary macrophages. Ezetimibe induced AMPK–TFEB-mediated autophagy (MAPK/ERK-linked) and suppressed NLRP3–IL-1β in an **autophagy-dependent** (`Atg7`-dependent) manner.
  - **`PMID:25520429`** (*J Lipid Res* 2015; cited 88): `foz/foz` NASH mice (`5 mg/kg/day` PO, 8 wk). Ezetimibe (± atorvastatin) dissolved hepatocyte cholesterol crystals, dispersing NLRP3+ Kupffer cell crown-like structures (upstream crystal-trigger clearance).
  - **`PMID:31998437`** (*Oxid Med Cell Longev* 2020; cited 116): Rat MCAO ischemic stroke; **intranasal** ezetimibe 1 h post-MCAO reduced TXNIP, NLRP3, cleaved caspase-1, and IL-1β via AMPK/Nrf2/TXNIP—**reversed by dorsomorphin (AMPK inhibitor) and Nrf2 siRNA**.
  - **`PMID:38145344`** (*FASEB J* 2024; cited 11): Rat cisplatin nephrotoxicity (`10 mg/kg/day` PO, 14 d) suppressed TXNIP/NLRP3/caspase-1/IL-1β/IL-18 and TXNIP/ASK1; **protection abolished by dorsomorphin**.
  - **`PMID:42692163`** (*Neuropharmacology* 2026): Rat 3-nitropropionic acid striatal neurodegeneration (`10 mg/kg/day` PO, 21 d, ± simvastatin) enhanced AMPK/SIRT1 and suppressed NF-κB/NLRP3 inflammasome/gliosis.
  - Reviews: `PMID:32559626` (2020; notes limited non-lipid pleiotropic evidence for ezetimibe vs. statins), `PMID:29976096` (2018), `PMID:42787573` (2026), `PMID:43107736` (2026).

### 3.2 Canonical Target, Off-Targets & Clinical Biomarkers
- **Primary target — NPC1L1 (`UniProt:Q9UHC9`):** Direct binding of labeled ezetimibe-glucuronide demonstrated `Kd = 220 nM` (human), `40 nM` (rhesus), `540 nM` (rat), and `12,000 nM` (mouse) (`PMID:15928087`); cryo-EM mechanism confirmed (`PMID:32596471`). Explains clinical LDL-C reduction via 54% intestinal cholesterol-absorption blockade (OpenFDA).
- **Transport / Off-target pharmacology:** Ezetimibe-glucuronide inhibits **OATP1B1/1B3/2B1** (`IC50 = 0.14–0.26 µM`; parent is 30–100× less potent; `PMID:18551036`). Parent also blocks **hNTCP** (HBV/HDV viral entry; `PMID:24845614`, `PMID:24717262`), activates **Nrf2** (`PMID:27634173`), and was predicted/reported to disrupt the **HK1::14-3-3γ** interface (linked to retrospective ADRD HR `0.14`, 95% CI `0.06–0.34`, `PMID:39263528` — observational, requires RCT validation).
- **Human inflammation biomarker:** Meta-analysis of 53 RCTs (`PMID:35988111`) showed modest hs-CRP reduction with statin+ezetimibe (`WMD −0.2 mg/L`, 95% CI `−0.4, −0.1`, `P < 0.001`), **significantly correlated with LDL-C lowering**—consistent with indirect lipid-driven inflammation attenuation rather than MCC950-like direct NLRP3 blockade.
- **Clinical trials:** Major completed CVOTs include **IMPROVE-IT** (`NCT00202878`, `PMID:26039521`, N=18,144, HR `0.936`, 95% CI `0.89–0.99`, `P=0.016`) and **SHARP** (`PMID:21663949`), plus `NCT00474123` (anti-inflammatory effects), `NCT00653796`, and recruiting `NCT06649240`; **no** registered trial directly tests NLRP3/IL-1β target engagement.

---

## 4. Human Oral PK, Free-Concentration Math & Delivery Assessment

**FDA Zetia (10 mg PO) Reference:** Absolute `%F` **cannot be determined** (practically insoluble in aqueous injection media); high inter-subject AUC CV (35–60%). Rapid intestinal & hepatic **Phase II glucuronidation** via **UGT1A1, UGT1A3, UGT2B15** produces the phenolic glucuronide `SCH 60663` (80–90% of plasma drug; `UGT2B7` forms trace benzylic `SCH 488128`, `PMID:14977865`). Enterohepatic recycling yields multiple plasma peaks (`t1/2 ≈ 22 h`; ~2× steady-state accumulation, `PMID:15871634`). Excretion: 78% feces (69% unchanged), 11% urine (9% glucuronide). Transporters: **P-gp (`ABCB1`), MRP2 (`ABCC2`)** (`PMID:16513445`) and **OATP1B1** (`PMID:18551036`); `UGT1A1*28/*28` alters parent exposure (`PMID:20865252`). High-fat meals increase parent `Cmax` by `+38%` (AUC unchanged).

| Analyte / Scenario (10 mg PO) | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | `fu` (FDA >90% bound cap)* | `Cmax,u` (nM) | vs. Pred `Kd` (230 nM @ 37 °C) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Parent** (SD fasted) | `3.4–5.5` | `8.3–13.4` | `≤ 0.10` | **`≤ 0.83–1.34`** | **`≤ 0.004–0.006×`** (**≥171× short**) |
| **Parent** (est. SS 2× + fed 38%) | `~15.2` | `~37.1` | `≤ 0.10` | **`≤ 3.71`** | **`≤ 0.016×`** (**≥62× short**) |
| **Glucuronide `SCH 60663`** (SD fasted) | `45–71` | `76.9–121.3` | `≤ 0.10` | **`≤ 7.69–12.1`** | **`≤ 0.033–0.053×`** (**≥19× short**) |
| **Glucuronide `SCH 60663`** (est. SS 2×) | `~142` | `~242.5` | `≤ 0.10` | **`≤ 24.3`** | **`≤ 0.106×`** (**≥9.5× short**) |

*\*FDA label specifies `>90%` plasma protein binding (`fu < 0.10`) without separating parent vs. glucuronide; if true parent `fu` is lower (e.g., illustrative `fu = 0.01`), parent `Cmax,u` drops to `0.08–0.13 nM` (SD), **>1,700× below** predicted `Kd`.*

- **Allometric rodent-to-human gap:** Prior NLRP3 efficacy studies dosed `5–10 mg/kg/day` PO in mice/rats (`PMID:25520429`, `28933629`, `38145344`, `42692163`). FDA allometric scaling gives **HED = `24–97 mg/day`** (60 kg adult)—**`2.4×–9.7×` above the 10 mg/day clinical dose**.
- **Cytosolic & BBB access flags:** NLRP3 is **intracellular/cytosolic**. Unchanged parent is scarce systemically due to first-pass glucuronidation; conversely, `SCH 60663` is anionic/polar and relies on active uptake (e.g., hepatic `OATP1B1/2B1`), limiting passive macrophage/CNS entry. No quantitative human CSF/brain `B/P` ratio was verified; notably, `PMID:31998437` bypassed oral/BBB limits via **intranasal** delivery in rats.
- **Formulation & delivery note:** BCS-II poor solubility + massive intestinal UGT first-pass strongly motivates **enabling formulations** (e.g., cocrystals `PMID:41304737`, co-amorphous solid dispersions `PMID:43113001`, mesoporous silica `PMID:22190350`) **or non-glucuronidable phenol-masked / bioisosteric analogs** if direct systemic/CNS NLRP3 engagement is ever validated.

---

## 5. Clinical Safety & Toxicology Matrix

| Domain | Verified Evidence | Risk Level |
| :--- | :--- | :---: |
| **Boxed Warning** | **None** (single-agent Zetia label) | Low |
| **hERG / QT Prolongation** | No FDA QT warning; digoxin/ECG studies showed no clinically relevant QTc signal; no published hERG `IC50` liability found (`TITLE_ABS` search: 0 direct hERG papers) | Low |
| **Hepatic / DILI** | ALT/AST ≥3× ULN: `1.3%` with statin vs. `0.4%` statin alone (FDA 5.2). Rare idiosyncratic severe cholestatic or autoimmune hepatitis (`PMID:16797241`). Avoid in **Child-Pugh B/C** (3–6× AUC). | Low–Mod |
| **Muscle / Renal** | Rare myopathy/rhabdomyolysis (mostly with statins/fibrates; FDA 5.3). No dose adjustment in renal impairment (1.5× AUC at CrCl ≤30 mL/min). | Low |
| **Carcinogenesis / Genotox** | Negative 104-wk rat (`~20×` AUC) & mouse (`>150×` AUC) bioassays. Negative Ames, human lymphocyte chromosomal aberration, and in vivo mouse micronucleus (FDA 13.1). | Very Low |
| **Repro / Fertility** | No rat fertility impairment (`~7×` AUC). Skeletal variants at `10×` (rat) / `150×` (rabbit) AUC (NOEL `6×` / `134×`). Present in rat milk (pup/maternal `0.5`); insufficient human pregnancy data. | Low |
| **CYP / DDI Profile** | Neither inhibitor nor inducer of CYP1A2, 2D6, 2C8/9, or 3A4 (cocktail trial). **Key DDIs:** cyclosporine (`+240%` AUC, `+290%` Cmax; up to `12×` in severe RI), fenofibrate (`+48%` AUC; cholelithiasis risk), cholestyramine (`−55%` AUC). | Low |
| **Geriatric / Long-Term** | ~2× total AUC in ≥65 yr (not clinically meaningful). IMPROVE-IT (`N=18,144`, 6 yr median): muscle, gallbladder, hepatic, and cancer rates similar to statin alone (`PMID:26039521`). | Very Low |
| **Regimen Fit** | **`CHRONIC_DAILY_CANDIDATE`** (safe daily oral drug; **Rx-only**, not OTC) | Favorable |

---

## 6. Recommended Gating Experiments (Go / No-Go)

1. **In silico (low cost, Day 1):** Dock `SCH 60663` (phenolic glucuronide) alongside parent ezetimibe into `PDB:7ALV` / `PDB:7PZC` and run ≥100 ns explicit-solvent MD + MM-GBSA on both species (using `RM5`/MCC950 `CHEMBL3183703` as control).
2. **Direct biophysical engagement (Gating):** SPR / ITC / thermal shift (DSF) or NLRP3 NACHT ATPase assay with **both** parent ezetimibe and `SCH 60663` (go threshold: direct `Kd / IC50 < 100 nM` for `SCH 60663` or `< 10 nM` for parent, matching achievable `Cmax,u`).
3. **Mechanistic specificity counterscreen:** LPS + nigericin **THP-1 / primary BMDM IL-1β release** in the presence of AMPK inhibitor (dorsomorphin) and in `Atg7`/`AMPK`-KO cells, plus AIM2/NLRC4 specificity panel (to deconvolute direct NLRP3 inhibition from `PMID:28933629`/`31998437` indirect pathways).
4. **If direct binding fails but modest affinity persists (e.g., 100–500 nM):** Treat the 2-azetidinone scaffold (`max_tanimoto = 0.1618`) strictly as a **medicinal-chemistry starting point**—replacing/masking the `4`-OH UGT hotspot and optimizing polar contacts around `ARG578` rather than repurposing standard oral Zetia 10 mg.