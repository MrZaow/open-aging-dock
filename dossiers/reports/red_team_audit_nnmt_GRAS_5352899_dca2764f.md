<!-- task_key=red_team_audit:nnmt_GRAS_5352899 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: `nnmt_GRAS_5352899` — 3-Butylidenephthalide vs. NNMT

**Verdict:** `DOWNGRADE_RISK` (from `UNCERTAIN_NEEDS_DATA`) | **Target:** NNMT (`CHEMBL2346486`, UniProt `P40261`, 264 aa)
**Candidate:** `(E)-3-butylidenephthalide` (`GRAS_5352899`, PubChem CID `5352899`, `CHEMBL1765390`, `CCC/C=C1/OC(=O)c2ccccc21`)
**In-Silico:** `-9.037 kcal/mol` | MD `STABLE_BINDER` (`md_rmsd_mean_A=1.108 Å`, `-27.3 kcal/mol`) | Tanimoto `0.12` | QED `0.6667`

## 1. Challenge to `prior_verdict` & `prior_reason`
1. **RMSD Mismatch:** `prior_reason` cites `0.713 Å` vs. `1.108 Å` in task JSON (+55%). Re-audit MD trajectory.
2. **PubMed Substring Miss:** `butylidenephthalide[Title/Abstract] AND (NNMT OR "nicotinamide N-methyltransferase" OR "methyltransferase")` returns **4 hits** (`PMID:29385679`, `30385365`, `20043672`, `35205800`). Experimental NNMT assays = **0**, but they reveal **DNMT1 destabilization** (`PMID:30385365`) and **MGMT methylation** (`PMID:20043672`, `35205800`) — epigenetic confounders.
3. **Stereoisomer Mismatch:** Docked SMILES is **`(E)`-BP** (`CHEMBL1765390`, `WMBOCUXXNSOQHM-DHZHZOJOSA-N`), whereas the major natural/clinical API in **HK-001** (`NCT03651349`) and **Cerebraca** (`NCT03234595`, `NCT07349693`) is **`(Z)`-BP** (`CHEMBL249592`, `CCC/C=C1\OC(=O)c2ccccc21`, `WMBOCUXXNSOQHM-FLIBITNWSA-N`, CAS `72917-31-8`; umbrella `551-08-6`). Heat/light *E/Z* isomerization occurs (`PMID:18781813`).
4. **Understated Tox & Missed Context:** Prior rationale omits GSH conjugation (`PMID:33713459`, `21880453`), antiplatelet COX block (`16.11 μM`, `PMID:17632002`), irreversible VDCC block (`PMID:31155999`), and fly toxicity >rotenone (`PMID:15237943`, `16508176`), while missing in vivo metabolic/hormetic effects (`PMID:34487913`, `31137047`, `37263489`, `31313516`) likely via AMPK/Nrf2, not NNMT.

## 2. Physicochemical Profile, Reactivity & SAR Critique

| Metric | `(E)`-BP (`CHEMBL1765390`, Docked) | `(Z)`-BP (`CHEMBL249592`, Clinical) | `JBSNF-000088` (`CHEMBL4206972`, Ref) |
| :--- | :---: | :---: | :---: |
| MW (Da) / HA | `188.23` / `14` | `188.23` / `14` | `152.15` / `11` |
| aLogP / TPSA (`Å²`) | `3.00` / `26.30` | `3.00` / `26.30` | `0.19` / `65.21` |
| HBD / HBA / RTB | `0` / `2` / `2` | `0` / `2` / `2` | `1` / `3` / `2` (primary amide) |
| NNMT `IC50` / `ΔG` | Untested (dock `-9.037 kcal/mol`) | Untested | `2.365 μM` (`-7.68 kcal/mol`, `PMID:29433927`) |
| `Kd` (298/310 K) | `0.238` / `0.429 μM` *(pred)* | N/A | N/A (`pIC50=5.63`) |
| `LE` / `LLE` | `0.646` / `3.62` *(pred)* | N/A | `0.698` / `5.44` *(exp)* |

