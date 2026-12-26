<!-- task_key=red_team_audit:maob_CHEMBL4297498 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: SSR-150106 (`CHEMBL4297498`) vs. MAO-B (`CHEMBL2039`)

**Verdict:** `DOWNGRADE_RISK` (revises `prior_verdict`: `UNCERTAIN_NEEDS_DATA`)  
**Target:** hMAO-B (`CHEMBL2039`, UniProt `P27338`, ref. PDB `2V5Z`)  
**Candidate:** `SSR-150106` / `SSR150106XB` (`C23H21F3N2`, CAS `335267-09-9`, UNII `5WX0OAF07I`; 2HCl salt CAS `335266-85-8`, UNII `3US3VHJ8RM`, InChIKey `ZXXHOPNSTZKWRI-UHFFFAOYSA-N`)  
**In silico input:** Docking `-12.561 kcal/mol`; MD `STABLE_BINDER` (RMSD `1.224 A`, int. `-35.8 kcal/mol`); max Tanimoto `0.2535`; QED `0.5851`

---

## 1. Rebuttal of `prior_verdict`

This audit overturns key assumptions behind `UNCERTAIN_NEEDS_DATA`:

1. **"Undisclosed trial PK/safety" is refuted.** While `NCT00545454` (ACCORD-RA, `n=79`, 90 ug PO QD/OEQD, completed Jun 2008) has `hasResults: false`, a **missed second Phase IIa trial**—**EudraCT `2005-005478-66` (Sanofi `PDY5808`, CSR `CSR_BDY-PDY5808-EN-E01`, report 04 Sep 2007, posted 01 May 2016)**—discloses human PK, safety, and efficacy (`120 ug` single PO oral solution, `n=91` treated, `n=43` PK).
2. **Measured exposure breaks reversible oral repurposing.** Parent `Cmax = 0.0569 ng/mL` (`0.149 nM`, CV `81%`) and `AUC0-24 = 0.452 h*ng/mL` (`1.182 h*nM`, CV `116%`), giving `Dose/AUC0-24 = 265.5 L/h` (`4,425 mL/min`, ~3x hepatic blood flow `~1,500 mL/min`). Scaled to `90 ug`, `Cmax,u ≈ 0.22–2.23 pM` (`fu = 0.002–0.02`), **4,500–45,000x below** a hypothetical `10 nM` reversible `Ki` (`RO < 0.04%`).
3. **"Novel scaffold" conceals direct lineage to discontinued CNS drugs and an irreversible-MAO-B/neurotoxin motif.** ChEMBL similarity identifies `SSR-150106` as the **7-isoquinolinyl aza-analog of xaliproden** (`SR57746A`, `CHEMBL1512580`, **78.57% sim.**, Phase 3 discontinued) and **paliroden** (`SR57667B`, `CHEMBL2107767`, **67.24% sim.**, Phase 2 oral discontinued). Bulky *N*-substituted 4-aryl-1,2,3,6-tetrahydropyridines (`THP`) like haloperidol's **HTP** are **irreversible selective MAO-B inhibitors** (`Ki = 1.84 uM`, `PMID:7617809`) that oxidize to MPP+-like pyridinium ions (`HPP+`).

Adding **mandatory CYP2D6 PM exclusion** in both Phase II trials, `ALogP = 5.59` basic-amine alerts, and negative `PDY5808` efficacy drives **`DOWNGRADE_RISK`**.

---

## 2. Literature, Lineage & Active-Site Verification

