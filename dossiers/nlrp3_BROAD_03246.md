# Primary Audit Dossier: Palosuran (`BROAD_03246`) vs. Human NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(tentative research-only; **not** cleared as `CHRONIC_DAILY_CANDIDATE` pending safety/PK de-risking)*

## 1. Executive Summary & Chemical Identity

Palosuran (`ACT-058362`, USAN `-osuran`) is a Phase 2 urotensin-II receptor (`UTS2R`/`CHEMBL3764`) antagonist discontinued by Actelion for lack of efficacy in diabetic nephropathy (`CHEMBL567303`; `PMID:20231521`; `PMC3143724`). It docks into the canonical MCC950/CRID3 allosteric NACHT pocket of human NLRP3 (`PDB:7ALV`, `UniProt:Q96P20`) with high scaffold novelty (`max_tanimoto = 0.2125`) and no prior direct NLRP3 bioactivity. Although tolerated up to `2,000 mg` SD and `500 mg BID` MD in humans (`PMID:19625629`; `PMID:30384375`), **`UNCERTAIN_NEEDS_DATA`** applies due to: zero experimental NLRP3/MD data; unpublished `%F`, `fu`, BBB, and hERG/QTc; monoaminergic off-targets (`HTR2C`, `HTR1D`, `HTR2B`, `DRD2`) plus `CYP3A7`/`CYP2D6` hits; and low estimated `Cmax,u` (`4.3–43 nM` at `125 mg BID`).

| Field | Free Base (`BROAD_03246`) | Sulfate Salt (Clinical) | HCl Salt |
| :--- | :--- | :--- | :--- |
| ChEMBL / PubChem | `CHEMBL567303` / `CID:10173280` | `CHEMBL1164032` / `CID:11318295` | `CID:137891318` |
| CAS | `540769-28-6` | `882410-86-8` | `2469274-58-4` |
| Formula / MW | `C25H30N4O2` / `418.54 g/mol` | `C25H32N4O6S` / `516.6 g/mol` | `C25H31ClN4O2` / `455.0 g/mol` |
| InChIKey / Physchem | `WYJCYXOCHXWTHG-UHFFFAOYSA-N`; `XLogP 3.3`/`ALogP 3.73`, `TPSA 77.5 Å²`, `HBD 3`, `HBA 4`, `RTB 6`, `QED 0.57`, `Ro5 viol. 0` | Investigational salt (`PMID:15146030`) | Research salt |
| Regulatory / Access | Max Phase 2 (`first_approval: null`, `availability_type: null`); **not OTC / not generic**; `105` PubChem SIDs | `13` PubChem SIDs (research vendors) | Research only |

## 2. Structural Docking Audit (NLRP3 NACHT Pocket)

- **Scores & MD:** Consensus `-9.479 kcal/mol` (`conf1: -9.233`, `conf2: -9.724`); `11` contacts / `2` polar; `md_verdict = null` (no RMSD or MM-GBSA validation). Empirical docking carries ±2–3 kcal/mol error.
- **Pocket Mapping (`UniProt:Q96P20`, 1,036 aa):** All 10 docked residues (`ALA227_A, ALA228_A, PRO352_A, MET408_A, ILE411_A, THR439_A, ARG578_A, TYR632_A, MET661_A, ASP662_A`) verified in `Q96P20`. **9/10** lie ≤`4.5 Å` (10/10 ≤`5.5 Å`) of `RM5` (NP3-146) in **`PDB:7ALV`** (2.835 Å, `PMID:34687713`).
- **Electrostatic Risk:** `ALA227–228` sit in the Walker A/P-loop (`Q96P20:226–234`). Benchmark inhibitors `CRID3`/`MCC950` (`CHEMBL3183703`, human MDM/THP-1 `IC50 = 5.0–8.1 nM`, `pChEMBL 8.09–8.30`) and `NT-0796` (`CHEMBL5409389`, `IC50 = 0.32 nM`, `pChEMBL 9.49`) are **acidic diarylsulfonylureas** forming ionic H-bonds to `ARG578` and P-loop backbone NHs. Palosuran lacks an acid and carries a **basic tertiary piperidine** (protonated at pH 7.4), creating false-positive risk driven by hydrophobic packing (benzyl-piperidinol + 2-methylquinoline) with only 2 polar contacts.

## 3. Novelty Audit & Pathway Confounders