**Docking Inflation:** Contacts (`ALA198, ALA247, ASN249, ASP167, LEU164, SER201, SER213, TYR204, TYR20, TYR242`) overlap UniProt `P40261` sites `TYR20`/`SER213`, but miss canonical anchor `ASP197`. Potent `CHEMBL2346486` hits (406 activities; `PDB:3ROD` 2.72 Å, `5YJI` 1.99 Å, `6CHH` 2.3 Å/`MS2756`, `6PVE` 2.3 Å/`LL319`) are polar bisubstrates (`CHEMBL4867273` `IC50=0.15 nM`, MW `1,168.4`; `CHEMBL4553052` `Ki=0.1905 nM`, PSA `225.7 Å²`; `CHEMBL4067973` `IC50=14 μM`, `Kd=2.7 μM`). Fragment SAR (`CHEMBL4184280`, `PMID:29433927`) is steeply polar: `CHEMBL4218848` (`6-NHMe`) `512 nM`, `CHEMBL4207500` `922.1 nM`, `JBSNF-000088` `2,365 nM`; `N`-Et (`CHEMBL4209022`), reverse amide (`CHEMBL4202617`), amidine (`CHEMBL4205858`), `6-NMe2` (`CHEMBL1997189`), `6-CF3` (`CHEMBL4210945`), `6-Me` (`CHEMBL4204179`) collapse to `IC50>10–30 μM`. Predicting `~238 nM` for a **`HBD=0`, N-free enol-lactone** (`TPSA=26.3 Å²`) indicates scoring inflation absent unmodeled covalent reaction.

**Reactivity & Curation Bug:** The exocyclic α,β-unsaturated enol-lactone hydrolyzes/oxidizes in aqueous, protein-rich, or peroxide media (`PMID:26451107`, `34220320`) and traps thiols (`PMID:33713459`). **ChEMBL 1,000× unit bug:** `CHEMBL2331407` (`PMID:23398496`) and `CHEMBL4680156` (`PMID:31927314`) list `Ki=4,860 nM`, vs. primary paper `PMID:20879744` (`CHEMBL1764997`): yeast α-glucosidase **`IC50=2.35 mM`, `Ki=4.86 mM`**.

## 3. Quantitative PK, Free-Concentration Math & Clinical Audit
- **Rat PO PK (20 mg/kg; `DOI:10.1080/00032710802209243`):** `Tmax=0.22±0.06 h`, `Ka=8.5±0.8 h⁻¹`, `Cmax,tot=3±1 μg/mL` (**`15.94 μM`**), `AUC=32±6 h·μg/mL` (`170.0 h·μM`); highest in kidney, lung, heart, cerebellum (no `Kp,uu`). **PPB:** rat `83±4%` (`fu=0.17`), human `94±3%` (`fu=0.06`), HSA `89±3%`.
- **Metabolism & `%F`:** Rat/human microsomes form **14 metabolites** (hydroxylation, hydration, hydrolysis, **GSH conjugation**; M1/M3–M7 rat-only, `PMID:33713459`). Oral *Chuanxiong* plasma shows GSH/Cys/glucuronide/sulfate conjugates (`PMID:21880453`). Analog **ligustilide** (converts to BP in vivo) has rat **`%F=2.6%`, `t1/2=0.31 h`, `CL=9.14 L/h/kg`** (`PMID:18039808`). Pure BP `%F`/`CL` are unpublished.
- **`Cmax,u` Math:** Rat `20 mg/kg PO` (`HED=3.24 mg/kg`, `195 mg/60 kg`): `Cmax,u=` **`2.71 μM`**. Human-`fu` upper bound (equal total `Cmax`): **`0.96 μM`**.

