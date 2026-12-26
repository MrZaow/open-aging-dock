<!-- task_key=red_team_audit:nnmt_BROAD_04180 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Sumanirole (`BROAD_04180`) vs. Human NNMT (`CHEMBL2346486`)

**Verdict:** `NEEDS_COUNTER_SCREEN` *(Scaffold check warranted; **direct human repurposing for aging: NO-GO**)*  
**Target:** Nicotinamide *N*-methyltransferase (`NNMT`, UniProt `P40261`, 264 aa, `CHEMBL2346486`)  
**Ligand:** Sumanirole (`CHEMBL419792`, maleate `CHEMBL5071215`, DrugBank `DB06477`, CAS `179386-43-7`/`179386-44-8`, `PNU-95666E`)  
**SMILES:** `CN[C@@H]1Cc2cccc3[nH]c(=O)n(c23)C1` | `C11H13N3O` | MW `203.25` (maleate `319.32`) | QED `0.7077` | `cLogP 0.47` | TPSA `49.82 Å²` | HBD/HBA `2/3` | HA `15` | Ro3: Pass  

## 1. Challenge to `prior_verdict` (`UNCERTAIN_NEEDS_DATA`)

The prior screen missed **three decisive findings** that sharpen both upside and disqualifiers:

1. **Masked Tricyclic Core Isomorphism (`max_tanimoto = 0.15` is misleading):** RCSB inspection shows sumanirole's `5,6-dihydro-4H-imidazo[4,5,1-ij]quinolin-2(1H)-one` **6-6-5 core** directly mirrors human NNMT co-crystal ligands from Ruf *et al.* 2022 (`PMID:36104373`, *Sci Rep*): **`U1W`** (`PDB:7BLE`, 2.81 Å, `C12H15N3`, `C2=NH`, `N1-Et`) and **`U0Z`** (`PDB:7BKG`, 2.33 Å, `C10H10N2S`, thiazolo analog). That explains the stable docking/MD pose (`-8.855 kcal/mol`, `0.968 Å` mean RMSD [vs. `0.979 Å` in `prior_reason`], `-27.43 kcal/mol` interaction) engaging canonical Nam-pocket residues (`TYR204`, `LEU164`, `SER201`, `SER213`, `TYR20`, `ALA198`, `ASP167`).
2. **Hidden Multi-Receptor Off-Targets:** Beyond `D2 Ki = 9.0 nM`, ChEMBL (`CHEMBL419792`, 125 records) exposes potent **`5-HT1A` binding (`Ki = 73.0 nM`, `8.1×` margin; `PMID:9057850`)** and weaker **`D2/D3` selectivity** than early `>200×` claims: agonist-state `D3 Ki = 546–784 nM` (`9.7–32×`) and **Go-BRET `D3 EC50 = 186 nM` vs. `D2 60.1 nM` (`3.1×`; `PMID:27035329`)**.
3. **Bounded Human PK Math:** Absolute `%F` and `fu` are undisclosed, but Phase 2 NONMEM pop-PK (Simulations Plus) gives **`CL/F = 20.1 L/h`** (`t1/2 ≈ 3–5 h`). Exact, `%F`-independent `C_ss,avg = (Dose/τ)/(CL/F)` quantifies human exposure across `0.5–48 mg/day`, proving an **inverted therapeutic window** for direct repurposing.

## 2. Novelty & Clinical/Regulatory Status

- **NNMT Novelty:** `0` PubMed hits; ChEMBL `CHEMBL419792` vs. `CHEMBL2346486` returns `[]`. EuropePMC gave `14` hits (`sumanirole`/`PNU-95666` + `NNMT`/`methyltransferase`), all incidental (`COMT` in `PMID:25101543`, `38352047`).
- **Regulatory:** Unapproved, discontinued (`DB06477`, `drug_warnings = []`). Pfizer halted development in 2004 for lack of clinical differentiation vs. marketed D2 agonists.

