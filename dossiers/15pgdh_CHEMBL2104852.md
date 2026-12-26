# Tier 1 Audit: METRENPERONE (`CHEMBL2104852`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Fit:** `REJECTED_CLINICAL_SAFETY`

## 1. Executive Summary & Chemical Identity

Metrenperone (`R-50970`, `Sinomedol`, CAS `81043-56-3`, PubChem CID `72005`, `CHEMBL2104852`, UNII `W1O4FV809G`, EINECS `279-678-7`, `DTXSID20230867`, KEGG `D05015`) is a never-marketed Janssen `4-(4-fluorobenzoyl)piperidin-1-ylethyl` `pyrido[1,2-a]pyrimidin-4-one` 5-HT2A antagonist (USAN 1989; `-perone` stem) labeled *"Antimyopathic (veterinary)"* in KEGG. Despite ChEMBL `max_phase = 2.0`, it has **0 ClinicalTrials.gov records**, **0 FDA/OpenFDA labels or approvals**, and **0 human PK/efficacy publications**.

- **Identifiers & Properties:** SMILES `Cc1ccc2nc(C)c(CCN3CCC(C(=O)c4ccc(F)cc4)CC3)c(=O)n2c1`; InChIKey `AXQRPYKSPHUOGZ-UHFFFAOYSA-N`; `C24H26FN3O2`; MW `407.49 Da`; ALogP `3.59` / XLogP `2.7`; TPSA `54.68 A^2` (ChEMBL) / `53 A^2` (PubChem); HBD/HBA/RotB `0/5/5`; 3 aromatic rings; QED `0.6068`; Ro5 violations `0`.
- **Docking vs. Reality:** Consensus docking = **`-10.11 kcal/mol`** (`conf1 -10.231`, `conf2 -9.988`; implied `Kd = 38.8 nM` at 298 K / `75.2 nM` at 310 K; 15 contacts, 4 polar; `max_tanimoto = 0.2118`). However, metrenperone's des-7-methyl twin **pirenperone** (`CHEMBL18331`, 77.0% sim) is **Inconclusive (`17.78-19.95 uM`) / Inactive** against human 15-PGDH (`AID 894`), indicating **~230- to 500-fold docking overprediction**.
- **Rejection Drivers:** (1) Class-defining **hERG/QTc/TdP toxicophore** across all profiled analogs (`70.8 nM-9.52 uM`); (2) **~18,000- to 59,000-fold off-target potency inversion** favoring 5-HT2 over putative 15-PGDH; (3) **no human PK** and untenable free-exposure margins; (4) never-marketed veterinary status.

## 2. Novelty, Active-Site Pose & Analog SAR

