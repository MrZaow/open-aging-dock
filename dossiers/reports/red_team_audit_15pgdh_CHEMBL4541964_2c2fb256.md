<!-- task_key=red_team_audit:15pgdh_CHEMBL4541964 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Zatolmilast (`CHEMBL4541964`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `DOWNGRADE_RISK` | **Prior:** `PROMISING_NOVEL` (`tier_c_promising_followup`)  
**Compound:** Zatolmilast (`BPN14770`; CAS `1606974-33-7`; InChIKey `LTSUMTMGJHPGFX-UHFFFAOYSA-N`), 2-(4-((2-(3-chlorophenyl)-6-(trifluoromethyl)pyridin-4-yl)methyl)phenyl)acetic acid (`C21H15ClF3NO2`, MW `405.80`, `aLogP 5.64` [1 Ro5 violation], `TPSA 50.19 Å²`, `HBA 2`, `HBD 1`, `QED 0.60`, pH 7.4 solubility `95 µM`).  
**Target:** 15-PGDH (`HPGD`; UniProt `P15428`; `CHEMBL1293255`) | **Primary MoA:** PDE4D partial NAM (`CHEMBL288`, PDB `6NJJ`).

## 1. Critique of `prior_verdict`

1. **Novelty (`0` hits) — CONFIRMED:** Zero 15-PGDH hits in PubMed, EuropePMC, or ChEMBL (`0/104`; EUbOPEN `CHEMBL5724796` excluded 15-PGDH).
2. **`mouse Cmax,u ~141 nM` at HED — REFUTED (20–140× high):** ChEMBL `19231187` (`28,265.16 nM` = `11,470 ng/mL`) mislabels the dose as *"3 to 10 mg/kg PO."* Primary source `PMID:31013090` (`PMC7444661`) assigns `Cmax 11,475 ± 3,570 ng/mL` to **`30 mg/kg PO`** (HED `2.43 mg/kg` = **`170 mg`/70 kg**, **6.8×** the `25 mg` dose, **1.7× > `100 mg` human MTD**). At `25 mg BID`, protocols (`NCT03569631` `Prot_000`; `NCT03817684` `Prot_002`) project `Cavg >200 ng/mL` (`493 nM` total). With human `fu=0.005` (`99.5%` PPB; species `99.5–99.8%`), **`Cavg,u` ≈ `1.0–2.5 nM`** (est. `Cmax,u 2.0–7.4 nM`).
3. **Safety (*"clean hERG/vascular/Ph3"*) — UNDERSTATED:** No rat/dog vasculopathy (`PMID:31013090`), but protocols disclose **hERG activation (`+12%` @`10 µM`, `+33%` @`30 µM`)**, **dog `100 mg/kg` QTc `+~30 ms`/HR `+10 bpm` (F), pale livers + mild ALT (`2/8`), and periportal vacuolation (`3/8`)** (`NOAEL 30 mg/kg`), **biliary conjugate-only excretion**, **nonlinear `3–5×` BID accumulation**, **`20%` ALT/AST & `90%` TEAEs in elderly (`40 mg BID`, 8d)**, and **`100 mg` emetic MTD**.
4. **Efficacy & Confounding:** FXS Ph3/Ph2-3 (**EXPERIENCE-301** `NCT05358886`, n=171; **EXPERIENCE-204** `NCT05163808`, n=163) **missed primary `NIH-TCB CCC`** (May 13, 2026), mirroring AD Ph2 **PICASSO** (`NCT03817684`, n=255, missed `RBANS-DMI`). Potent PDE4D engagement (`7.4–7.8 nM`) overlaps clinical exposure.

## 2. Quantitative PK & Free-Drug Occupancy

Sponsor `fu` (`Prot_000`/`002`): mouse `0.005`, rat `0.004`, dog `0.002`, human `0.005` (`PMID:31013090`: `99.5–99.8%` PPB). Oral `%F 80–100%` (ChEMBL: mouse `82%`, rat/dog `80%`); `t1/2` rat `4.8 h`, mouse `10–11 h`, dog `11 h`, human **`11–13 h`**, `Tmax 1.5–3 h`. Hepatocyte `EH`: human `16%`, rat `8.2%`, dog `17%`, cyno `12%` (`88%` microsomal stability, 30 min). Brain `B/P 0.32–0.48`; **`Kp,uu 0.18`** (`PMID:37525115`; MDCK-MDR1 `Papp 3.72–7.18 × 10^-6 cm/s` @`3 µM`, ER `<1.92`; ChEMBL `19231104` `B-A=1.0` reflects a blank XML field in `PMC7444661`).

| Regimen / Source | Dose (HED) | Total (`ng/mL`) | Total (`nM`) | `fu=0.005` | `fu=0.002` | `Cu/PDE4D7` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mouse 1 h (`PMID:30131563`) | `0.03 mg/kg` (`0.17 mg`) | `35 ± 4` | `86.2` | `0.43 nM` | `0.17 nM` | `0.06×` |
| Mouse `Cmax` (`PMID:31013090`) | `0.3 mg/kg` (`1.7 mg`) | `153 ± 29` | `377.0` | `1.89 nM` | `0.75 nM` | `0.24×` |
| Mouse 1 h (`PMID:30131563`) | `1 mg/kg` (`5.7 mg`) | `1,305 ± 113` | `3,216` | `16.08 nM` | `6.43 nM` | `2.06×` |
| Mouse `Cmax` (`PMID:31013090`)* | **`30 mg/kg` (`170 mg`)** | `11,475 ± 3,570` | `28,277` | **`141.4 nM`** | `56.6 nM` | **`18.1×`** |
| Human proj. `Cavg` (`Prot_000`) | `10 mg` | `~60` | `147.9` | `0.74 nM` | `0.30 nM` | `0.09×` |
| Human `Cmin` (Ph2 FXS) | `25 mg BID` | `~100` | `246.4` | `1.23 nM` | `0.49 nM` | `0.16×` |
| Human proj. `Cavg` (`Prot_000`) | `25 mg BID` | `>200` | `492.9` | **`2.46 nM`** | `0.99 nM` | `0.32×` |
| Human est. `Cmax,ss`† | `25 mg BID` | `~400–600` | `986–1,479` | **`4.9–7.4 nM`** | `2.0–3.0 nM` | `0.63–0.95×` |

*\*ChEMBL `19231187` mislabels dose "3–10 mg/kg". †From `Cavg ~200 ng/mL` & PTF `156–249%` (elderly) / `171–179%` (young); MAD showed supraproportional `Cmax`/`AUC12` & `3–5×` BID accumulation (SS Day 2–4). Exact human `Cmax,ss` is undisclosed (`PMID:39488698`: N1 ERP vs serum `rho=0.608, p=0.036, n=12`).*

**Occupancy at `25 mg BID` (`Cu/(Cu+IC50)` at `Cavg,u 2.46` / est. `Cmax,u 6.78 nM`):**
- `IC50 1.0 nM`: `71.1% / 87.1%` (viable only at SW033291/MF-300 potency).
- `IC50 2.5 nM`: `49.6% / 73.1%` (borderline; PDE4D overlaps).
- `IC50 10 nM`: `19.8% / 40.4%` (sub-therapeutic trough).
- `IC50 50 / 100 / 1,000 nM`: `4.7/2.4/0.2%` trough (`11.9/6.3/0.7%` peak) — non-viable.
*(No PDE4D7 shift @`1 mg/mL` BSA in `PMID:31013090`, below physiological `35–50 mg/mL` HSA; free-drug rule holds pending 4% HSA assay.)*

## 3. Selectivity, Off-Targets & 15-PGDH SAR

All `104` ChEMBL records (`6` docs) lack 15-PGDH (`CHEMBL1293255`):

| Target (`ChEMBL`) | Construct | Value | Selectivity / Note | Source |
| :--- | :--- | :--- | :--- | :--- |
| PDE4D7 (`CHEMBL612545`) | hS129D (active) | `7.8 nM` (`Imax 90.2%`) | Primary target (`pIC50 8.11`) | `CHEMBL4396869` |
| PDE4D3/D5 (`CHEMBL612545`) | hS54D (active) | `7.4 nM` (`Imax 89.0%`) | `PMC7444661` cites D5 | `CHEMBL4396869` |
| PDE4D7 WT / D2 / UCR2del | Non-phos / mono / cat | `1,018 / 127 / 6,561 nM` | `131× / 16× / 841×` weaker | `CHEMBL4396869` |
| mPDE4D7 WT / Y271F | Mouse / humanized | `133 / 2.9 nM` | `17.1×` WT mouse shift | `CHEMBL4396869` |
| PDE4B1 (`CHEMBL275`) | hS133D | `2,013 nM` | `258×` (`225×` paper); other PDEs NA | `CHEMBL4396869` |
| CYP3A4/2C19/2C9/2D6 | Fluorescent | `15/43/>51/>100 µM` | `>2,000×` `Cmax,u` (`10–30×` total) | `CHEMBL340` etc. |
| hERG (`CHEMBL240`) | Patch clamp | `>10 µM` (`+12%/+33%`) | Activation @`10/30 µM` | `Prot_000`/`002` |
| BRD4/AurA/CDK2/GSK3β | EUbOPEN DSF | `-4.37/-2.10/+1.64/-1.53 °C` | Likely destabilization artifact | `CHEMBL5724796` |

*(`CHEMBL5729229` cites PDE4D/4B `>1 µM`, conflicting with `PMID:31013090`, `CHEMBL5126533`, `5226307`, `5385892`.)*

**Pocket SAR:** Predicted contacts (`ASN95, GLN147, GLN148, GLY184, ILE190, ILE210, LEU139, LEU191, MET143, MET213`) overlap **`9/10`** (`≤4.5 Å`; only `GLN147` missing) with cryo-EM 15-PGDH inhibitors (`8CVN` SW209415 `CHEMBL5794676`, `IC50 1.3–2.6 nM`; `8CWL` SW222746; `2GDZ` `NAD+`), **but miss key polar/catalytic anchors:** `SER138` (`2.55–2.84 Å`), **`TYR151`** (`2.81–2.94 Å`), `LYS155`, `PHE185`, `TYR217`, `THR246`. As an acidic diarylmethane (`Tanimoto 0.203`, `aLogP 5.64`) vs. neutral leads (`SW033291` `CHEMBL4061483`, `IC50 2.2 nM, Ki 0.1 nM`; `MF-300`, `IC50 ~1.6 nM`, `NCT07921420` Ph2 sarcopenia), phenylacetic acids (e.g., diclofenac) only hit `20–40 µM`; docking (`-10.36 kcal/mol`) / MD (`-31.91 kcal/mol`, `1.79 Å`) may reflect lipophilic burial.

## 4. Safety, Metabolism, Clinical & Pathway Risks

- **Acyl Glucuronide & DDI:** Unhindered **phenylacetic acid (`-CH2COOH`)** flags **acyl-glucuronide / idiosyncratic DILI** risk. Bile-duct-cannulated rats excreted **only biliary conjugate** (no urine parent; human hepatocytes `<1%` metabolite, `EH 16%`). Shionogi completed 3 Ph1 studies in 2025: **rosuvastatin DDI (`NCT07011992`, n=12, Aug — `BCRP`/`OATP1B1`/`1B3` probe)**, **hepatic impairment (`NCT07018492`, n=32, Nov)**, and **severe renal (`NCT07012005`, n=14, Dec)**. Saturable biliary transport likely drives `3–5×` BID accumulation.
- **Tox & Clinical AEs:** Ames−; rat `60 mg/kg` NOAEL (`28d/13w`, no vasculopathy; `100 mg/kg` inappetence/weight loss). Dog **`NOAEL 30 mg/kg`** (`HED 1,135 mg`): `100 mg/kg` → emesis, tremor, weight loss, **`~30 ms` QTc/`+10 bpm` HR (F)**, pale livers/mild ALT (`2/8`), **reversible periportal vacuolation (`3/8`)**. Humans: SAD MTD **`100 mg`** (`NCT02648672`: nausea `4/6`, vomiting `2/6`); young `75 mg QD` ×8d (`NCT02840279`): nausea `4/6`, vomiting `2/6`, low appetite `3/6`. **Elderly (`≥60 y`) `40 mg BID` ×8d: `90%` TEAEs (vs `30–50%`), `40%` headache, `20%` diarrhea, `20%` hot flush, `20%` ALT/AST rise.** FXS Ph2 (`NCT03569631`, n=30, `25 mg BID`, `PMID:33927413`): vomiting `10%` vs `6.7%` pbo; 1 SAE (bursitis). **PICASSO AD Ph2** (`NCT03817684`, elderly, 12 wk): **nausea `0/86` vs `4/80` (`5.0%`) `10 mg` vs `5/85` (`5.9%`) `25 mg`; diarrhea `3/86` (`3.5%`) vs `5/80` (`6.3%`) vs `6/85` (`7.1%`)**; SAEs `2/80, 2/85, 2/86` (cholecystitis & rhabdomyolysis `10 mg`; presyncope & femoral neck fracture `25 mg`). **EXPERIENCE-301/204** missed primary endpoints (May 2026; adult `FXS-NRS` secondary+; OLE `NCT05367960` active; well tolerated).
- **Pathway & FTO:** 15-PGDH is a **GI tumor suppressor**; `PGE2–EP2/EP4` (`Gαs`→cAMP) + PDE4D blockade yields **super-additive cAMP amplification** (CRC risk, cardiac `PDE4D3–RyR2` arrhythmia, PDE4 anorexia/weight loss opposing sarcopenia). Tetra/Shionogi IP: **`US10093686`** (filed `2017-08-18`, granted `2018-10-09`, base expiry **`2037-08-18`**); Jordan's Syndrome Ph2 active (`NCT06717438`).

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| Target Novelty | Zero 15-PGDH hits in PubMed/EuropePMC/ChEMBL | **LOW** | `CHEMBL1293255` |
| Free Exposure | Prior `141 nM` = `30 mg/kg` mouse; human `Cavg,u ~1.0–2.5 nM` (**20–140× lower**) | **CRITICAL** | `PMID:31013090`, `Prot_000` |
| 15-PGDH SAR | No `IC50`; misses `SER138`/`TYR151`/`LYS155`/`PHE185`/`TYR217`; `aLogP 5.64` | **HIGH** | `8CVN`/`8CWL`/`P15428` |
| PDE4D/cAMP Conflict | `7.4–7.8 nM` PDE4D confounds; `PGE2–EP2/EP4–cAMP` synergy, CRC/anorexia | **HIGH** | `CHEMBL4396869` |
| Hepatic / DDI | Acyl-glucuronide; biliary conjugate; dog vacuolation; elderly `20%` ALT/AST; statin DDI | **HIGH** | `NCT02840279`, `NCT07011992` |
| Cardiac / hERG | hERG activation (`+12%/+33%`); dog `~30 ms` QTc/`+10 bpm` HR (`100 mg/kg`) | **MOD–HIGH** | `Prot_000`/`002`, `CHEMBL240` |
| GI / Nonlinear PK | MTD `100 mg`; AD Ph2 nausea `5.0–5.9%` vs `0%`; `3–5×` BID accumulation | **MODERATE** | `NCT02648672`, `NCT03817684` |
| Clinical / FTO | Ph3 FXS & Ph2 AD missed primaries; Shionogi IP to `~2037` | **MOD–HIGH** | May 2026; `US10093686` |

## 6. De-Risking Plan & Mitigation

1. **Gatekeeper Assay:** Human 15-PGDH (`P15428`, `NAD+`/`PGE2`, ±`4%` HSA) `IC50` vs. `SW033291` (`~2 nM`). **Go:** `IC50 ≤ 2.5 nM` + X-ray/SPR catalytic-site binding. **No-Go:** `IC50 > 20 nM`.
2. **Counter-Screens:** `PDE4D7-S129D` ratio, human hepatocyte **acyl-glucuronide GSH/KCN trapping**, **`BCRP`/`OATP1B1`/`1B3` `IC50`**, and `CYP3A4` TDI.
3. **Mitigation (if Go):** Avoid chronic systemic elderly dosing; pivot to **pulsed (`≤14–28 d`) or local/topical/IM depot** repair regimens to limit GI/CNS PDE4D exposure, first-pass biliary load, and CRC risk.