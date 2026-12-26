<!-- task_key=red_team_audit:nlrp3_BROAD_01743 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Ezetimibe (`BROAD_01743`) vs. NLRP3 (`nlrp3`)

**Task:** `red_team_audit:nlrp3_BROAD_01743` | **Prior:** `UNCERTAIN_NEEDS_DATA` | **Verdict:** **`DOWNGRADE_RISK`** | **Regimen:** `CHRONIC_DAILY_CANDIDATE` (approved 10 mg QD Rx; *not* viable for oral direct NLRP3 blockade)

## 1. Executive Verdict & Challenge to Prior Triage

The prior triage noted safety and missing binding data, yet **`UNCERTAIN_NEEDS_DATA` is overly permissive**. Multi-source verification (`NDA021445`, `CHEMBL1138`, EuropePMC/PubMed, PDB `7ALV`, ClinicalTrials.gov, FAERS) exposes four barriers downgrading **oral parent ezetimibe** as a direct NLRP3 inhibitor:

1. **Free-drug PK deficit (`62–621×`):** At 10 mg QD, parent `Cmax,u` is `≤0.83–1.34 nM` (SD fasted, FDA `fu<0.10`) or `≤2.29–3.71 nM` (SS `~2×` + high-fat `+38%`) vs `Kd=230.3 nM` (`310.15 K`, `ΔG=-9.42 kcal/mol`), capping occupancy at **`≤0.16–1.58%`**.
2. **UGT clearance & metabolite mismatch:** `>80%` (`80–90%` plasma) undergoes UGT1A1/1A3/2B15 conjugation (`PMID:14977865`) to phenolic `SCH 60663` (`MW 585.55`). Active on apical **NPC1L1** (`Kd 220 nM`, `PMID:15928087`), the polar anion impairs **cytosolic NLRP3** entry and undergoes `OATP1B1` hepatic sequestration (`PMID:18551036`).
3. **No direct data & upstream confounding:** `0/1,387` human NLRP3 ChEMBL records (`CHEMBL1741208`) contain ezetimibe. All NLRP3 papers invoke **AMPK/TFEB/autophagy**, **AMPK/Nrf2/TXNIP**, **AMPK/SIRT1**, or **cholesterol-crystal removal**, at **`20–50 µM`** *in vitro* (`PMID:28933629`) or **`10 mg/kg`/intranasal** *in vivo* (`PMID:31998437`, `PMID:38145344`, `PMID:42692163`).
4. **Null human IL-1β & failed NASH RCT:** Statin+ezetimibe meta-analysis showed **no IL-1β gain** (`PMID:36417822`, `WMD -0.4 pg/mL, P=0.3`), and `MOZART` failed (`PMID:25482832`, `P=0.4`).

Deprioritize oral ezetimibe as a direct NLRP3 hit; residual value is a low-cost **scaffold falsification check** (SPR/DSF + `4-OH`-blocked analogs).

## 2. Compound & Target Verification

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **IDs & Access** | `CHEMBL1138` · CID `150311` · CAS `163222-33-1` · `DB00973` · `CHEBI:49040` · `Zetia` (`SCH 58235`) | ChEMBL, Wikidata `Q417997`, NCI Cactus, `NDA021445` |
| **SMILES** | `O=C1[C@H](CC[C@H](O)c2ccc(F)cc2)[C@@H](c2ccc(O)cc2)N1c1ccc(F)cc1` | Verified exact match, `CHEMBL1138` |
| **Properties** | `C24H21F2NO3` · MW `409.43` · ALogP `4.89` · TPSA `60.77 Å²` · HBD/HBA `2/3` · QED `0.57` · Ro5 `0` | ChEMBL (`CHEMBL1138`) |
| **Approved Target** | NPC1L1 (`CHEMBL2027`/`CHEMBL5161`); rat `Ki 200 nM`, `SCH 60663` human `Kd 220 nM` (rat `540`, mouse `12,000`) | `CHEMBL1141587`, `PMID:15928087` |
| **Aging Target** | Human NLRP3 (`Q96P20`, `CHEMBL1741208`); PDB `7ALV` (`2.835 Å`, `RM5` + `ADP`, `PMID:34687713`) | UniProt, RCSB PDB, ChEMBL |
| **Reference Ligands** | `MCC950` 2,4-furan sulfonylurea `CHEMBL5399888` (THP-1 `IC50 8.1 nM`); `CHEMBL6151225` (SPR `Kd 22.9 nM`) | ChEMBL |
| **Docking → `Kd`** | `-9.42 kcal/mol` → `124.5 nM` (298 K) · `137.3 nM` (300 K) · **`230.3 nM` (310.15 K)** | `exp(ΔG/RT)` |
| **Scaffold Novelty** | Diaryl β-lactam; 9/10 `7ALV` residues, `Tanimoto 0.16` vs `RM5`/MCC950 | Prior brief (RDKit N/A locally) |

