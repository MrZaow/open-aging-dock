# Primary Audit — Verubecestat (MK-8931) vs. NLRP3 (`CHEMBL1741208`)

> **VERDICT & REGIMEN FIT: `REJECTED_CLINICAL_SAFETY`**
> Discontinued, never-approved Phase 3 BACE1/BACE2 inhibitor (`CHEMBL3301601`) terminated for futility with **proven cognitive worsening, doubled suicidal ideation, progressive falls/fractures, marked weight loss, angioedema, a 2.4× mortality trend, and a borderline-to-inadequate hERG/QTc margin** at exposures *sub-stoichiometric* for predicted NLRP3 binding (`Cmax,u` ≈ 76–77 nM at 40 mg QD vs. formal docking `Kd` 153 nM / calibrated ≥1.5 µM, yet already 38× BACE1 `Ki` and 205× BACE2 `Ki`). **Zero therapeutic window exists for repurposing.**

| Field | Verified Value (Source) |
| :--- | :--- |
| IDs | `MK-8931`, `SCH-900931`, `CHEMBL3301601`, CAS `1286770-55-5`, UNII `J1I0P6WT7T`, DrugBank `DB12285`, PubChem `51352361`, PDB `66F` |
| Formula / MW | `C17H17F2N5O3S` / `409.42 g/mol` / InChIKey `YHYKUSGACIYRML-KRWDZBQOSA-N` |
| Props | `ALogP 1.42`, `TPSA 117.75 Å²`, `HBD 2`, `HBA 6`, `RotB 3`, `Ro5 0`, `QED 0.79` (task `0.795`), `pKa 7.5` (`PMID:34838652`) |
| Status | Phase 3 `TERMINATED`; not FDA/EMA approved (no OpenFDA label); not OTC or generic |

## 1. Novelty Audit (`NLRP3`, `CHEMBL1741208` / `UniProt:Q96P20`)

- **Direct novelty: HIGH (untested).** PubMed E-utils returned **0 hits** for `(verubecestat OR MK-8931) AND (NLRP3 OR inflammasome OR pyroptosis OR IL-1beta OR caspase-1)`; ChEMBL has **0 rows** for `CHEMBL3301601` on `CHEMBL1741208`.
- **Indirect pathway only:** NLRP3 drives microglial inflammation in AD (`PMID:23254930`); upstream BACE1 suppression indirectly lowers NLRP3/caspase-1 (e.g., `PMID:35150479`, `PMID:31741224`). No direct NLRP3 binding is published.
- **Benchmark:** `max_tanimoto = 0.209` vs. known NLRP3 inhibitors. **MCC950 / CRID3 (`CHEMBL3183703`)** shows `IC50 = 5.0–8.1 nM` (`pChEMBL 8.09–8.30`) in human MDMs/THP-1 cells (`CHEMBL1741208`).

## 2. Docking Pose & Structural Verification

| Metric | Value | Structural Context (`UniProt:Q96P20`, 1,036 aa) |
| :--- | :--- | :--- |
| Consensus / Conf1 / Conf2 | `-9.297` / `-9.795` / `-8.800 kcal/mol` | Formal `ΔG = RT ln(Kd)` (298 K) → **`153 nM`** (`66–354 nM`) |
| Calibrated estimate | `~1.5–5 µM` (or inactive `>10 µM`) | Empirical 10× docking-score penalty; **unvalidated** |
| MD / Contacts | `STABLE_BINDER`, RMSD `1.274 Å`, `-33.59 kcal/mol` | `13` contacts (`2` polar) |
| Residues (10/10 verified) | `A227, A228, R351, P352, I411, F575, R578, Q624, L628, E629` | `A227/A228` in ATP **Walker A (226–234)**; `R351/P352/I411` in **NACHT (220–536)**; `F575/R578/Q624/L628/E629` match the MCC950/CRID3 pocket (`PDB:7ALV`, 2.84 Å; `7PZC`, 3.9 Å; active disk `8EJ4`, 3.4 Å) |