| Check | Result | Evidence |
| :--- | :--- | :--- |
| PubMed / EuropePMC (`SSR150106` / `SSR150106XB` / `5WX0OAF07I`) | **0 direct hits** | PubMed E-utilities; EuropePMC |
| ChEMBL (`CHEMBL4297498`) | **0** bioactivity & **0** MOA records | ChEMBL API |
| Reported program | Sanofi CCR2/TNF-alpha oral anti-inflammatory (discontinued) | CT.gov `NCT00545454`; AdisInsight |
| Nearest ChEMBL analogs (`>=60%`) | `CHEMBL1512580` Xaliproden (`78.57%`), `CHEMBL3183486` HCl (`78.57%`), `CHEMBL2107767` Paliroden (`67.24%`) | ChEMBL similarity API |
| Nearest `m-CF3-Ph-THP` CCR2 hit | `CHEMBL1683054`: hCCR2 `IC50 = 46 nM` (`[125I]MCP-1`) | ChEMBL (`CHEMBL4015`) |
| `2V5Z` hMAO-B contact audit | `PRO102, LEU164, PHE168, LEU171, CYS172, ILE198, ILE199, GLN206, ILE316, PHE343` span entrance/substrate cavities across gatekeeper `ILE199`, **missing catalytic cage `TYR398/TYR435`** | PDBe `2V5Z` (`P27338`) |

*Disambiguation:* Some secondary web snippets conflate `SSR-150106` with `SSR-149415` (V1b antagonist). Primary registries (`NCT00545454`, `PDY5808`) confirm strictly RA/dental-pain evaluation.

---

## 3. Clinical Trials & Quantitative PK / Free-Concentration Math

### 3.1 Phase II Trials
- **`NCT00545454` (ACCORD-RA, Phase II, Jun 2008, `n=79`, no results):** `90 ug` PO QD/OEQD oral solution × 4 wk in active RA (CRP >= 1.8 mg/dL); **non-CYP2D6 PMs only**.
- **`EudraCT 2005-005478-66` / `PDY5808` (Phase IIa, Feb–Aug 2006, `n=91`, CSR May 2016):** Single `120 ug` PO oral solution in third-molar extraction pain; **CYP2D6 PMs excluded**. **Failed efficacy (`SPID0-8`):** rescue failure **`90.9%` (`40/44`) vs. `97.8%` (`45/46`) PBO**; time to rescue `1.7 h` vs. `2.2 h`; perceptible relief `0.4 h` vs. `0.4 h`.

### 3.2 Human PK (`PDY5808`, `n=43` non-CYP2D6 PMs, LC-MS/MS `DOH0296`, LOQ `0.005 ng/mL`)

| Analyte (`120 ug` PO) | `Cmax` (ng/mL; CV%) | `Cmax` (nM) | `tmax` median (range, h) | `AUC0-24` (h*ng/mL; CV%) | `AUC0-24` (h*nM) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SSR-150106** (MW 382.43) | **0.0569** (81%) | **0.1488** | 2.00 (0.50–5.00) | **0.452** (116%) | **1.182** |
| **SSR150655** (1st metab.) | **0.0775** (33%) | N/A | 7.98 (3.00–24.05) | **1.35** (32%; 3.0x mass) | N/A |

- **Apparent `V/F` floor (`Dose/Cmax`):** `2,109 L` (`~30.1 L/kg`, 70 kg)—high tissue sequestration and/or low `%F`.
- **Apparent `CL/F` ceiling (`Dose/AUC0-24`):** **`265.5 L/h` (`4,425 mL/min`)**, ~3x hepatic blood flow (`Qh ~90 L/h`), indicating **severe first-pass extraction (low `%F`)**, likely CYP2D6-driven given PM exclusion and parent CV `116%` vs. metabolite CV `32%`.
- **Scaled `90 ug` PO (`NCT00545454`):** total `Cmax = 0.0427 ng/mL` (**`0.1116 nM`**); `Cav,ss` (if `AUCinf ≈ AUC0-24`) `= 0.0369 nM`; `Cmax,ss` (`R_acc = 2.0`) `= 0.223 nM`.

### 3.3 `Cmax,u` vs. MAO-B Potency (`fu` unmeasured; modeled for `ALogP = 5.59` basic amine)

