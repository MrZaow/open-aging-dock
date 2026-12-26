<!-- task_key=red_team_audit:15pgdh_OTCC_5469424 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Demethoxycurcumin (`OTCC_5469424` / `CHEMBL179512`) -> 15-PGDH (`HPGD`, UniProt `P15428`)

**Verdict: `DOWNGRADE_RISK`** | **Prior:** `UNCERTAIN_NEEDS_DATA` | **Regimen:** `REJECTED_FOR_SYSTEMIC_15PGDH_CHRONIC_THERAPY` *(low-dose ADI-compliant nutraceutical only; unviable as a chronic oral 15-PGDH inhibitor)*

---

## 1. Executive Rebuttal of `prior_verdict`

`prior_verdict` treated Demethoxycurcumin (DMC; CAS `22608-11-3`) as a novel docking hit (`-10.125 kcal/mol`, no MD) awaiting `IC50` testing. Cross-database auditing uncovers **four decisive disqualifiers** shifting the verdict to **`DOWNGRADE_RISK`**:

1. **Prior Citation Error (`COX-2 21.36 uM` is mis-mapped DPPH):** Direct check of `CHEMBL1141914` (`PMID:15780608`, DOI `10.1016/j.bmcl.2005.02.039`) proves `CHEMBL825457` (`21,360 nM`, tagged to `CHEMBL230`/COX-2) actually describes *"Anti-oxidant activity in DPPH radicak [sic] scavenging assay; n=3-4"*. True COX assays in that paper are weak and COX-1-leaning: **COX-1** (`CHEMBL2949`, `CHEMBL834024`) `67.8%` at `100 uM`; **COX-2** (`CHEMBL4102`, `CHEMBL834029`) **`31.6%` at `100 uM`** (`IC50 > 100 uM`).
2. **Close-Analog 15-PGDH Data Exists (`CHEMBL140` / Curcumin):** DMC (`CHEMBL179512`), bisdemethoxycurcumin (`CHEMBL105350`), and tetrahydrocurcumin (`CHEMBL318743`) have **0** `CHEMBL1293255` records, **but parent curcumin (`CHEMBL140`) was screened 3x in `CHEMBL1614038`** (PubChem **AID `894`**, linked to confirmatory AID `2429` and thermal shift AID `2427`; doc `CHEMBL1201862`): **`14.13 uM`** (`4792219`, Active), **`22.39 uM`** (`4768511`, Active), and **`39.81 uM`** (`4812719`, Inconclusive). Because AID `894`/`2429` tracks **NADH fluorescence** (`Ex ~340 nm / Em ~445-450 nm`), curcuminoid UV-Vis overlap, redox cycling, and aggregation confound this weak readout—already **`>141,000x` weaker** than **`SW033291`** (`Ki = 0.1 nM`, `PMID:26068857`; `PMID:33303683`).
3. **PAINS/IMP & Tautomer Trap:** `CHEMBL179512` triggers **6 ChEMBL structural alerts** (Dundee: `acyclic C=C-O`, `Michael acceptor`, `polyene`; MLSMR: `Ketone`, `Long aliphatic chain`, `vinyl michael acceptor1`), matches PAINS/IMP criteria (`PMID:28074653`), and spans **72 unique targets across 133 records**—incl. **`Beta Lactamase` (`CHEMBL1293246`, `IC50 = 8.10 uM`)**, a classic aggregator flag. The docking input is the **diketo tautomer** (`...C(=O)CC(=O)...`), while ChEMBL canonicalizes the **enol tautomer** (`...C(O)=C/C(=O)...`, InChIKey `UEPVWRDHSPMIAZ-IZTHOABVSA-N`), adding pose ambiguity against UniProt `P15428` structures (`2GDZ` 1.65 A X-ray NAD+; `8CVN`; `8CWL` 2.90 A; `8FD8` 3.30 A Cryo-EM; `9PFL`; `9PFM`).
4. **PD Inversion (`HPGD` Induction):** The sole PubMed link between curcuminoids and 15-PGDH (`PMID:32735936`, Woo et al., *J Nutr Biochem* 2020) shows curcumin **upregulates `HPGD`/15-PGDH** in gastric mucosal cells and mouse stomach via ERK1/2-JNK-AP-1 (c-Jun/c-Fos) and DNMT1 suppression. **Tetrahydrocurcumin (no α,β-unsaturated carbonyl) fails**, showing the Michael acceptor drives **enzyme induction (opposite of inhibition)**.