The 3-imino-1,2,4-thiadiazinane 1,1-dioxide (`S(=O)2`) likely mimics diarylsulfonylurea H-bond acceptors near Walker A/`R578`, but MD stability does **not** prove functional ATPase or inflammasome inhibition.

## 3. ChEMBL Pharmacology & Off-Target Selectivity

| Target (`ChEMBL`) | Readout | Value (Source) | Consequence |
| :--- | :--- | :--- | :--- |
| **BACE1** (`CHEMBL4822`) | `Ki` / `IC50` | `Ki 1.75–4.88 nM` (HTRF); `0.4 nM` disp.; `IC50 1.9–2.2 nM` (`20.7–85 nM` var. assays) (`CHEMBL3638621`, `PMID:29613789`, `34838652`, `34553947`) | Cuts human CSF Aβ40 57% (12 mg), 79% (40 mg), 84% (60 mg) (`PMID:30709653`); dendritic spine loss (`PMID:30093858`) |
| **BACE2** (`CHEMBL2525`) | `Ki` / `IC50` | `Ki 0.37–0.47 nM` (HTRF); `IC50 0.38 nM` (`1.9–10.9 nM` other) (`CHEMBL3638621`, `PMID:29613789`, `34553947`) | **4–6× more potent** (HTRF); PMEL17 → hair depigmentation. *`CHEMBL5725347` (1,753/370 nM) is a 1,000× patent unit artifact.* |
| **Cathepsin D** (`CHEMBL2581`) | `IC50` | `>100,000 nM` (`PMID:29613789`) | Clean over CatD |
| **hERG** (`CHEMBL240`) | `IC50` | **`2,200 nM`** HEK patch clamp (`PMID:34838652`) | **Cardiac risk** (basic `pKa 7.5`); Phase 1 QTc rise at ≥300 mg (`PMID:31387606`) |
| **P-gp / BBB** | ER / BPR | `LLC-PK1` **ER `10.0`** (`Papp 23×10⁻⁶ cm/s`); rat `BPR 0.23`; `PAMPA-BBB 16.4×10⁻⁶ cm/s` (`PMID:34838652`, `CHEMBL4340508`) | Active efflux restricts `Kp,uu,brain < 1` |
| **PPB** | `fu` | **Human `0.24`**; cyno `0.18`; rat `0.21` (`PMID:34838652`) | 24% free in human plasma |
| **NLRP3** (`CHEMBL1741208`) | Dock only | Untested (`~153 nM` formal / `~1.5 µM` pen.) | **≥75–750× weaker than BACE1; ≥400–4,000× weaker than BACE2** |

## 4. Human Oral PK & Free-Concentration Math

- **Absorption / Metabolism / Data Gaps:** IR tablets are **BCS Class I** (high solubility, rapid dissolution; `PMID:31863289`) — no phytosome, liposomal, or sublingual delivery needed. **Unreported gaps (flagged):** exact human absolute `%F`, `[14C]` mass balance, CYP3A4/UGT/SULT `fm`, and clinical CYP DDI studies. Phase 1 **Child-Pugh B** moderate hepatic impairment (`NCT02910739`, 40 mg SD, n=8/arm) gave negligible change (`AUC0–∞ 3.48` vs `3.34 µM·h`, **GMR `1.04`**; `Cmax 154` vs `144 nM`, **GMR `1.07`**; `CL/F 28.4` vs `29.0 L/h`; `Vz/F 940` vs `1,030 L`; `Tmax 1–2 h`).
- **Multiple-Dose PK (`PMID:31215755`, `PMC6742941`):** Dose-proportional `30–120 mg QD`; eff. `t1/2 19–27 h` (term. `23.3–26.4 h`), `R_ac 1.69–2.20×`, ss ~1 wk. Elderly vs. young M: `AUC GMR 1.31`, `Cmax 0.95`. Elderly F vs. M: `AUC GMR 1.31`, **`Cmax 1.30`** (`563.8` vs `434.9 nM` at 100 mg SD). Japanese PK/PD comparable (`PMID:30347431`). Phase 3 DBS bridged via popPK (`PMID:35384522`).

