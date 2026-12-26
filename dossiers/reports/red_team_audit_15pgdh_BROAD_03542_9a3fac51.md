<!-- task_key=red_team_audit:15pgdh_BROAD_03542 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Pranlukast (`15pgdh_BROAD_03542`) vs. Human 15-PGDH

**Verdict:** `DOWNGRADE_RISK` (Prior: `UNCERTAIN_NEEDS_DATA`) | **Regimen:** **REJECTED** for chronic daily systemic 15-PGDH repurposing; conditional `INTERMITTENT_PULSE_ONLY` / local probe only if cell-free `IC50 <20 nM` separates from `mPGES-1`/`CysLT1R`/`SLCO2A1`.  
**IDs:** Pranlukast (ONO-1078, SB-205312, RS-411, Onon®, Azlaire®) | `CHEMBL21333` (hydrate `CHEMBL3810125`, tautomer `CHEMBL11350`) | `CID:4887` (`DB01411`, `KEGG:D08408`/`D02732`, `ATC:R03DC02`, `PDB-CCD:KNT`) | `CAS 103177-37-3` (anhydrous) / `150821-03-7` (hemihydrate) | InChIKey `NBQKINXMPLXUET-UHFFFAOYSA-N` | Target: `HPGD` (`UniProt:P15428`, 266 aa, `CHEMBL1293255`). Task SMILES (`c3nn[nH]n3`) is the `2H`-tetrazole tautomer matching `CHEMBL11350`.

## 1. Critique of Prior Verdict & Reasoning
- **Worse than stated (supports `DOWNGRADE_RISK`):**
  1. **Physiological temperature widens gap:** Vina `-9.954 kcal/mol` gives `Kd = 50.54 nM` (`298.15 K`) but **`96.82 nM` at `310.15 K` (37 °C)** — **23.9–35.9×** above `Cmax,u` (`2.7–4.0 nM`) and **88.9–133.4×** above `Css,u` (`0.73–1.09 nM`).
  2. **Omitted hepatic & off-target liabilities:** `CHEMBL3137667` (`PMID:15646539`) lists **2.1% moderate clinical-trial liver toxicity** (ALT/AST ≥6×ULN). Uncited off-targets (`0.8–15 µM`) include `P2Y1`/`P2Y6` (`IC50 <1 µM`), `DRD1` (`2.88 µM`), `DRD3` (`4.45 µM`), `OPRM1` (`4.64 µM`), `NET` (`7.06 µM`), `DAT` (`8.24 µM`), folate transporters `SLC19A1`/`SLC46A1` (`PMID:42716456`, 2026), and `CysLT2R` (`3.62 µM`), which *induces* tumor-suppressor 15-PGDH (`PMID:28402256`).
  3. **Omitted NPE/EGPA & access friction:** Adult NPE `OR 1.25` (`PMID:39299666`), adult LTRA meta-analysis `RR 1.30` (`PMID:42147306`), and EGPA disproportionality (`PMID:41801966`). **Not FDA/EMA-approved; Rx-only**, not OTC.
- **Overstated in `prior_reason`:**
  1. **`SLCO2A1`/`OATP2A1` unverified:** `CHEMBL2073703` has **0** pranlukast records; `PMID:28479361` screened an *FDA-approved* 636-drug library (pranlukast is non-FDA; lead hit `suramin`, `IC50 0.17 µM`). Treat as an open counter-screen (`PMID:38783936`).
  2. **BSEP-only DILI nuanced:** `Morgan` (`PMID:23956101`) links dual `Css/BSEP ≥0.1` + `Css/MRP ≥0.1` to ~100% human liver injury association, yet `Chan & Benet` (`PMID:29272540`) questioned standalone BSEP prediction. In WHO VigiAccess (`PMID:42745939`), **zafirlukast** (`ROR 5.87`), not pranlukast, drives hepatobiliary reporting; a PBC pilot (`n=12`) even improved ALP/γ-GTP (`PMID:9840083`).
  3. **Lower NPE signal than montelukast:** VigiAccess (`PMID:42745939`, 2,109 vs 33,615 ICSRs) shows pranlukast NPE `ROR 0.03–1.82` vs montelukast `1.22–19.41` (nightmares `45.89`, suicidal ideation `19.41`).