*ChEMBL Audit:* `0` links between `CHEMBL1138` and `CHEMBL1741208` (hNLRP3), `CHEMBL3779755` (mNLRP3), `CHEMBL4630757` (mNlrp3/Pycard), or `CHEMBL5482982` (mNLRP3-NEK7). RAW264.7 cholesterol-MβCD TNFα fell only `30.9%` at `30 µM` (`CHEMBL4219107`).

## 3. Novelty & Mechanistic Confounding Audit

EuropePMC `TITLE_ABS` returned `8` hits for `ezetimibe AND NLRP3` and `0` direct biophysical binding studies (SPR/ITC/CETSA/DSF/ATPase).

| Study | Model / Dose | Reported Mechanism | Audit Finding |
| :--- | :--- | :--- | :--- |
| `PMID:28933629` (*Autophagy*, 2017) | Macrophages (`20–50 µM`); MCD mice (`10 mg/kg`, 4 wk) | AMPK→TFEB autophagy; ↓NLRP3–IL-1β via EVs | **Indirect** (lost in `Atg7`-KO); `20–50 µM` = `5,400–60,000× Cmax,u` |
| `PMID:31998437` (*OMCL*, 2020) | Rat MCAO (**intranasal**, 1 h post) | ↑AMPK/Nrf2/HO-1; ↓TXNIP/NLRP3/IL-1β | **Indirect** (dorsomorphin/Nrf2-siRNA reversed); bypasses gut/BBB |
| `PMID:38145344` (*FASEB J*, 2024) | Rat cisplatin AKI (`10 mg/kg p.o.`, 14 d) | AMPK/Nrf2/HO-1; ↓TXNIP/NLRP3/IL-18/IL-1β | **Indirect** (dorsomorphin abolished); ~10× human dose |
| `PMID:42692163` (*Neuropharm*, 2026) | Rat 3-NP striatum (`10 mg/kg p.o.`) ± simva | ↑AMPK/SIRT1; ↓NF-κB/NLRP3 | **Indirect**; no binding proof, supratherapeutic dose |
| `PMID:25520429` (*JLR*, 2015) | *foz/foz* NASH mice (`5 mg/kg/d`, 8 wk) | Dissolves cholesterol crystals; disperses NLRP3⁺ KCs | **Upstream NPC1L1** (substrate removal) |
| `PMID:29852178` (*Exp Neurol*, 2018) | Rat MCAO (**intranasal**) | Neuronal NPC1L1; AMPK/ULK1/autophagy | Intranasal bypass; no direct NLRP3 proof |
| `PMID:36417822` (*Int Immunoph*, 2022) | Meta-analysis, 12 RCTs, statin+eze vs statin | **IL-1β null:** `WMD -0.4 pg/mL` (`P=0.3, n=292`); IL-6 `-1.4` (`P<0.007`) | **No human IL-1β gain**; TNFα/MCP-1 also null |
| `PMID:34566523` (*J Interv Card*, 2021) | ACS-PCI RCT (`n=171`, 7 d) | Rosuvastatin+eze ↓IL-1β (`37.4 vs 49.0 pg/mL, P=0.01`) | Short single-center acute study; lipid/plaque confounded |
| `PMID:25482832` (*Hepatology*, 2015) | `MOZART` NASH RCT (`n=50`, 10 mg QD, 24 wk) | MRI-PDFF `-1.3%` (`P=0.4`); null histology/ALT/stiffness | Fails human NASH translation at 10 mg QD |
| `PMID:17512355` (*JACC*, 2007) | 23 lipid RCTs (57 arms) | `89–98%` CRP drop tracks LDL-C (`r=0.80, P<0.001`) | Explains `IMPROVE-IT` hs-CRP (`PMID:26330412`) |
| `PMID:32559626` (*Biomed Pharm*, 2020) | Pleiotropy review | Insufficient non-cholesterol evidence | Matches lack of direct targets |