| Scenario | `μM` | Rat `Cmax,u/IC50` | Hu-`fu` `Cmax,u/IC50` | Assessment |
| :--- | :---: | :---: | :---: | :--- |
| Dock `-9.037 kcal/mol` (298 K) | `0.24` | `11.40×` | `4.02×` | Unverified; likely inflated |
| Optimistic fragment hit | `1.00` | `2.71×` | `0.96×` | Peak only; fast clearance |
| `JBSNF-000088` benchmark | `2.37` | `1.15×` | `0.40×` | Sub-IC50 at `fu=0.06` |
| Weak unoptimized hit | `10.00` | `0.27×` | `0.10×` | **No engagement** |
| Antiplatelet AA (`CHEMBL1139765`) | `16.11` | `0.17×` | `0.06×` | Narrow margin at high peak |
| Human TRPA1 (`CHEMBL6007`) | `23.00` | `0.12×` | `0.04×` | Off-target ceiling `~20 μM` |
| Cellular apoptosis range | `50.00` | `0.05×` | `0.02×` | Needs local/nano delivery |

*HED Context:* ALS mouse efficacy (`PMID:28229532`) used `400 mg/kg/d PO` (`HED≈32.4 mg/kg`, `1,946 mg/60 kg` ≈ 2× max `HK-001`), vs. DR anti-senescence (`PMID:37263489`) `2 mg/kg/d` (`HED≈9.7 mg/60 kg`), underscoring extreme hormetic divergence.

**ClinicalTrials.gov (Everfront Biotech):**
- **`NCT03651349`** (`HK-001` oral `(Z)`-BP, Ph1, ALS, `50–525 mg BID` = `100–1,050 mg/d`, 14 d, est. `n=56`): started `2021-02-01`, `ACTIVE_NOT_RECRUITING` (updated `2026-09-11`), est. primary completion `2027-12-31`, **`hasResults=false`** (>5.5 yr with no PK/MTD data).
- **`NCT03234595`** (Cerebraca Wafer, Ph1/2, rGBM, `n=22`): local CPP-SA implant, `COMPLETED 2024-09-03`, `hasResults=false`; interim `n=12` (`PMID:35205800`) showed no drug-related SAEs & 100% PFS6 (cohort IV) but **bypasses oral first-pass/BBB**.
- **`NCT07349693`** (Ph2/3 Cerebraca `6×75 mg=450 mg (Z)-BP` + TMZ, `n=175`): `NOT_YET_RECRUITING` (est. `2027-04-01`).

## 4. Safety, Off-Targets, Regulatory & FTO
- **ChEMBL Polypharmacology (E: 57, Z: 35 records):** Antiplatelet `IE50=16.11 μM` (AA) / `204.22 μM` (ADP) via COX/TXB2 (`PMID:17632002`, `3109495`) — **bleeding/warfarin/NSAID risk**. Human TRPA1 `23 μM`, rat `44.5 μM` (`PMID:23993334`), human `5-HT7` `126.6 μM` (`PMID:16643021`), rat `TRPM8` `140.7–153.3 μM`, mouse `TRPA1` agonist `EC50=539 μM` (`PMID:37269667`), `α-mannosidase` `41 μM`, `α-L-fucosidase` `82 μM`.
- **CV / Chronic Risks:** At `50–100 μM`: nonspecific α1/α2 binding, reversible K⁺ block, **irreversible VDCC block** (`PMID:31155999`), Cav1.2/TP vasorelaxation (`PMID:16624277`). **No wet-lab hERG/QT IC50.** Pro-apoptotic/epigenetic actions — p53± apoptosis (`PMID:16987298`), Nur77 translocation (`PMID:18577687`), **DNMT1 loss** (`PMID:30385365`), **`hTERT` repression & p16/p21 senescence** (`PMID:21553143`) — risk stem-cell exhaustion and hypomethylation chronically; NNMT block also perturbs **SAM/SAH/homocysteine** flux.
- **Acute / Non-Mammalian Tox & DILI:** Rat oral `LD50=1,850 mg/kg` (GHS H302/H315/H319/H335; `~4.6×` above mouse `400 mg/kg/d`). Adult *D. melanogaster* **`LD50=0.84 μg/adult` (Z) / `0.94` (E) — 3.9–4.4× more lethal than rotenone** (`PMID:15237943`, `16508176`, `CHEMBL3046279`); antifungal `EC50=14.35 μg/mL` (`~76 μM`) via **ROS/lipid peroxidation** (`PMID:36721354`); acaricidal `LC50=4.67–5.76 μg/cm²`. *In silico* DILI alerts clash with TAA fibrosis protection (`PMID:27199755`, corr. `42553705`). **No pure `(E)`-BP CYP/TDI or Ames/micronucleus data**; uterine modulation flags reproductive caution (`PMID:31155999`).
- **Regulatory & FTO:** **FEMA `3333` / JECFA `1170`** cover trace flavor (`μg/d`), **not** `100–1,050 mg/d`. **EFSA (`PMID:42111982`, 2012, *EFSA J*, `DOI:10.2903/j.efsa.2012.2622`) could not finish 3-BP assessment** (missing purity). Everfront holds `US10987339B2` (cancer stemness) and `US10688128B2` (immune/checkpoint); NNMT/metabolic space looks open, but formulation/supply FTO is encumbered.