## 2. Novelty, SAR & Structural Feasibility
- **Novelty:** `CHEMBL1293255` has **0/783** `IC50` rows for pranlukast (`CHEMBL21333`/`3810125`/`11350`/`1085767`), montelukast (`CHEMBL502`), or zafirlukast (`CHEMBL606`). EuropePMC yields 7 broad co-mentions, 0 experimental inhibition hits (XML checks confirm incidental review mentions in `PMC7910446`, `PMC11278689`, `PMC11206623`).
- **Structure vs Benchmarks:** 15-PGDH (`PDB:2GDZ`, 1.65 Å) relies on catalytic **Ser138/Tyr151/Lys155** (`PMID:42654074`) and an induced-fit **F185/Y217 lid** (`PMID:36774348`; Cryo-EM `PDB:8CVN` 2.4 Å w/ `SW209415`, `8CWL` 2.9 Å w/ `SW222746`; NADH `8FD8` 3.3 Å). `SW033291` (`CHEMBL4061483`) achieves **`IC50 1.23–2.53 nM`, `Ki 0.1 nM`** (`PMID:26068857`, `33303683`); `(+)-SW209415` is 10,000× more soluble (`PMID:29472361`). Pranlukast (`MW 481.51`, `ALogP 4.63`, `TPSA 123.0 Å²`, `HBA 7`, `HBD 2`, `5 Ar`, `RTB 9`, `QED 0.29`, `Ro5=0`) is a lipophilic chromone-tetrazole evolved for CysLT1R TM4/TM5 (`PDB:6RZ4`, 2.7 Å, `PMID:31633023`; vs zafirlukast `6RZ5`, 2.53 Å). **MD pending**; rigid docking cannot predict lid capture.
- **Pathway Conflict:** 15-PGDH inhibition elevates PGE2 for aged muscle (`PMID:33303683`) and OA cartilage (`PMID:41308124`, 2026), but **LTC4/CysLT2R upregulates tumor-suppressor 15-PGDH** in colon cancer cells (`PMID:28402256`).

## 3. Clinical PK, Oral %F & Free-Concentration Math
Approved dose: **225 mg BID (450 mg/d)** hemihydrate (Onon®; `PMID:12699401`, `14650364`, `17396618`); **Prakanon®** matches efficacy at **150 mg/d** (`PMID:27499820`).

| Parameter | Value | Citation / Status |
| :--- | :--- | :--- |
| Solubility (37 °C) | **0.8–1.03 µg/mL** (hemihydrate, polymorphs I–III) | `PMID:21419200`, `26307829`, `25562844` |
| Absorption / food | **SL-E**; FeSSIF/FaSSIF **9.1×**, clinical **fed/fasted AUC 1.3** | `PMID:41087674` (2025), `20307655` |
| Clinical PK profile | `Tmax 2–6 h`, secondary peaks, sub-proportional >450 mg; repeat AUC ≤1.6×; **evening trough ≤14× morning** | `PMID:9010703`, `9296325` |
| `Css` / `AUC` (300 mg QD) | **`Css = 0.363 µM` (174.8 ng/mL)**; **`AUC = 4,192.03 ng·h/mL`** | `CHEMBL4029217`, `4029216`, `PMID:23956101` |
| PPB / `fu` / `%F` | `99.7–99.8%` (`fu 0.002–0.003`, prior curation; implied `Cmax,tot ≈433–963 ng/mL`, `0.90–2.00 µM`); `%F` not in open abstracts (low, solubility-limited) | Prior curation; confirm experimentally |
| CYP metabolism & DDI | CYP3A4 minor (<50% ketoconazole inh.); clarithromycin + 225 mg: **AUC GMR 1.06 (0.91–1.24)**, Cmax 1.17. Reversible **`CYP2C9 Ki 3.82 µM`**, `CYP3A4 4.1 µM` (`[I]in,max,u/Ki 0.003–0.004`) | `PMID:19336906`, `19122337`, `15370959` |
| CNS penetration | Oral mouse brain entry (0.4–0.8 mg/kg, LC-MS/MS); human CSF cytokines ↓ (`n=50`); `Kp,uu` unknown | `PMID:24229499`, `22571867` |

| Exposure Metric | Free Conc. | `Kd,298 / C` | `Kd,310 / C` | Occupancy `RO` (298 / 310 K) |
| :--- | :---: | :---: | :---: | :---: |
| `Cmax,u` (`fu=0.002`) | **2.70 nM** | **18.7×** | **35.9×** | **5.1% / 2.7%** |
| `Cmax,u` (`fu=0.003`) | **4.05 nM** | **12.5×** | **23.9×** | **7.4% / 4.0%** |
| `Css,u` (`300 mg QD, fu=0.002`) | **0.73 nM** | **69.6×** | **133.4×** | **1.4% / 0.7%** |
| `Css,u` (`300 mg QD, fu=0.003`) | **1.09 nM** | **46.4×** | **88.9×** | **2.1% / 1.1%** |