| `fu` (`PPB%`) | `90 ug` `Cmax,u` | `RO%` (`90 ug` QD, `R_acc=1.5`, `Ki=10 nM`) | `RO%` (`Ki=100 nM`) | PO Dose for `Cmax,u=80 nM` | PO Dose for `450 nM` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0.002 (99.8%) | **0.22 pM** | 0.003% | 0.0003% | 32,261 mg | 181,469 mg |
| 0.005 (99.5%) | **0.56 pM** | 0.008% | 0.0008% | 12,904 mg | 72,588 mg |
| 0.010 (99.0%) | **1.12 pM** | 0.017% | 0.0017% | 6,452 mg | 36,294 mg |
| 0.020 (98.0%) | **2.23 pM** | 0.034% | 0.0034% | 3,226 mg | 18,147 mg |
| 0.100 (90.0%) | **11.16 pM** | 0.167% | 0.0167% | 645 mg | 3,629 mg |

**Clinical MAO-B Benchmarks (ChEMBL/Labels):**
- **Safinamide (`CHEMBL396778`, reversible):** hMAO-B `Ki = 450 nM`, `IC50 = 7.7–80 nM` (MAO-A `Ki = 365 uM`); `50 mg` PO (`%F ~95%`, `PPB 88–89%`) -> `Cmax ~650 ng/mL` (`2,150 nM`), **`Cmax,u ≈ 247 nM`** (`3.1x` `IC50`).
- **Rasagiline (`CHEMBL887`, irreversible):** `IC50 = 14 nM` (`Ki = 700 nM`); `1 mg` PO (`%F ~36%`, `PPB 88–94%`) -> `Cmax ~38 nM`, **`Cmax,u ≈ 3.4 nM`** (works *only* via covalent flavin-N5 adduct accumulation).
- **Selegiline (`CHEMBL972`, irreversible):** hMAO-B `IC50 = 7.0–19.6 nM` (`Ki = 970 nM`); MAO-A `IC50 = 1.2–67.3 uM`.

**Bottom line:** Reversible MAO-B inhibition at `90–120 ug` PO is **pharmacologically impossible**. Only covalent/irreversible inactivation could engage MAO-B at `ug` doses—directly invoking THP bioactivation toxicity.

---

## 4. Safety, Off-Targets & Formulation

- **Physicochemistry (ChEMBL):** `MW = 382.43`, **`ALogP = 5.59`** (1 Ro5 violation), `PSA = 16.13 A^2`, `HBD = 0`, `HBA = 2`, 3 arom. rings, 4 RTB -> high BBB permeation, high PPB, CAD/lysosomotropism/phospholipidosis, and hERG alerts.
- **Dual Bioactivation Alert:** (a) **`1,2,3,6-THP`**: Price, Nakamura & Castagnoli (2024, `PMID:38602445`) show MAO oxidizes THP rings via SET + allylic `C6-H` deprotonation -> `MPDP+`/`MPP+`-like cations (`PMID:9305573`, `PMID:10389142`); bulky haloperidol-derived **HTP** irreversibly inhibits MAO-B (`Ki = 1.84 uM`) and forms pyridinium **`HPP+`/`HP+` (`Ki = 0.83 uM`, `PMID:7617809`, `PMID:9844810`)**. (b) **7-Ethyl-isoquinoline**: potential *N*-methylation/oxidation to MPP+-like isoquinoliniums and CYP coordinate binding.
- **hERG / QT:** Canonical lipophilic tertiary-amine hERG pharmacophore; reference aryl-piperidine **haloperidol** (`CHEMBL54`) has hERG `IC50 = 26.8–32.0 nM`. No acute ECG signal at `120 ug` (`0.149 nM`), but scaling to reversible MAO-B doses (`>0.6–32 g/day`) would severely breach QT margins.
- **Analog CNS Off-Targets:** **Xaliproden** (`78.6%` sim.) is a potent `5-HT1A` agonist (**h5-HT1A `pKi = 9.00`, r5-HT1A `pKi = 8.84`**, `PMID:19508400`) producing dose-dependent serotonergic GI/CNS AEs at `1–2 mg` PO QD in Phase 3 ALS (`PMID:15204012`; dropped `PMID:19814656`). Note: `SSR-150106` appears in ToxCast references (`PMID:23611293`, `PMID:32374859`; secondary snippets cite `DTXSID1047362` with broad NVS/Tox21 GPCR/CYP2D6 hits), **but row-level EPA/PubChem API access failed (HTTP 429 / conflicting formula index)**, so those hit numbers are **excluded as unverified**.
- **Chronic Safety / DILI:** Acute `PDY5808` (`120 ug`): TEAEs `34/45 (75.6%)` vs. `32/46 (69.6%)` PBO, `0` SAEs/deaths. No 4-week RA safety (`NCT00545454`), DILI/ALT/AST, or chronic neurotox data exist.
- **Formulation Workaround:** `PDY5808` already used an **oral solution**, ruling out solubility-limited absorption; low `%F` reflects **hepatic/gut metabolic extraction (CYP2D6)**, unfixable by standard lipids. Analog **paliroden** was revived only via **local transtympanic injection** (`NCT07472907`, `NCT07826507`).