*ClinicalTrials.gov:* `0` trials targeting `NLRP3`/`inflammasome` (context trials: `NCT00202878`, `NCT01420328`, `NCT03434613`, `NCT06649240`, `NCT00653796`, `NCT00092586`, `NCT02584504`, `NCT01644188`, `NCT01047683`).

## 4. Clinical PK, Free-Drug Math & Delivery

Per FDA `NDA021445` (10 mg QD): absolute `%F` is **undeterminable** (insoluble BCS II, `PMID:39989184`). `[14C]` mass balance (`20 mg`, `PMID:11901097`): `78%` feces (`69%` parent), `11%` urine (`9%` glucuronide). Intestinal/hepatic **UGT1A1** (`Km 64 µM`, `Vmax 710 pmol/min/mg`), **UGT1A3** (`Km 42 µM`, `Vmax 480`), and **UGT2B15** form `SCH 60663` (`>80%`; `80–90%` plasma total; `PMID:14977865`); **UGT2B7** (`Km 21 µM`, `Vmax 50`) forms trace benzylic `SCH 488128`. Enterohepatic recycling gives `t1/2 ≈ 22 h` (`R_acc = 1.88`, clinically `~2×`). Efflux by `ABCB1` (P-gp), `ABCC2` (MRP2), `ABCC3`, `ABCG2` (BCRP) (`PMID:16513445`, `PMID:19443695`) and high PPB (`>90%` FDA label; `99.5–99.7%` parent / `88–92%` glucuronide widely cited across `85–89` EuropePMC records) predict **poor CNS/BBB exposure** (no human CSF data). AUC rises `1.5×` in severe renal failure, `1.7×` in Child-Pugh A, **`3–4×` total / `5–6×` parent in Child-Pugh B/C (avoid)**, and **`3.4×` AUC / `3.9×` Cmax with cyclosporine** (`PMID:16490809`; up to `12×` with renal failure). Linear `5–20 mg`; `50 mg` multiple-dose tolerated (`PMID:16490809`).

| Species / Scenario (`MW 409.43` / `585.55`) | Total `Cmax` (nM) | `fu` | `Cmax,u` (nM) | `Kd/Cmax,u` (`230 nM`) | Occ. `C/(C+Kd)` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Parent, 10 mg SD fasted (`3.4–5.5 ng/mL`) | `8.30–13.43` | `0.10` (FDA max) | `0.83–1.34` | `171–277×` | `0.36–0.58%` |
| Parent, 10 mg SS (`2×`) + high-fat (`+38%`) | `22.92–37.08` | `0.10` (FDA max) | `2.29–3.71` | **`62.1–100.5×`** | **`0.99–1.58%`** |
| Parent, 10 mg SS + high-fat (stricter PPB) | `22.92–37.08` | `0.01` | `0.23–0.37` | `621–1,005×` | `0.10–0.16%` |
| Parent, *8× formulation boost* (`PMID:41017804`) | `183–297` | `0.10` | `18.3–29.7` | `7.8–12.6×` | `7.4–11.4%` |
| `SCH 60663` glucuronide, 10 mg SD (`45–71 ng/mL`) | `76.9–121.3` | `0.10` | `7.69–12.13` | N/A (anionic/bulky) | Poor cytosolic entry |

**Delivery Limit:** SLNs (`PMID:39989184`), nanocrystals, and S-SNEDDS boost relative `%F` **`1.2–8×`** (`PMID:41017804`) but **cannot stop UGT1A1/1A3/2B15 clearance**. Reaching `Cmax,u ≈ 230 nM` requires either sub-10 nM true potency, intranasal/sublingual bypass (`PMID:31998437`), local enterocyte targeting, or UGT-blocked `4-OH` bioisostere/prodrug analogs.

## 5. Safety, Off-Targets & Access / FTO