---

## 2. Structural, Novelty & Off-Target Profile

| Parameter | Demethoxycurcumin (`CHEMBL179512`) | Benchmark / Comparator |
| :--- | :--- | :--- |
| **CAS / MW / Formula** | `22608-11-3` / `338.36 g/mol` / C20H18O5 | Curcumin (`CHEMBL140`): di-methoxy parent |
| **Physchem (ChEMBL)** | ALogP `3.84`, TPSA `86.99 A^2`, HBD `3`, HBA `5`, RotB `6`, QED `0.42`, Ro5 viol. `0` | Solubility ~`6.56 ug/mL`; pKa ~`8.2-8.3` |
| **Structural Alerts** | **6** (Michael acceptor, vinyl Michael acceptor1, polyene, acyclic C=C-O, ketone, long chain) | PAINS/IMP archetype (`PMID:28074653`) |
| **15-PGDH Activity** | **0 records** (`CHEMBL1293255`, 26,086 acts); 0 PubMed hits | Curcumin: `14.1-39.8 uM` (`AID 894`); `SW033291`: `Ki = 0.1 nM`; `CHEMBL590265`: `IC50 = 31 nM` |
| **Key Off-Targets** | `M.SssI` `30 nM` (`CHEMBL4373`); `T. brucei` `2.2-5.9 uM`; `PLK1` `2.67 uM`; `vpr` `3.16 uM`; `Beta Lactamase` `8.10 uM`; `IAP` `8.38 uM`; `TLR9` `9.13 uM`; `alphaCaMK2` `24.0 uM`; `AChE` `37.7 uM` | Curcumin: `hERG` **`5.55 uM`** (`PMID:22101212`) / `3.16 uM` qHTS (`CHEMBL1794573`); `CYP3A4` `16.3 uM` (`CHEMBL999389`) / `12.6 uM` qHTS (`CHEMBL1613886`) |

*Promiscuity:* 133 records across 72 targets plus `M.SssI` `30 nM` (Cys-dependent methyltransferase) point to **electrophilic thiol/redox reactivity and aggregation**, not selective reversible binding.

---

## 3. Oral PK, Delivery & Free-Concentration Math

* **Clearance:** Poor oral `%F` stems from ~`6.56 ug/mL` solubility, rapid `O`-glucuronidation (mainly **`UGT1A1`**; also UGT1A3/1A8/1A10), active efflux of DMC-`O`-glucuronides via **BCRP** (`55.6%` max drop), **MRP1** (`42.9%`), and **MRP3** (`29.9%`) with no MRP4 role (`PMID:31150474`, *PLoS One* 2019), plus pH-dependent degradation (`PMID:28074653`).
* **Human Unconjugated `Cmax`:** In Kroon et al. (`PMID:40487425`, *iScience* 2025; n=9 males, 570 mg AOV/Longvida/NovaSOL; 2280 mg AOV +/- piperine), **unconjugated curcumin stayed `<2 nM`** except **NovaSOL micelles**, which hit a transient **`6.7-38 nM` peak at 30 min** (conjugates ~100x higher). **Piperine gave no unconjugated benefit.**
* **Meriva DMC Nuance:** In Cuomo et al. (`PMID:21413691`, *J Nat Prod* 2011), **Meriva phytosome** lifted total absorption ~29x and made **DMC the dominant plasma curcuminoid**—*yet only phase-II conjugates were detectable*, leaving free aglycone exposure minimal.
* **Protein Binding & BBB:** Curcuminoids bind HSA Sites I/II (~`95-96.2%` PPB -> **`fu ~ 0.04`**), so *"<6 nM free oral Cmax"* in `prior_reason` denotes *unconjugated* plasma; **unbound `Cmax,u` is ~25x lower**. Brain penetration is negligible unformulated (low/detectable only in micellar glioblastoma samples, far below `uM`).