- **Direct NLRP3 novelty: HIGH.** `0` ChEMBL `CHEMBL1741208` records, `0` PubChem NLRP3 BioAssays, and `0` PubMed papers reporting direct palosuran–NLRP3 binding/inhibition. Only `PMID:30353214` (2019) matched `(palosuran AND IL-1beta/NLRP3)` — a murine CLP sepsis model reducing lung `Il1b`, `Tnf`, `Il6`, `Nfkb`, and `Uts2r` mRNA (`PMID:29133126`, 2018 showed similar IL-1β reductions in diabetic sepsis).
- **Upstream `UTS2R → NLRP3` confounder:** Five PubMed papers link UII/UTS2R signaling to NLRP3/pyroptosis: `PMID:42410254` (2026, capsanthin), `PMID:38820434` (2024, `SB-611812`/astragaloside IV via cAMP/PKA), `PMID:34242679` (2021, UII 500 nM induces cardiomyocyte NLRP3/caspase-1/IL-1β/IL-18/GSDMD-N pyroptosis via calcineurin, blocked by urantide), `PMID:33371762` (2021, preeclampsia correlation), and `PMID:35677442` (2022, MDD pyroptosis signature). Cellular IL-1β assays **must** include `UTS2R`-KO controls (and check `SIGMAR1`, `PMID:38232537`). Notably, `PMID:31518496` (2019) proposed CsA renoprotection in rats may be UT-independent (rodent UT `Ki > 1 µM`).
- **Literature fact-check:** Review `PMC3143724` claimed Malagon et al. (2008) identified palosuran as a somatostatin antagonist; primary abstract `PMID:18289730` actually tested UII/URP at porcine `sst2`/`sst5`, and `PMID:17931748` (2008) showed palosuran did **not** reverse somatostatin's insulinostatic effect.

## 4. Pharmacology & Off-Target Panel (`1,952` ChEMBL Rows; `171` PubChem Assays)

| Target (Human unless noted) | ID | Readout | Value | Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| `UTS2R` (membrane) | `CHEMBL3764` | `IC50` / `Ki` | `3.6` / `5.0 nM` | `CHEMBL1164032`; monkey `Ki 4.0 nM` (`CHEMBL4845`); mouse/cat `Ki > 1 µM`. |
| `UTS2R` (intact cell/artery) | `CHEMBL3764` | `Ki` / `IC50` / `Kb` | `41–276` / `320–323 nM` / `>1.6–2.2 µM` | **10–54× loss** intact cells; **392–690×** monkey arteries (`PMID:18587423`; `AID:445488/445489`). Rat `pD'2 5.2` (`PMID:15146030`); `IC50 120 nM` (`PMID:30608334`). |
| `HTR2C` | `CHEMBL225` | PDSP `Ki` | **`138.8 nM`** (`92.3%`) | `pChEMBL 6.86`; CNS/neuroendocrine risk. |
| `HTR1D` | `CHEMBL1983` | PDSP 10 µM | **`91.7%` inhib.** | No secondary `Ki`; vascular/CNS risk. |
| `DRD2` | `CHEMBL217` | PDSP `Ki` | `595.5 nM` (`65.3%`) | EPS/prolactin risk if CNS-penetrant. |
| `TMEM97` (sigma-2) | `CHEMBL4105907` | PDSP `Ki` | `955.9 nM` (`86.0%`) | Cellular stress/CNS off-target. |
| `SLC6A4` (SERT) / `SLC6A2` (NET) | `CHEMBL228`/`222` | PDSP `Ki` | `995.3` / `1,087.4 nM` | Monoamine reuptake inhibition. |
| `ADRA2A` | `CHEMBL1867` | `Ki` / Tango | `1,018.4 nM` / `61.6%` inhib. | Antagonist (`%Max -2.2%`); BP/sedation. |
| `HTR2A` / `SIGMAR1` | `CHEMBL224`/`287` | PDSP `Ki` | `1,588.6` / `1,703.0 nM` | CNS / NLRP3-pathway confounder (`PMID:38232537`). |
| `HTR2B` | `CHEMBL1833` | PDSP 10 µM | **`62.2%` inhib.** | **No `Ki`/functional call** — valvulopathy gate required. |
| `CYP3A7` / `CYP2D6` / `CYP3A4` / `CYP2C9` | PubChem qHTS | Potency | `5.35` / `8.49` / `37.9` (inc.) / inact. µM | `AID:1963596`, `1645840–1645842`; DDI low at 125 mg BID, check ≥500 mg BID. |

`NEIL1` (`CHEMBL4523426`: `-12.6%`), `CAR` (`AID:2202728`), and `CYP3A7` stability (`AID:2282659`) were inactive.

## 5. Human Oral PK, Delivery & Free-Concentration Math

| PK / ADME Metric | Value / Evidence | Source |
| :--- | :--- | :--- |
| Dosing Regimens | SAD `5–2,000 mg` PO; MAD to `500 mg BID`; Phase 2 `125 mg BID` (13.5 d–4 wk) | `PMID:19625629`, `30384375`, `16952491`, `19843053`, `20231521` |
| Oral `%F` / First-Pass | **`%F` unpublished.** HLM extraction `E_H = 53.0%` of liver blood flow → well-stirred `F_H ≤ 0.47` (`47%` max even if `F_a·F_g = 1`). | `CHEMBL2346623` (`PMID:23453841`) |
| Profile / Clearance | Rapid uptake (`tmax 1–3 h`, range `0.67–4.3 h`), **double peaks (~1 h, ~4 h)** (enterohepatic/biphasic uptake); urine unchanged `<3%`. Specific CYP/UGT/SULT pathways **unpublished**. | `PMID:19625629`, `30384375`, `16952491`, `19843053` |
| `Cmax` / `AUC_τ` (`125 mg BID`) | GM `Cmax = 180 ng/mL` (95% CI `125–260`) = **`430 nM`** (`299–621 nM`, free-base MW `418.54`; `348 nM` sulfate basis); GM `AUC_τ = 581 ng·h/mL` (`Cav,ss = 116 nM` total). *(Corrects `PMC3143724` error writing `≤260 nM` instead of `ng/mL`.)* | `PMID:19843053` |
| `t1/2` / Accumulation | `t1/2 ≈ 20 h` (SD)–`25 h` (MD); SS `4–5 d`; accum. `1.7–2.5×`. Linear ≤`500 mg` SD; **supraproportional** MAD up to `500 mg BID`. | `PMID:19625629`, `30384375`, `16952491` |
| `fu` (PPB) / BBB | Exact `%PPB`/`fu` **unpublished**; strong albumin binding noted (`PMC3143724`). Borderline CNS physchem (`TPSA 77.5`, `HBD 3`, basic amine); **no BBB/P-gp data**. | `PMC3143724`; PubChem |