**Escalation Wall:** Achieving `Cmax,u = 50–100 nM` (`RO ≈50%`) requires **`Cmax,tot = 17–50 µM` (`8.0–24 µg/mL`)** — **12–37×** `~1.35 µM` peak (**46–138×** `Css`), saturating multiple toxic/confounding targets below.

## 4. Polypharmacology & Counter-Screen Table

| Target | Potency | `Cmax,u`/Pot | `Css,tot`/Pot | Consequence (`ID`/PMID) |
| :--- | :---: | :---: | :---: | :--- |
| `CysLT1R` (`CHEMBL1798`) | `IC50 0.8–4.4 nM` | **0.61–5.0×** | 82.5–454× | Primary lock; ~100% blocked (`PDB:6RZ4`) |
| `15-PGDH` (Vina) | `Kd 50.5/96.8 nM` | 0.028–0.079× | 3.75–7.18× | Unvalidated (`CHEMBL1293255`) |
| `P2Y1`/`P2Y6`; UDP | `<1 µM`; `1.6 µM` | 0.002–0.004× | 0.23–0.36× | Purinergic Ca²⁺ block (`PMID:16280122`) |
| `MRP4` (`CHEMBL1743128`) | `IC50 2.70 µM` | 0.001–0.0015× | **0.134** | Bile-acid DILI flag (`PMID:23956101`) |
| `BSEP` (`CHEMBL6020`) | `IC50 2.97 µM` | 0.0009–0.0013× | **0.122** | Bile-acid DILI flag (`PMID:23956101`) |
| `mPGES-1` (free/cell) | `2–4` / `~20 µM` | ≤0.0013× | 0.018–0.121× | **Opposes 15-PGDH:** ↓PGE2 (`PMID:23684692`) |
| `CysLT2R` (`CHEMBL4330`) | `IC50 3.62 µM` | ≤0.0011× | 0.100 | ↓15-PGDH mRNA (`PMID:28402256`) |
| `CYP2C9` / `CYP3A4` | `Ki 3.82 / 4.1 µM` | ≤0.001× | 0.089–0.095× | Warfarin/phenytoin DDI if escalated (`PMID:15370959`) |
| `GPR17` (`CHEMBL1075162`) | `Ki 4.06 µM` | ≤0.001× | 0.089× | CNS/OA signaling (`PMID:32805694`) |
| `DRD1`/`DRD3`/`OPRM1` | `2.88/4.45/4.64 µM` | ≤0.0014× | 0.078–0.126× | Safety panel (`CHEMBL5291721`, `PMID:37468498`) |
| `PGR`/`NET`/`DAT`/`sEH`/`FXR` | `6.23–15 µM` | <0.0007× | 0.024–0.058× | Broad panel (`CHEMBL2047`, `PMID:30949053`) |
| `SLC19A1`/`SLC46A1` | `2.34–45.4 µM` (LTRAs) | <0.002× | <0.16× | Folate/MTX DDI (`PMID:42716456`, 2026) |
| `LRRC8`/`TMEM175`/`SHMT2`/`MRP2` | ~50% / weak / 65.5% / **`>133 µM`** | — | MRP2: 0.003× | Channels/enzymes (`PMID:31390227`, `41053296`, `41670588`; `CHEMBL4418497`, `5748`) |

`hERG`/`KCNH2`: **0** ChEMBL `CHEMBL240` records and no QT flags (untested data gap). Other hits: GALNS (`PMID:31188588`), MtArgJ (`29483133`, `38756781`), CD49f/α6β1 (`32494122`, `42697433`), PD-L1 (`39411933`).