---

## 5. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **PK / Free Exposure** | `Cmax = 0.149 nM` (`120 ug`); scaled `90 ug` `Cmax,u = 0.22–2.23 pM` (`>4,500x` below `10 nM` `Ki`); `CL/F >= 265.5 L/h` (>3x `Qh`), CV `116%` | **CRITICAL** | `PDY5808` CSR (`2005-005478-66`) |
| **Bioactivation / Neurotox** | `1,2,3,6-THP` + isoquinoline alerts; bulky HTP is irreversible MAO-B inhibitor forming `HPP+` | **HIGH** | `PMID:7617809`, `PMID:38602445`, `PMID:9305573` |
| **CYP2D6 PGx / DDI** | Both Phase II trials excluded CYP2D6 PMs; parent CV `116%` vs. `SSR150655` CV `32%` (3.0x AUC) | **HIGH** | `NCT00545454`; `PDY5808` CSR |
| **Target Validation** | 0 public MAO-B `IC50`/`Ki`; docking misses `TYR398/TYR435` cage | **HIGH** | ChEMBL (`0` hits); PDB `2V5Z` |
| **hERG / 5-HT1A Off-Targets** | `ALogP 5.59` basic amine; `78.6%` sim. to `5-HT1A` agonist xaliproden (`pKi 9.00`); haloperidol hERG `27–32 nM` | **HIGH** | ChEMBL; `PMID:19508400`; `CHEMBL54` |
| **Clinical / Pipeline Status** | `PDY5808` failed (`90.9%` vs. `97.8%` rescue); `NCT00545454` undisclosed since 2008; discontinued series | **HIGH** | `PDY5808` CSR; `PMID:19814656`; CT.gov |
| **Formulation / Supply** | Oral solution already used; high-extraction metabolic loss; proprietary discontinued asset | **MODERATE** | `PDY5808` CSR; GSRS `5WX0OAF07I` |
| **Acute Safety (120 ug)** | TEAEs `75.6%` vs. `69.6%` PBO, `0` SAEs, normal ECG (uninformative for chronic/high dose) | **LOW** (acute) | `PDY5808` CSR |

---

## 6. Re-entry Gate

Do **not** prioritize `SSR-150106` over approved MAO-B inhibitors (safinamide, rasagiline, selegiline). Re-open **only** if a targeted bench package clears all four gates: (1) rhMAO-B/A assay showing `<10 nM` reversible or time-dependent irreversible inhibition (`kinact/KI`) with >100x MAO-A selectivity; (2) LC-MS/MS met-ID in human astrocytes/hepatocytes + rhMAO-B showing **zero** `MPDP+`/`MPP+`/`HPP+`-like or isoquinolinium formation and identifying `SSR150655`; (3) patch-clamp hERG (`IC50 > 10 uM`) + `5-HT1A`/DRD2/Sigma-1 panel; (4) CYP2D6 phenotyping + measured `fu` supporting safe `Cmax,u` margins.