`fu = 0.24`, `MW = 409.42`, `BACE1 Ki = 2.0 nM`, `BACE2 Ki = 0.37 nM`, `hERG IC50 = 2,200 nM`:

| Regimen (Source) | `Cmax,tot` nM (ng/mL) | `Cmax,u` nM | `hERG/Cu` | `Cu/BACE1` | `Cu/BACE2` | `Cu/153 nM` | `Cu/1.5 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **12 mg QD ss** (scaled D28) | `94.8` (`38.8`) | **`22.8`** | `96.7×` | **`11.4×`** | **`61.5×`** | `0.15×` | `0.015×` |
| **30 mg QD D28** (`PMID:31215755`, n=10) | `237` (`97.0`) | **`56.9`** | `38.7×` | **`28.4×`** | **`153.7×`** | `0.37×` | `0.038×` |
| **40 mg SD** (`NCT02910739`, n=8) | `144` (`59.0`) | **`34.6`** | `63.7×` | **`17.3×`** | **`93.4×`** | `0.23×` | `0.023×` |
| **40 mg QD ss** (scaled 30/80 D28) | `316–322` (`129–132`) | **`75.8–77.2`** | **`28.5–29.0×`** ⚠️ | **`37.9–38.6×`** | **`205–209×`** | **`0.50×`** | **`0.051×`** |
| **80 mg QD D28** (`PMID:31215755`, n=21) | `643` (`263`) | **`154.3`** | **`14.3×`** 🚨 | `77.2×` | `417×` | `1.01×` | `0.103×` |
| **120 mg QD D28** (`PMID:31215755`, n=23) | `1,020` (`418`) | **`244.8`** | **`9.0×`** 🚨 | `122.4×` | `662×` | `1.60×` | `0.163×` |

**Selectivity Inversion & Cardiac Ceiling:** The 30× Redfern hERG margin (`Cmax,u ≤ 73.3 nM`) caps dosing at **~38 mg QD** (elderly females hit ~25× at 40 mg QD) — already the toxic Phase 3 dose. Formal docking `Kd` (`153 nM`) demands ~80 mg QD (`hERG 14.3×`); realistic `1.5 µM` `IC50` needs ~800 mg QD (`hERG <1.5×`). P-gp efflux (`ER 10.0`) further lowers unbound CNS drug, while BACE1/2 remain saturated at `11–662× Ki`.

## 5. Clinical Safety & Toxicology (`EPOCH` / `APECS` / Phase 1)

| Domain | Verified Evidence (Source) | Risk |
| :--- | :--- | :--- |
| **Cognition** | **APECS (`NCT01953601`, N=1,454, 104 wk):** 40 mg **worsened** CDR-SB (`2.02` vs `1.58`; Δ `+0.44`, `P = 0.01`); dementia progression `25.5` vs `19.3`/100 pt-yr (**`HR 1.38`**, `1.07–1.79`) (`PMID:30970186`). Wk-13 dip in EPOCH (`PMID:31387606`). | **CRITICAL** |
| **Hippocampus / Synapses** | **EPOCH MRI:** `-5.6%`/`-5.7%` vs `-5.0%` PBO (Δ `-0.6%` to `-0.7%`, CIs `<0`); **APECS:** `-6.5%` to `-6.7%` vs `-6.1%`. Mice: impaired new dendritic spine formation (`PMID:30093858`). | **HIGH** |
| **Suicidality / Psych.** | **EPOCH (`N=1,957`, 78 wk):** C-SSRS suicidal ideation **doubled** (`6.0%`/`5.8%` vs `3.2%`, <3 mo onset); `2` completed suicides in `EG000` (12 mg, `NCT01739348`); psychosis `5.5%` vs `3.1%`; sleep AE `8–10%` vs `5%` (`PMID:31387606`). Ph1: 1 toxic encephalopathy SAE (`PMID:31215755`). | **CRITICAL** |
| **Falls / Syncope** | **EPOCH:** fall/injury **`20.2%`/`23.3%` vs `15.8%`** (progressive; hip fractures); syncope-like `4.0–4.1%` vs `2.6%` (`PMID:31387606`). Ph1: 1 syncope w/ head injury at 30 mg (`PMID:31215755`). | **HIGH** |
| **Mortality** | **EPOCH Part I:** `9/652 (1.4%)` 12 mg, `12/652 (1.8%)` 40 mg vs `5/653 (0.8%)` PBO (`RR ≈ 2.4` at 40 mg); **3 drownings** vs 0 PBO (`PMID:31387606`, `29719179`). | **HIGH** |
| **Weight Loss** | **EPOCH:** ≥7% drop in **`23.7%`/`29.4%` vs `13.1%`**; mean `-1.4`/`-1.7 kg` vs `+0.1 kg` (`PMID:31387606`). | **HIGH** |
| **Skin / Immune** | Rash ECI `4.6%`/`4.3%` vs `1.2%`; **angioedema SMQ `2.3–3.2%` vs `0.5%`**; 1 anaphylaxis (40 mg); hair color change `1.8%`/`2.5%` vs `0%` (`PMID:31387606`). | **MOD–HIGH** |
| **hERG / QTc** | `IC50 = 2,200 nM` (`PMID:34838652`); EPOCH ECG clean ≤40 mg, **small QTc rise in Ph1 at ≥300 mg** (`PMID:31387606`). | **HIGH** |
| **Liver / DILI** | No significant ALT/AST rise in EPOCH (`PMID:31387606`; unlike atabecestat/LY2886721/RG7129, `PMID:36557955`). Mod. HI PK unchanged (`NCT02910739`). | **LOW** |
| **Other / Gaps** | Retinal OCT unchanged (`PMID:33252075`). Animal >40× margins clean on myelination/glucose/liver (`PMID:27807285`); 5XFAD coat/motor effects (`PMID:35846156`). **Genotox/Ames, carcinogenicity, reprotox:** *unreported (data gap)*. | **Incomplete** |

## 6. Regimen Fit, Access & Recommendation

- **Regimen Fit: `REJECTED_CLINICAL_SAFETY`** — Unsuitable for `CHRONIC_DAILY_CANDIDATE` (proven cognitive, psychiatric, fall, weight, angioedema, and mortality risks at 12–40 mg QD) and `INTERMITTENT_PULSE_ONLY` (suicidality <3 mo; syncope at 30 mg; high-dose pulses breach `2.2 µM` hERG/QTc).
- **Access:** Discontinued Merck probe (CAS `1286770-55-5`); no approval, no generic, no OTC — small-scale research vendors only.
- **Next step:** **Do NOT advance verubecestat into aging/NLRP3 models.** Only if exploring the cyclic sulfamide motif, run a low-cost cell-free NLRP3 ATPase / THP-1 IL-1β counter-screen (± MCC950) strictly to gate *de novo* scaffold hopping that removes both BACE1/2 activity and the basic hERG amidine (`pKa 7.5`).

## 7. Key Verified References

- `PMID:27933948` (`10.1021/acs.jmedchem.6b00307`); `PMID:27807285` (`10.1126/scitranslmed.aad9704`); `PMID:34838652` (`CHEMBL5131410`); `PMID:29613789` (`CHEMBL4177751`); `PMID:34553947` (`CHEMBL5030543`); `PMID:30709653` (`CHEMBL4342403`); `PMID:30093858`; `PMID:35846156`.
- `NCT02910739`; `NCT01537757`; `NCT01496170`; `PMID:31215755` (`PMC6742941`); `PMID:30347431`; `PMID:31863289`; `PMID:35384522`; `PMID:29719179` (`NCT01739348`); `PMID:30970186` (`NCT01953601`); `PMID:31387606` (`PMC6685277`); `PMID:33252075`; `PMID:36557955`; `PMID:39948713`.
- `CHEMBL1741208` (`UniProt:Q96P20`); `CHEMBL3183703`; `PDB:7ALV`, `7PZC`, `8EJ4`; `PMID:23254930`; `PMID:35150479`; `PMID:31741224`.