- **Safety:** **`CHRONIC_DAILY_CANDIDATE`** (10 mg QD Rx). `IMPROVE-IT` (`n=18,144`, 6 yr, `PMID:26039521`, `NCT00202878`) and `SHARP` (`n=9,270`, `PMID:21663949`) showed control-equivalent muscle, hepatic, gallbladder, and cancer safety. No boxed warning; genotoxicity/2-yr carcinogenicity negative (`NDA021445`).
- **hERG/QT:** `KCNH2 AC50=16,000 nM` (`CHEMBL240`, `CHEMBL5291721`) — **`~4,315×` margin** vs SS+HF `Cmax,u` (`3.71 nM`). FAERS (`92,283` reports): `131` QT-prolonged, `20` TdP (polypharmacy-confounded).
- **DILI/Muscle/Biliary:** Label `5.2` (ALT/AST `≥3× ULN`: `1.3%` w/ statin vs `0.4%` statin alone) & `5.3` (myopathy/rhabdomyolysis; monotherapy rechallenge `PMID:16485049`). Raw FAERS: `1,608` rhabdomyolysis, `481` myopathy, `735` ALT↑, `672` pancreatitis, `332` cholelithiasis, `310` DILI, `229` hepatitis, `122` hepatotoxicity (non-disproportionality; LiverTox `NBK548095`).
- **Off-Targets:** **`FXR` `94.0%` antagonism at `10 µM`** (cholestasis/gallstone risk if supraphysiologic hepatic exposure); **`OATP1B1`** (`SCH 60663 IC50 140–260 nM`, `PMID:18551036`; parent `51–56%`, `10–20 µM`); weak hits: `CHRM1 4.55`, `NPSR1 5.01`, `ADORA3 6.34`, `PTGS1 6.72`, `TBXA2R 7.68`, `ADRA1A 9.94 µM` (`RORγ 7.08 µM` VP16-flagged; `Prelamin-A/C` qHTS `5.6 nM` `CHEMBL1293235` unvalidated).
- **Access/FTO:** **Rx-only** (not OTC); cheap generic (`18` FDA apps: `NDA021445`, `ANDA204331`, `ANDA078560`, `ANDA210673`, `NDA211617`); CAS `163222-33-1` widely sold. EuropePMC `SRC:PAT` = `0` hits (`ezetimibe AND NLRP3`); formal WIPO/USPTO/Espacenet FTO search required.

## 6. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Free-Drug PK Gap** | `Cmax,u ≤0.83–3.71 nM` vs `230.3 nM` pred. `Kd` (`62–621×`, `≤1.6%` occ.) | **HIGH (Blocker)** | `NDA021445`; `exp(ΔG/RT)` |
| **UGT / Metabolite** | `>80%` → `SCH 60663` (`MW 585.55`, polar anion; poor cytosolic access) | **HIGH (Blocker)** | `PMID:14977865`; `PMID:18551036` |
| **Direct Target Proof** | `0/1,387` hNLRP3 records; all 5 papers indirect/AMPK/NPC1L1 | **HIGH** | `CHEMBL1741208`; `PMID:28933629` |
| **Clinical Translation** | Null IL-1β meta-analysis (`P=0.3`); failed `MOZART` NASH RCT (`P=0.4`) | **HIGH** | `PMID:36417822`; `PMID:25482832` |
| **BBB / CNS Entry** | P-gp/MRP2/BCRP efflux + high PPB; stroke required intranasal | **MED–HIGH** | `PMID:16513445`; `PMID:31998437` |
| **Formulation Ceiling** | `1.2–8×` `%F` lift cannot bypass gut/liver UGT glucuronidation | **MEDIUM** | `PMID:41017804`; `PMID:39989184` |
| **Off-Targets / Liver** | `FXR 94%` (`10 µM`); `OATP1B1` (`140–260 nM`); Child-Pugh B/C `5–6×` | **MEDIUM** | ChEMBL; `PMID:18551036`; FDA `8.7` |
| **hERG / Long-Term** | `KCNH2 AC50 16 µM` (`~4,315×` margin); `IMPROVE-IT`/`SHARP` clean | **LOW** | `CHEMBL5291721`; `PMID:26039521` |
| **Access / FTO** | Cheap Rx generic (18 FDA apps), not OTC; full patent scan needed | **LOW** | Drugs@FDA; CAS `163222-33-1` |

## 7. Minimal Falsification Gate (Scaffold Only)

1. **Direct biophysical kill gate:** SPR/DSF on human NLRP3 NACHT ± ADP (`MCC950` `CHEMBL5399888` control) + ATPase assay for ezetimibe and `SCH 60663` (0.01–100 µM). *Kill oral repurposing if `Kd > 50 nM`.*
2. **Confounder-free counter-screen:** LPS+nigericin IL-1β/pyroptosis in WT vs **`AMPK`-KO / `ATG7`-KO** THP-1/BMDMs (+ `NPC1L1`-null) to separate direct NLRP3 inhibition from `PMID:28933629` autophagy.
3. **Med-chem pivot (only if `Kd < 200 nM`):** Block the `4-OH` glucuronidation handle (`4-OMe`, `4-F`, or ester prodrug) and counter-screen `ABCB1` efflux and `FXR` antagonism.