| Trial / Ref | Design (`n`) | Dose (`mg/d`) | Outcome |
| :--- | :--- | :---: | :--- |
| `NCT00036218` / `PMID:17318839` (Singer 2007) | Ph3 DB early PD (`614`; `600` CT.gov) | `1–16` | UPDRS II+III `-2.48` vs. ropinirole `-5.20` vs. pbo `+0.38` (`P≤0.006`). **NI failed** (`+2.70`, 90% CI `0.92–4.49`); `51.8%` early withdrawals for lack of efficacy. |
| `PMID:17115380` (Barone 2007) | Ph3 DB adv. PD adj. (`948`) | `1–48` | UPDRS `-7.7` vs. ropinirole `-8.8` vs. pbo (`P<0.0001`). **NI met** (`1.17`, 90% CI `-0.56–2.89`); ~70% completed active arms. |
| `NCT00058838` | Ph3 DB early PD (`854`) | 3 fixed doses | `COMPLETED` (`2004-09`); no posted CT.gov results. |
| `NCT00036205` | Ph3 OL safety, ≤4 yr (`984`) | Flexible | **`TERMINATED`** `2004-12` (`whyStopped: null`, program exit). |
| `PMID:17239657` (Garcia-Borreguero 2007) | Ph2 DB RLS (`270`) | `0.5–4.0` | **Missed IRLS-10 primary** (NS vs. pbo); PSG leg movements improved. |

## 3. Selectivity, Off-Target & Safety Profile

| Target (`ID`) | Assay | Result | Ratio vs. D2 (`9 nM`) | Source |
| :--- | :--- | :--- | :---: | :--- |
| hD2R (`CHEMBL217`) | `[3H]U-86170` / `[3H]7-OH-DPAT` | `Ki = 9.0` / `17.1–80.6 nM` | `1–9×` | `PMID:9057850`, `27035329`, `28300398`, `34699207` |
| hD2R (`CHEMBL217`) | `[3H]N-methylspiperone` (antag.) | `Ki = 16,300 nM` | Agonist-pref. | `PMID:27035329` |
| hD2R (`CHEMBL217`) | cAMP / Go-BRET | `EC50 = 17–75 nM` (`Emax 93–114%`) | Full agonist | `PMID:15980060`, `27035329`, `28300398` |
| **h5-HT1A (`CHEMBL214`)** | Radioligand binding | **`Ki = 73.0 nM`** (`pCh 7.14`) | **`8.1×` (High risk)** | `PMID:9057850` |
| **hD3R (`CHEMBL234`)** | `[3H]7-OH-DPAT` / Go-BRET | `Ki = 546–784 nM`; **`EC50 = 186 nM`** | `61–87×` / **`3.1×` func.** | `PMID:27035329`, `28300398`, `34699207` |
| D1A/D4/5-HT2A/α1/α2/β/GABA-A/mACh/Opioid | 1 µM binding | `<30%` inhib | `>100×` | `PMID:9057850` |
| hERG / Purkinje APD90 | CHO / canine fiber | Partial at `10 µM`; no APD90 shift to `65 µM` | **`>1,100×` (Clean)** | `PMID:14660002` |
| 5-HT2B (`CHEMBL1833`) | ChEMBL query | No `Ki`/`EC50` entry (`[]`); non-ergoline | Gap | ChEMBL |
| EUbOPEN panels | `AGTR1`/`MUTYH`/`HDAC6`/`SAMHD1` | `AGTR1` 64.5%, `MUTYH` 46.8% (1-conc); HDAC6/SAMHD1 neg. | Unconfirmed | `CHEMBL5209801`/`5665443`/`4808148`/`5483193` |

- **Cardiac/DILI:** Markedly cleaner hERG/APD90 than pergolide (`IC50 0.12 µM`), ropinirole (`1.2 µM`), and apomorphine (`2.4 µM`; `PMID:14660002`, *Eur J Pharmacol* pp. 31–37). No DILI alerts. Non-ergoline core reduces valvulopathy risk, though `5-HT2B` needs direct assay confirmation.
- **Chronic Primary-Target & BBB Liability:** High BBB penetration (`TPSA 49.82 Å²`, basic `C5-NHMe`, mouse p.o. hypothermia `ED50 = 0.41 mg/kg`, `PMID:9057850`) drives CNS/systemic D2 agonism (nausea, dizziness, somnolence/sleep attacks, orthostasis, dyskinesia, prolactin suppression [`PMID:15980060`], impulse-control class risk)—unacceptable for healthy/aging chronic NNMT use.