**PubMed/EuropePMC Novelty:** Searches for `metrenperone OR "81043-56-3" OR "R 50970" OR "R-50970" OR "R50970" OR "R 50 970" OR Sinomedol` returned **12 PubMed hits** for `metrenperone` (17 expanded; 3 non-drug noise hits: `PMID:42229354`, `35331192`, `31310941`) and **19 EuropePMC hits**. **Zero** link metrenperone to 15-PGDH/HPGD/PGE2. All biological records are animal/veterinary: feline 5-HT bronchoconstriction (`PMID:6615080`), piglet endotoxic shock (`PMID:2932262`), bovine ARDS/*Pasteurella* pneumonia at `0.025-0.10 mg/kg IM` (`PMID:8378609`, `8427462`, `8328224`, `8342355`, `8384736`, `8807017`, `8884022`, `8814531`, `10030126`), rabbit acute tendon healing (`PMID:19842899`, `20130893`), plus LAMMA N-oxide MS (`PMID:3242660`) and DFT review (`PMID:33299000`). Metrenperone is **novel on PubMed for 15-PGDH**, yet its **chemotype already failed to confirm as a potent hit in NCGC qHTS (`AID 894`/`2429`/`2407`/`2427`, `PMID:21072165`)**.

**Active-Site Comparison (UniProt `P15428`):** `Tyr151` is the catalytic proton acceptor (`151-155` NAD+ motif); `Ser138` and **`Gln148`** bind substrate (`PDB:2GDZ` 1.65 A, `8CVN` 2.4 A, `8CWL` 2.9 A, `9PFL` 1.65 A, `9PFM` 1.88 A). Metrenperone contacts `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A` inside the substrate/NAD+ cleft, but lacks the high-affinity catalytic anchoring and induced-fit closure of nanomolar benchmarks (`SW033291`, `SW209415`/`SW222746`, `PMID:26068857`, `28398755`, `33303683`, `41308124`, `40397680`, `42398271`).

| Compound (`ChEMBL` / `CID`) | Sim.* | Ph. | MW/ALogP | 15-PGDH (`CHEMBL1293255`) | Primary / Off-Target Affinity | hERG (`KCNH2`, `CHEMBL240`) |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Metrenperone** (`2104852`/`72005`) | 100% | 2v | 407.5/3.59 | None (dock `-10.11 kcal/mol`) | 5-HT2A antag. (no ChEMBL Ki) | None (shared toxicophore) |
| **Pirenperone** (`18331`/`4847`) | 77% | 2 | 393.5/3.28 | `AID 894`: **17.78, 19.95 uM** *Inconcl.*; 1 rep *Inact.* | 5-HT2 `Ki 0.3-1.0 nM` (`PMID:3543362`, `3746815`); 5-HT2C `60 nM`†; 5-HT1A `1.7 uM`; OATP1B1 `94%`/1B3 `103%` @10 uM | **`1.12, 4.47 uM`** (`AID 588834`); **`4.73 uM`** (`2284432`); **`9.52 uM`** (`1671200`) |
| **Setoperone** (`2105437`/`68604`) | 64% | 2 | 401.5/2.93 | None | 5-HT2A `2.3`, alpha1A `12`, D2 `24 nM` (`PMID:35939391`) | None in ChEMBL |
| **Ketanserin** (`51`/`3822`) | <45%‡ | 4 | 395.4/2.42 | `AID 894`: `39.8, 0.56 uM` *Inconcl.*; ChEMBL `7.94 uM` *Act.* | 5-HT2A `Ki 0.23-2.0 nM`; H1 `2.0 nM`; alpha1A `59-300 nM` (`PMID:37468498`) | **`1.77 uM`** (`PMID:37468498`); **`2.39 uM`** (`1671200`); **`2.62 uM`** (`2284432`); **`3.55 uM`** (`588834`) |
| **Altanserin** (`62919`/`3033677`) | <45%‡ | 2 | 411.5/3.79 | `AID 894`: **14.13 uM** *Act.* | 5-HT2A PET ligand | None in ChEMBL |
| **Ritanserin** (`267777`/`5074`) | 49% | 2 | 477.6/5.48 | None | 5-HT2A `0.45-4.2`, 5-HT2C `0.71-4.1`, H1 `12 nM` | **`70.8 nM`** (`CHEMBL1201862`) |
| **Risperidone** (`85`) | — | 4 | — | None | 5-HT2A/D2 antagonist | **`151-260 nM`** `IC50` (CiPA mod. TdP) |
| **Paliperidone** (`1621`) | — | 4 | — | None | 5-HT2A/D2 antagonist | **`1.00-1.30 uM`** `IC50` |
| **SW033291** (`4061483`/`3337839`) | — | Pre | 412.6/6.18 | **`Ki 0.1 nM`**, `IC50 0.76-2.2 nM` (`PMID:28398755`) | Selective 15-PGDH probe | — |

*\*ChEMBL similarity vs. metrenperone; `2v` = Phase 2 veterinary/unmarketed. †Annotated human in `CHEMBL1123653`, assay text specifies porcine choroid plexus. ‡Identical `4-(4-fluorobenzoyl)piperidin-1-ylethyl` tail with quinazolinedione headgroup.*

## 3. Oral PK, Delivery & Free-Concentration Math

Metrenperone has **no published human or plasma veterinary PK**. Exposure is bracketed using **ketanserin** (closest clinical `4-(4-fluorobenzoyl)piperidine` analog, `PMID:2036747`, `39121715`).

| Parameter | Metrenperone (Direct) | Ketanserin Ref. (`PMID:2036747`, `39121715`) |
| :--- | :--- | :--- |
| Oral Dose / Regimen | None (0 human trials) | `20-40 mg` PO BID (`10-40 mg` PET) |
| Absorption / `%F` | Unknown (calf IM; rabbit PO/topical) | `>98%` absorbed; **`%F ~ 50%`** (first-pass) |
| Metabolism | Unknown (N-oxides, `PMID:3242660`) | **Ketone reduction -> ketanserinol** (`<2%` unchanged) |
| Protein Binding (`fu`) | Unknown | `~95%` bound (**`fu ~ 0.05`**, albumin) |
| `Vd` / `t1/2` / CNS | Unknown (PD >=12 h in calves) | `Vd 3-6 L/kg`; **`t1/2 14.3 h`** (28 h CKD); BBB+ (`EC50 2.52 ng/mL`) |
| `Cmax` total / `Cmax,u` | Unknown (calf `0.1 mg/kg`*: `~82 nM` / **`4.1 nM`**) | **`100-140 ug/L` (`253-354 nM`)** / **`12.6-17.7 nM` free**; trough `40 ug/L` (`5.1 nM`) |

*\*Illustrative bolus estimate using `Vd = 3 L/kg`, `fu = 0.05`, `MW = 407.49 Da`. Elderly ketanserin AUC rises ~60% (`PMID:2285655`).*

- **Potency vs. `Cmax,u` (analog-anchored):** Matching pirenperone's weak `17.8 uM` 15-PGDH signal at `fu = 0.05` requires **total `Cmax = 355.6 uM` (`144.9 mg/L`)** — **1,004- to 1,406-fold above** ketanserin `40 mg BID` peak, **4.0- to 15.8-fold above** pirenperone hERG (`1.12-4.47 uM`), and **~18,000- to 59,000-fold above** 5-HT2 `Ki` (`0.3-1.0 nM`).
- **Ketanserin internal benchmark:** `15-PGDH 7.94 uM / Cmax,u 17.7 nM` = **449-fold shortfall** (vs. `100-fold` hERG ratio at `1.77 uM`, which already causes clinical QTc prolongation).
- **Optimistic docking `Kd` (`38.8 nM` @ 298 K / `75.2 nM` @ 310 K):** Still **2.2- to 6.0-fold above** ketanserin `Cmax,u` (`12.6-17.7 nM`) while fully saturating CNS 5-HT2A (`6.4 nM` total PET `EC50`).
- **Delivery:** Oral permeability is likely high (`TPSA 54.7 A^2`, 0 HBD, Ro5=0), though the `4-fluorobenzoyl` ketone is a conserved first-pass reduction soft spot; liposomal/sublingual formulations cannot resolve hERG or selectivity failure.

## 4. Safety, Off-Targets & Regimen Classification

- **hERG / QTc / TdP (`CRITICAL STOP`):** The protonatable piperidine N + `4-fluorobenzoyl` aryl ketone matches the canonical hERG pore toxicophore (`PMID:18262683`, `36142644`). Every profiled analog inhibits hERG (`70.8 nM-9.52 uM`). In a randomized DB trial (`n=221`, `PMID:2132179`), ketanserin `40 mg BID` prolonged QTc `400 -> 418 ms` (`p<0.01`), with **30% experiencing `ΔQTc > 30 ms`** (vs. 8% placebo), and caused rechallenge-confirmed **TdP** (`PMID:2079190`). Caveat: ChEMBL `CHEMBL1036646` (`PMID:18262683`) records pirenperone guinea pig IV `10 mg/kg` as `Emax = -116.0 ms` ("maximal QTc prolongation") — likely a sign-convention artifact requiring original-table check rather than reassurance.
- **5-HT2 / alpha1 / H1 / DDI / Cytotoxicity:** High CNS entry drives sedation, orthostasis, and serotonergic effects (pirenperone anxiety pilot `15-60 mg/day`, `PMID:6670580`). Benzoylpiperidines exhibit higher affinity at **human 5-HT2B** than rat (`PMID:8632342`), flagging valvular risk if dosed chronically. Pirenperone strongly inhibits **OATP1B1 (`93.87%`) / OATP1B3 (`102.57%`)** at `10 uM` (`CHEMBL3039007`, `PMID:23571415`) and **CYP2D6 (`7.94 uM`) / CYP3A4 (`19.95 uM`)** (`CHEMBL1201862`; note unconfirmed qHTS hits at `PKM 6.3 nM`, `SMN2 17.8 nM`, `EHMT2 22.4 nM`). Acute cytotoxicity is low (pirenperone rat myoblasts `IC50 232.3 uM`, macrophages `>76.25 uM`, `CHEMBL3392926`; DNA re-replication `AID 624296`/`624297` inactive). No FDA black-box/DILI labels (unmarketed).
- **On-Target 15-PGDH Caution:** As a colon tumor suppressor opposing COX-2/PGE2 (`PMID:16864780`), even selective nanomolar 15-PGDH inhibitors warrant intermittent pulse dosing rather than chronic daily exposure.
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for chronic daily or intermittent pulse repurposing).

## 5. Access, Patents & Recommendation

- **Access:** Not OTC, not a generic, never marketed for humans. Research reagent via **69 PubChem SIDs** and **32 vendors** (e.g., MedChemExpress, TargetMol, LGC Standards, Biosynth, CymitQuimica, Adooq BioScience, InvivoChem, BOC Sciences, Biorbyt); **125 PubChem-linked patents**.
- **Residual Caveat & Action:** Metrenperone itself lacks direct human PK, hERG patch-clamp, and 15-PGDH `IC50` data. Do **not** advance to MD, animal aging studies, or clinical repurposing; only a paired **biochemical 15-PGDH `IC50` + manual hERG patch-clamp** counter-screen is warranted if formal closure is desired (expected: `15-PGDH >10 uM`, `hERG <5 uM`). Prioritize non-basic, hERG-clean nanomolar scaffolds (`SW033291` / quinoxaline amides, `PMID:36322935`).