| Scenario | Unconj. `Cmax` | `Cmax,u` (`fu=0.04`) | Ratio vs Curc. `14.13 uM` | Shortfall | Occ. at Hyp. `100 nM` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Std / Longvida / +pip (`PMID:40487425`) | `<2 nM` | **`<0.08 nM`** | `<5.7e-6` | **`>176,000x`** *(~500k vs 39.8 uM)* | `<0.08%` *(1,250x short)* |
| `prior_reason` ceiling (unconj. DMC) | `<6 nM` | **`<0.24 nM`** | `<1.7e-5` | **`>58,900x`** | `<0.24%` *(417x short)* |
| NovaSOL peak (`30 min`, `PMID:40487425`) | `6.7-38 nM` | **`0.27-1.52 nM`** | `1.9e-5`–`1.1e-4` | **`9,300x-52,300x`** | `0.27-1.50%` *(66-370x)* |
| Upper bound (`2.3x` DMC bioacc.) | `~15-87 nM` | **`~0.62-3.50 nM`** | `4.4e-5`–`2.5e-4` | **`~4,000x-22,800x`** | `0.6-3.4%` *(29-160x)* |

50% occupancy (`Cmax,u = 14.13 uM`) requires `Cmax,total,unconj ~ 353 uM` (**`~119 mg/L`**)—unreachable orally and **`>17x` above HEK293 cytotoxicity (`20 uM`, `PMID:22101212`)**. Phytosome/micellar/sublingual formats cannot safely bridge a 4-5 log deficit; only a **glucuronidation-resistant, non-Michael-acceptor derivative** could.

---

## 4. Safety, Regimen Fit, Trials, FTO & Access

* **Idiosyncratic DILI:** US DILIN (`PMID:36252717`, *Am J Med* 2023) reported 10 turmeric cases (9/10 hepatocellular, 5 hospitalized, **1 fatal acute liver failure**, 1-4 mo latency; 3/7 had piperine; **7/10 carried `HLA-B*35:01`**, AF `0.450` vs `0.056-0.069`). **USP DSAEL EC (2026, `PMID:42364655`)** advises liver-injury labeling. **EFSA/JECFA ADI** is `0-3 mg/kg/day` (`180 mg/day` / 60 kg); **ANSES (2022)** cited 15 hepatitis cases, capped supplements at `<=153 mg/day`, and noted the **ADI excludes boosted formulations** (piperine/micelles/nanoparticles).
* **hERG / QT:** Curcumin blocks hERG `I_Kr` (`IC50 = 5.55 uM`, `PMID:22101212`; Class 3 + Y652A/F656A, `PMID:23440458`; qHTS `3.16 uM` `CHEMBL1794573`; rabbit 20 mg IV negative for QTc). Margin is `>3,600x` at oral `Cmax,u <= 1.52 nM`, but **`<0.4x` at `14.1 uM`**.
* **On-Target 15-PGDH Risk:** `HPGD` is a **GI tumor suppressor**; chronic systemic `PGE2` elevation carries colorectal/gastric neoplasia and EMT/metastasis risk, requiring controlled dosing/surveillance rather than chronic OTC self-dosing.
* **Clinical & FTO:** Lead **`MF-300`** (Epirium Bio) completed **Phase 1 (`NCT07613684`, n=100, Oct 2025)** and registered **Phase 2 sarcopenia (`NCT07921420`, n=225, `NOT_YET_RECRUITING`, est. Jan 2027)**. Curcuminoid trials (`NCT06300021`, `NCT01982734`, `NCT06063486`, `NCT02556632`, `NCT04890704`, `NCT02645656`) focus on formulation/oncology/AKI, not 15-PGDH. Natural DMC CoM is public-domain, but muscle/regeneration method-of-use overlaps **Case Western (`WO2013158649`, `WO2015065716`)** and **Stanford/Epirium (`WO2020252146`)**.
* **Access:** No cheap pure single-agent OTC DMC (only ~15-20% of turmeric extracts). Lab vendors: **Sigma-Aldrich `D7696`** (`>=98%`, `5 mg` ~$202; `25 mg` ~$776; `90593` `10 mg` ~$442), **MedChemExpress `HY-N0006`** (`>=99%`, `1 mg` ~$25; `5 mg` ~$45; `10 mg` ~$60).