## 4. Quantitative PK & Free-Concentration Occupancy Math

From Phase 2 NONMEM pop-PK: **`CL/F = 20.1 L/h`**, `t1/2 ≈ 3–5 h`, 1-compartment, `CrCL`/sex covariates, low CYP DDI risk. With `%F` and `fu` undisclosed, `C_ss,avg` is exact (`Dose/24 ÷ 20.1`) and `C_ss,u` spans `fu = 0.5–0.8`:

| Dose (`mg/d`) | `AUC₀₋₂₄` (`ng·h/mL`) | `Css,avg` (`ng/mL` / `nM`) | `Css,u` (`fu 0.5/0.8`, `nM`) | D2 (`9 nM`) | D2 (`17.1 nM`) | 5-HT1A (`73 nM`) | D3 (`546 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.5` | `25` | `1.0` / `5.1` | `2.5` / `4.1` | `22–31%` | `13–19%` | `3–5%` | `0.5–0.7%` |
| `4.0` | `199` | `8.3` / `40.8` | `20.4` / `32.6` | **`69–78%`** | `54–66%` | `22–31%` | `4–6%` |
| `16.0` | `796` | `33.2` / `163.2` | `81.6` / `130.5` | **`90–94%`** | `83–88%` | **`53–64%`** | `13–19%` |
| `48.0`* | `2,388` | `99.5` / `489.6` | `244.8` / `391.6` | **`96–98%`** | `94–96%` | **`77–84%`** | `31–42%` |

*\*Secondary ER PK summaries report peak `Cmax` ~`250–300 ng/mL` (`1.2–1.5 µM` total) at 48 mg.*

**Inverted Window (`fu = 0.8`):**  
- `NNMT IC50 = 33 nM` (`LE 0.68`, `LLE 7.01`, `JBSNF-000028`-level): 50% inh. (`~4 mg/d`) → **`78.6%` D2 occ.**; 80% inh. (`Cu 132 nM`) → **`93.6%` D2 + `64.4%` 5-HT1A**.
- `NNMT IC50 = 100 nM` (`LE 0.64`): 50% inh. (`~12.3 mg/d`) → **`91.7%` D2 occ.**; 80% inh. → **`97.8%` D2 + `84.6%` 5-HT1A**.
- `NNMT IC50 = 1.0 µM` (`LE 0.55`, fragment-level): 50% inh. (`~123 mg/d`, `2.6×` max PD) → **`99.1%` D2 occ.**; 80% inh. → **`99.8%` D2 + `98.2%` 5-HT1A + `88.0%` D3**.

Unmodified sumanirole cannot engage peripheral NNMT without saturating central D2/5-HT1A receptors.

## 5. Structural SAR, NNMT Benchmarks & Workarounds

| Compound / PDB | Core (`MW`) | NNMT Potency | SAR / Translation Note |
| :--- | :--- | :--- | :--- |
| Sumanirole (`BROAD_04180`) | 6-6-5 imidazoquinolin-2-one, `C2=O`, `C5-NHMe` (`203.3`) | Untested (`dock -8.855`) | `C5-NHMe` anchors D2; fits `TYR204`/`LEU164`/`SER201`/`SER213`. |
| `U1W` (`PDB:7BLE`, `PMID:36104373`) | 6-6-5 imidazoquinoline, `C2=NH`, `N1-Et`, no `C5-NHMe` (`201.3`) | Co-crystal (2.81 Å) | **Identical 6-6-5 core**; stacks `TYR204`/`LEU164`. |
| `U0Z` (`PDB:7BKG`, `PMID:36104373`) | 6-6-5 thiazoloquinoline, `C2=NH` (`190.3`) | Co-crystal (2.33 Å) | Confirms `des-C5-NHMe` tricyclic NNMT binding. |
| `JBSNF-000028` (`PMID:36104373`) | Optimized tricyclic lead | `hNNMT 33 nM`, `mNNMT 210 nM`, `U2OS ~2.5 µM` | **Caveat:** glucose effect persisted in **NNMT-KO mice**. |
| `JBSNF-000088` (`CHEMBL4206972`, `PMID:29483571`) | `6-OMe-nicotinamide` (`152.2`) | `hNNMT 1.8 µM`, `mNNMT 5.0 µM`, `U2OS 1.6 µM` | Reference competitive probe (`PDB:5YJF` class). |
| `5-AMQ` (`PMID:29155147`, `30753815`) | Methylquinolinium cation | Low-µM (`~1–2 µM`) | Activates aged MuSCs; charge limits BBB. |
| `CHEMBL5220889` (`PMID:36288465`) | Compact bicyclic carboxamide | `12 nM` (`K562` MS) | Potent uncompetitive cell-active benchmark. |

**Workaround:** ER/dual-release bilayer tablets (tested by Pfizer) cannot fix systemic selectivity inversion. Progressing this chemotype requires **removing/modifying `C5-(R)-NHMe`** (decoupling D2/5-HT1A agonism) plus polar/quaternary peripheral restriction for muscle/liver/adipose NNMT.

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Novelty / Structural Basis** | 0 NNMT assays, yet **exact 6-6-5 core match** to `PDB:7BLE`/`7BKG` (`Tanimoto 0.15` false negative) | **Medium (Upside)** | `PDB:7BLE`, `7BKG`, `PMID:36104373` |
| **On-Target Liability (D2)** | Full agonist (`Ki 9–17 nM`); `79–99.8%` D2 occ. at NNMT-active `Cu` → CNS/GI/orthostatic/prolactin AEs | **Critical (No-Go direct)** | `PMID:9057850`, `15980060`, PK math |
| **Off-Target Selectivity** | Unflagged **`5-HT1A Ki 73 nM`**, **`D3 Go-BRET EC50 186 nM`**, `AGTR1`/`MUTYH` 1-conc flags, no `5-HT2B` data | **High** | `PMID:9057850`, `27035329`, ChEMBL |
| **PK / BBB Exposure** | `CL/F 20.1 L/h`, `t1/2 3–5 h`, low DDI, **missing `%F`/`fu`**; high BBB penetration worsens D2 burden | **High** | Simulations Plus NONMEM; `PMID:9057850` |
| **Clinical / Regulatory** | Unapproved (`DB06477`), Ph3 halted 2004 (`NCT00036205`), failed early PD NI, missed RLS primary | **High** | `PMID:17318839`, `17239657`, CT.gov |
| **Cardiac / DILI Safety** | Clean hERG (partial at `10 µM`), no Purkinje APD90 shift to `65 µM`, non-ergoline, no DILI warnings | **Low** | `PMID:14660002`, ChEMBL `[]` |
| **Target Biology Confounder** | `JBSNF-000028` retained glucose benefit in **NNMT-KO mice** (off-target risk) | **Medium** | `PMID:36104373` |
| **IP / FTO** | Upjohn `US5273975` **expired** (1991/1993); `C2=NH`/`N1-Et` analogs need FTO vs. Sanofi/Jubilant series | **Medium** | `US5273975`, `PMID:36104373` |

## 7. Counter-Screen Gate (`NEEDS_COUNTER_SCREEN`)

1. **Tier 1 Biochemical:** `hNNMT`/`mNNMT` IC50 dose-response (MNA LC-MS/luminescence) for **sumanirole** + `des-C5-NHMe`/`C2=NH` analogs vs. `JBSNF-000088`/`JBSNF-000028`. *Go:* `IC50 ≤ 1 µM` (`LE ≥ 0.55`); *Kill:* `>10 µM`.
2. **Tier 2 Selectivity:** `D2R`, `D3R`, `5-HT1A`, `5-HT2B`, and `AGTR1` counter-screen; analog progression requires **`≥100×` NNMT/D2 & 5-HT1A selectivity**.
3. **Tier 3 Cell/PK:** `U2OS`/`K562` MNA drop with **NNMT-KO specificity control** (`PMID:36104373`), then `fu,p` + MDCK-MDR1 efflux.