## 5. Safety, Delivery, Access & FTO
- **Safety:** GI events dominate VigiAccess (**29.7%**, n=809/2,724; `PMID:42745939`); KAERS (`PMID:35278057`, n=1,146) notes GI/insomnia in women 19–64 & elderly. Moderate trial ALT/AST ≥6×ULN: **2.1%** (`PMID:15646539`). Adult NPE `OR 1.25` (`PMID:39299666`) / LTRA `RR 1.30` (`PMID:42147306`). EGPA confirmed across FAERS/JADER/CVAR (`PMID:41801966`, median 233 d; steroid-naive `14677037`; myocarditis `11514498`). Pregnancy 1st-trimester (`n=106`): `aOR 0.78` (`PMID:35538631`). *Upside confounder:* JP cohort LTRA dementia `aHR 0.42` (`PMID:34697161`).
- **Delivery:** Rat/formulation AUC gains vs raw crystal: **PPC** 156× solub. / **28.6× AUC** (`PMID:26307829`), **nanosuspensions** **3.5–4.38×** (`22300415`, `24631786`), **SMEDDS 3×** (`23326192`), **microparticles 2.5×** (`26150699`), **gelatin 3×** (`17689212`), **Naringin-G/Hsp-G 2.2×** (`31271814`, `21419200`), **pulmonary PLH-MAN 85–100×** AUC/dose (`17655963`). Oral boosters *cannot* fix `fu 0.002–0.003` or `BSEP`/`mPGES-1` selectivity; only **local/intra-articular delivery** (`PMID:41308124`) bypasses systemic caps.
- **Access & Trials:** Cheap lab reagent (`CAS 103177-37-3`/`150821-03-7`); **Rx-only** in JP/KR/Asia (`Onon®`, `Azlaire®`, `Prakanon®`), **non-FDA/EMA/OTC**. ClinicalTrials.gov: 5 studies (`NCT00127647` Ph3 n=1,375; `NCT00410735` Ph3 n=495; `NCT01539304` Ph3 n=245; `NCT03826485` Ph1 est. n=48 UNKNOWN; `NCT07231861` Ph1 BE n=62, Jan 2026); **0** aging/15-PGDH trials.
- **FTO:** 59 formulation/process patents (`WO2007064084`, `WO2007024123`, `CN101560208`); **0** link pranlukast to 15-PGDH. Adjacent **L'Oréal tetrazole 15-PGDH patents** (`FR2838641`, `FR2846230`, `WO2004073594`, `EP1594438`, `US2006034786`, `US7705041`, `US2011014250`) cover cosmetic hair/pigmentation — check Markush scope for analogs.

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| Target Validation | 0/783 ChEMBL `HPGD` hits; MD pending; `QED 0.29` | **HIGH** | `CHEMBL1293255`, `PDB:8CVN` |
| Free Exposure | `Cmax,u 2.7–4.0 nM` is **12.5–35.9×** < `Kd`; `Css,u` **46–133×** < `Kd` | **CRITICAL** | Vina `-9.954`; `CHEMBL4029217` |
| PD Confounders | `mPGES-1 2–4 µM` (↓PGE2); `CysLT2R 3.62 µM` (↓15-PGDH) | **HIGH** | `PMID:23684692`, `28402256` |
| `SLCO2A1` Gap | Unverified (0 ChEMBL; absent from FDA 636 screen) | **MODERATE** | `CHEMBL2073703`, `PMID:28479361` |
| Primary Lock | `CysLT1R IC50 0.8–4.4 nM` fully saturated clinically | **HIGH** | `CHEMBL1798`, `PDB:6RZ4` |
| DILI / Efflux | `Css/BSEP 0.122`, `Css/MRP4 0.134`, ALT ≥6×ULN **2.1%** (nuanced) | **HIGH** | `PMID:23956101`, `15646539`, `29272540` |
| Off-Targets | `P2Y1/6 <1`, `DRD1 2.88`, `CYP2C9 3.82`, `OPRM1 4.64`, `SLC19A1/46A1` | **HIGH** | `PMID:16280122`, `37468498`, `42716456` |
| NPE / EGPA / hERG | Adult NPE `OR 1.25`/`RR 1.30`; EGPA; `hERG` untested | **MODERATE** | `PMID:39299666`, `42147306`, `41801966` |
| Solubility / Access | `0.8–1.03 µg/mL` (SL-E); Rx-only outside FDA/EMA | **MODERATE** | `PMID:21419200`, `41087674` |
| IP / FTO | No pranlukast-HPGD patent; L'Oréal tetrazole family | **LOW–MOD** | `FR2846230`, `US7705041` |

## 7. Experimental Go / No-Go Gate
Hold all cell/in vivo sarcopenia work. Run: **(1)** cell-free human 15-PGDH (`P15428`) `IC50` ± NAD+/PGE2 + `0.01% Triton X-100` (anti-aggregation; benchmark `SW033291` `1.23–2.53 nM`) — **kill if `IC50 >20 nM`** for systemic use; **(2)** if `≤1 µM`, counter-screen `mPGES-1`, `SLCO2A1`, `CysLT1/2R`, `P2Y1/6`, `SHMT2`, `hERG`, and human PPB (`fu`); **(3)** restrict future pursuit to local/intra-articular depot delivery (`PMID:41308124`) or polar `F185/Y217`-engaging scaffold analogs.