---

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Novelty & Potency** | DMC untested; parent curcumin `14.1-39.8 uM` (`>141,000x` vs `SW033291`) | **High** | `CHEMBL1614038` / AID `894`; `PMID:26068857` |
| **PAINS / Interference** | 6 alerts, 72 targets, `Beta Lactamase` `8.1 uM`; NADH optical overlap | **Critical** | `CHEMBL179512`; `PMID:28074653` |
| **Prior Citation Error** | `COX-2 21.36 uM` is mis-mapped DPPH; true COX-2 `31.6%` at `100 uM` | **High** | `CHEMBL1141914` (`PMID:15780608`) |
| **PD Directionality** | Electrophile *induces* `HPGD` via ERK/JNK/AP-1 (opposite of inhibition) | **High** | `PMID:32735936` |
| **PK / `Cmax,u` Gap** | `<0.08-0.24 nM` std (`0.27-1.52 nM` NovaSOL); `>9k-500kx` gap (`UGT1A1`/BCRP + `96%` PPB) | **Critical** | `PMID:40487425`; `PMID:31150474`; `PMID:21413691` |
| **DILI / Liver Safety** | `HLA-B*35:01` injury (1 fatal); USP warning; ADI excludes boosted formulas | **High** | `PMID:36252717`; `PMID:42364655`; ANSES 2022 |
| **hERG / Cytotoxicity** | `IC50 = 5.55 uM` (`3.16 uM` qHTS); safe orally (`>3,600x`), fails at `uM` exposure | **Medium** | `PMID:22101212`; `PMID:23440458`; `CHEMBL1794573` |
| **On-Target GI Risk** | `HPGD` tumor suppressor; chronic `PGE2` raises GI neoplasia risk | **Medium-High** | `PMID:26068857`; `NCT07921420` |
| **Docking / Tautomer** | No MD; diketo input vs enol canonical; unvalidated vs `2GDZ`/`8CVN`/`8CWL` | **Medium** | `UEPVWRDHSPMIAZ-IZTHOABVSA-N`; `P15428` |
| **Patent / FTO** | CoM public domain; method-of-use overlaps academic/Epirium IP | **Low-Medium** | `WO2013158649`; `WO2015065716`; `WO2020252146` |

---

## 6. Kill-Gate Recommendation

Do **not** advance DMC to MD, formulation rescue, or chronic aging protocols; prioritize reversible, non-PAINS 15-PGDH scaffolds (`SW033291` / `MF-300` class). If archival close-out of the `-10.125 kcal/mol` pose is desired, run one orthogonal kill-gate: **non-fluorescent LC-MS/MS `15-keto-PGE2`** (`MCE HY-N0006`, `>=99%`, `<=10 uM`) +/- `0.01%` Triton X-100, +/- `1 mM` GSH/DTT, and jump-dilution (`SW033291` control), plus **DSF thermal shift** (matching AID `2427`). Abort if `IC50 > 1 uM`, detergent-/thiol-sensitive, or `Delta Tm < 1 C`.