**Free-Concentration Math (`125 mg BID`, `Cmax,tot = 430 nM`, `Cav,ss,tot = 116 nM`):**
- Assuming illustrative PPB `90% / 95% / 99%` (`fu = 0.10 / 0.05 / 0.01`): `Cmax,u = 43.0 / 21.5 / 4.3 nM` (upper CI `62.1 / 31.1 / 6.2 nM`); `Cav,u = 11.6 / 5.8 / 1.2 nM`.
- Docking `-9.479 kcal/mol` corresponds *illustratively* to `Kd ≈ 113 nM` (298 K) / `209 nM` (310 K) (±2 kcal/mol span: `4 nM–5.2 µM`).
- **Margin `Cmax,u / Kd(310 K)`:** **`0.21×` (`fu=0.10`), `0.10×` (`fu=0.05`), `0.02×` (`fu=0.01`)** — **5–50× below 1× coverage** at `125 mg BID` (cf. `MCC950` `IC50 = 5–8 nM`). Even `500 mg BID` (linear floor `Cmax,tot ≈ 1,720 nM`; higher given supraproportionality) yields `Cmax,u ≈ 17–172 nM`, risking `HTR2C` (`Ki 139 nM`) and `CYP2D6`/`3A7` engagement.
- **Delivery:** High `E_H` (`0.53`) and albumin binding favor medicinal-chemistry optimization over liposomal/sublingual reformulation once direct potency is confirmed.

## 6. Clinical Safety, Trials & Gating Next Steps

- **Trials (`ClinicalTrials.gov = 0` under `palosuran`/`ACT-058362`):** European/Actelion trials: SAD (`PMID:19625629`), MAD (`PMID:30384375`), 13.5-d diabetic nephropathy (`PMID:16952491`: `-24.3%` UAE, `p = 0.014`, ACEi/ARB-confounded), 4-wk T2DM insulin clamp (`PMID:19843053`, `n = 20`: negative), and 4-wk Phase 2 crossover (`PMID:20231521`, `n = 54`: **negative** on UAE/BP/GFR/RPF). Discontinued for lack of efficacy (`CHEMBL567303`).
- **Safety Table & Gaps:**

| Safety Domain | Status | Evidence / Gap |
| :--- | :--- | :--- |
| Acute human tolerability | **Favorable** | Well tolerated to `2,000 mg` SD / `500 mg BID` MD; no SAEs, ECG, or lab trends (`PMID:19625629`, `30384375`). |
| Regulatory warnings | **None** | `0` ChEMBL drug warnings; `0` black-box warnings (`CHEMBL567303`). |
| Cytotoxicity (in vitro) | **Mixed** | `AID:1296008` inactive/inconc.; `Multiplex HEK293T` (`10 µM`) `85–88%` normal, `0%` permeab. **Flag:** `Incucyte` human fibroblast (`CHEMBL4725213`, `10 µM`) `GR = -0.3` (6 h), `0.32` (18 h), `0.22` (24 h) vs ctrl `1.02–1.11` (HEK293T `0.83–0.95` @ 6–12 h, `t=0` rep2 `-1.0` outlier; U2OS `0.73–0.98` @ 18–24 h). |
| hERG / QTc | **Missing** | No published hERG `IC50` or TQT study. |
| Cardiac valvulopathy (`HTR2B`) | **Missing** | `62.2%` binding @ 10 µM; agonist vs antagonist unknown. |
| DILI / Chronic / Repro / Carc. | **Missing** | No chronic (>4 wk) human safety or public tox/genotox data. |

- **Gating Experiments:** (1) Direct SPR/DSF/ATPase on recombinant human NLRP3 NACHT (`Q96P20`) vs `MCC950` (`CHEMBL3183703`); (2) Human THP-1/PBMC LPS/nigericin IL-1β & pyroptosis `IC50` ± `UTS2R` KO and ±10% FBS (albumin shift); (3) Triplicate ≥`100 ns` MD + MM-GBSA on `PDB:7ALV` pose (check `ARG578`/piperidine protonation); (4) Human `fu`, Caco-2/P-gp efflux, hERG patch-clamp, `HTR2B` functional assay, and CYP/UGT/SULT phenotyping.