## 5. Overlooked Signals & Delivery Workarounds
Non-NNMT aging-adjacent hits: DIO browning/AMPK/SIRT1 (`PMID:34487913`), NAFLD `FATP5`/`DGAT2` (`PMID:31137047`), Nrf2/HO-1 retinal protection (`2 mg/kg/d`, `PMID:37263489`), aging post-MI fibrosis (`PMID:31313516`), *C. elegans* PD rescue (`PMID:24416384`). Formulations — intranasal CD-liposomes (`10×` brain vs. oral, `PMID:32575820`), LPPC (`4.5–8.5×`, `PMID:26451107`, `34220320`), F127 nanogels (`PMID:40356861`), CPP-SA wafers (`PMID:21565841`) — are impractical for OTC longevity.

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target / SAR** | 0 NNMT assays; `HBD=0`, `TPSA=26.3 Å²` clashes w/ amide SAR (`>30 μM`); `ASP197` missing | **HIGH** | `CHEMBL4184280`, `PMID:29433927` |
| **Stereochemistry** | Docked `(E)`-BP ≠ clinical `(Z)`-BP; isomerization; RMSD `0.713` vs `1.108 Å` | **HIGH** | `CHEMBL1765390`/`249592`, `PMID:18781813` |
| **Reactivity / PK** | **GSH conjugates**; ligustilide `%F=2.6%`; `HK-001` Ph1 stalled >5.5 yr | **HIGH** | `PMID:33713459`, `18039808`, `NCT03651349` |
| **Epigenetic / Tox** | **DNMT1** loss, **hTERT** block, p16/p21/Nur77; ROS; **3.9–4.4× rotenone** (flies) | **HIGH** | `PMID:30385365`, `21553143`, `15237943` |
| **Off-Target / CV** | Antiplatelet `16.11 μM`, irrev. VDCC/K⁺ (`50–100 μM`), TRPA1 `23 μM`, no hERG | **MED-HIGH** | `PMID:17632002`, `31155999`, `23993334` |
| **Regulatory** | FEMA/JECFA flavor-only; **EFSA incomplete** (purity); `LD50=1,850 mg/kg` | **MED-HIGH** | `PMID:42111982`, `JECFA 1170` |
| **IP / FTO** | Everfront `US10987339B2`, `US10688128B2`; clinical `(Z)`-BP supply controlled | **MEDIUM** | Google Patents, `NCT03234595` |
| **On-Target NNMT** | Chronic block may perturb SAM/SAH, homocysteine & hepatic methylation | **MEDIUM** | `P40261` pathway biology |

## 7. Actionable Decision & Counter-Screen
**Halt OTC advancement (`DOWNGRADE_RISK`).** Optional falsification gate (`JBSNF-000088` control): **(1)** orthogonal human NNMT `IC50` (SAHH-coupled + LC-MS 1-MNA) comparing pure `(E)` vs. `(Z)`-BP `±2 mM` DTT/GSH + jump-dilution (kill if `IC50>10 μM` or thiol-quenched); **(2)** SPR/TSA confirmation; **(3)** human microsome `CLint`, CYP3A4/2D6/2C9 TDI, hERG patch-clamp, Ames, hepatocyte viability. If active, redesign the reactive enol-lactone into a stable nicotinamide bioisostere (`HBD≥1`, `TPSA>55 Å²`).