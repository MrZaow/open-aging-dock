# Tier 1 Primary Audit — Basmisanil (`BROAD_00586`) vs. NLRP3 (`CHEMBL1741208`)

**ID:** Basmisanil (RG1662, RO5186582) | **CAS:** `1159600-41-5` | **ChEMBL:** `CHEMBL3681419` | **PubChem:** `CID 57336276` | **DrugBank:** `DB11877` | **UNII:** `788PET5SUA` | **PDB:** `QI0` (`8BHA`)
**SMILES:** `Cc1onc(-c2ccc(F)cc2)c1COc1ccc(C(=O)N2CCS(=O)(=O)CC2)cn1` (`C21H20FN3O5S`, MW `445.47`, InChIKey `VCGRFBXVSFAGGA-UHFFFAOYSA-N`)
**Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`) | **Phase:** 2 (Investigational)
**Verdict:** **`UNCERTAIN_NEEDS_DATA`** | **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(conditional on direct NLRP3 proof; unsuitable for unmonitored chronic daily anti-aging use due to potent CNS GABA-A α5 NAM activity)*

## Executive Summary
Basmisanil is a selective **GABA-A α5 negative allosteric modulator (NAM)** (`Ki = 4.4–5.0 nM`, `>90×` vs α1/α2/α3) with strong human oral PK (`F ≈ 75%`, BBB-penetrant, `Cmax,u = 95–498 nM` across 45–240 mg BID), high scaffold novelty (`max_tanimoto = 0.1889`), and clean 24–26 wk Phase 2 tolerability in Down syndrome (`NCT02024789`, n=173) and CIAS (`NCT02953639`, n=214). Nine of ten docked residues (`ALA227`, `ALA228`, `ARG578`, `ILE411`, `LEU628`, `MET661`, `PHE410`, `PHE575`, `THR439`) match the canonical **MCC950/NP3-146 (`RM5`) pocket** in NLRP3 NACHT (`PDB:7ALV`, ≤4.5 Å; `ASP662` at 4.81 Å). Yet **four gaps block progression**: (1) **zero NLRP3 wet-lab IC50/Ki data**; (2) neutral chemotype (`HBD = 0`) lacking the **anionic sulfonylurea/sulfonimidoylurea Walker A anchor** of nanomolar NLRP3 inhibitors; (3) **inverted selectivity** (`~31–57×` favors α5 even at nominal docking `Kd = 154–283 nM`, saturating human brain α5 at 88–94% RO); and (4) **no MD validation** (`md_verdict: null`) or published human `14C` ADME/`t1/2`.

## 1. PubMed / EuropePMC Novelty Check
- **Corpus (`basmisanil OR RG1662 OR RO5186582`):** `94` EuropePMC records; `5–12` co-mention NLRP3/inflammasome/IL-1β, **all broad reviews/indices with zero primary claims** of direct basmisanil–NLRP3 binding or ATPase blockade.
- **Bioactivity DBs:** `49` ChEMBL records (`CHEMBL3681419`) & `91` PubChem BioAssays (`CID 57336276`) contain **zero NLRP3, ASC, caspase-1, or IL-1β tests**.
- **Functional Confounder (`PMID:42939683`, *Biomolecules* 2026):** Basmisanil rescued **LPS-induced** (and diazepam-induced, not THP) spatial memory loss in Wistar rats (Y-maze). Because LPS upregulates extrasynaptic **GABA-A α5 tonic inhibition** (`PMID:41638977`, *Br J Anaesth* 2026), this effect is **confounded by α5 disinhibition** and cannot be attributed to NLRP3 blockade without direct binding/`Nlrp3-/-` controls.
- **Novelty:** High for *direct* NLRP3 NACHT binding (`max_tanimoto = 0.1889`).

## 2. ChEMBL Pharmacology & Structural SAR (`PDB:7ALV` vs `8BHA`)
| Target (ID) | Assay | Potency / Efficacy | α5 Selectivity | Source |
| :--- | :--- | :--- | :---: | :--- |
| **GABA-A α5β3γ2** (`CHEMBL2094122`) | `[3H]`-flumazenil / Ro 15-4513 | **`Ki = 5 ± 1 nM`** (`4.4–4.7`); `7.6 nM` | `1×` | `PMID:33833333`, `PMID:31738537`, `PMID:35584373` |
| **GABA-A α5β3γ2** (func.) | *Xenopus* TEVC (`EC10` GABA) | **`IC50 = 8 nM`**, max **`-42 ± 1%`** (1 µM) | `1×` | `PMID:33833333`, `CHEMBL5154916` |
| **GABA-A α1** (`CHEMBL1962`) | Binding / TEVC | `Ki = 1,031 ± 54 nM` (`985–1,214`); `<10%` | `~206×` | `PMID:33833333`, `PMID:36549396` |
| **GABA-A α2 / α3** (`CHEMBL4956/3026`) | Binding / TEVC | `Ki = 458 / 510 nM`; `-6% / -2%` | `~92–102×` | `PMID:33833333`, `CHEMBL4402545` |
| **GABA-A α4 / α6** | `[3H]`-Ro 15-4513 | `Ki > 3,000 nM` | `>600×` | `PMID:33833333` |
| **CEREP 78-target panel** | Radioligand (10 µM) | `77/78` `<50%`; σ (`[3H]`-DTG) **`58%`** | `≥2,000×` (σ `~1,500×`) | `PMID:33833333` |
| **SARS-CoV-2 / 10 DNA glycosylases** | 20/10 µM single-conc. | `10.9%` / `0.03%`; glycosylases `-9.8` to `32%` | Inactive | `CHEMBL4495564/5`, `CHEMBL5665443` |
| **NLRP3 (`CHEMBL1741208`)** | **UNTESTED (docking)** | **`-9.294 kcal/mol`** (`Kd ≈ 154–283 nM`*) | **Inverted (`~31–57×` α5)** | OpenAgingLab |

*Benchmark:* Canonical NLRP3 inhibitor **MCC950/CRID3** (`CHEMBL3183703`, `CID 9910393`) gives **`IC50 = 5.0–8.1 nM`** (THP-1/MDM IL-1β); `NT-0796` (`CHEMBL5409389`) = `0.32 nM` (PBMC; `1,334` NLRP3 `IC50` records).
**SAR Red Flag (`PDB:7ALV`, 2.835 Å, `PMID:34687713`):** 9/10 docked residues sit ≤4.5 Å of `RM5` (`ASP662` = 4.81 Å; missing key polar anchors `ARG351`, `PRO352`, `VAL353`, `GLN624`, `GLU629`, `TYR632`). Validated NACHT inhibitors—MCC950, **DFV890** (`CHEMBL6147441`), **usnoflast/ZYIL1** (`CHEMBL5314548`)—are **acidic sulfonylurea/sulfonimidoylurea anions** chelating Walker A `ALA227/228` and `ARG351`/`ARG578`. Basmisanil (`QED 0.5948`, `TPSA 102.6–111 Å²`, `cLogP 2.63`, `0` Ro5 violations) is **neutral (`HBD = 0`, `HBA = 7–8`)**, with only `2` polar of `13` contacts—its **thiomorpholine-1,1-dione amide** is purely an acceptor, while the `3-(4-fluorophenyl)-5-methylisoxazole-CH2O-pyridine` core matches the α5 BZD pocket (`PDB:8BHA`, 2.67 Å, `PMID:37903907`), raising false-positive hydrophobic-packing risk. *(Dapansutrile, `CHEMBL3989943`, is a distinct covalent β-sulfonyl nitrile.)*

## 3. Human Oral PK, Delivery & Free-Concentration Math
**BCS Class 2** weak base (high permeability, low crystalline solubility): NCATS PAMPA **pH 7.4 = `258.11`** (`AID 1508612`, `PMID:28082071`) & **pH 5.0 = `290.67 × 10⁻⁶ cm/s`** (`AID 1645871`, `PMID:35030421`); kinetic aq. sol. `>66 µg/mL` (`AID 1645848`). IR tablets are dissolution-limited `<200 mg` & solubility-limited `>200 mg` (`PMID:28236228`, `PMID:36678820`), with a **`~1.5×` food effect** at 660 mg (soft-food granules compatible, `PMID:30393169`). **No phytosome/liposomal or sublingual delivery needed** (`F ≈ 75%` human, `PMID:33833333`; human IV **`CL = 7.26 L/h`**, `PMID:36647756`; HLM `CLint = 7.5` vs rat `22.0 mL/min/g`, `PMID:35584373`). First-pass clearance is mainly **CYP3A4** (itraconazole DDI `NCT02470832` elevates peak `~3.6×` to `~14,500 ng/mL`). Exact human `14C` mass balance, UGT/SULT split, and terminal **`t1/2` are unpublished**.

| Species / Regimen | `%F` | `Tmax` (h) | `Cmax` tot (ng/mL / nM) | **`Cmax,u` (nM)**† | `Cmax,u/Ki(α5)` | `Cmax,u/Kd,pred`* | α5 RO (PET) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Human SAD `45 mg` (`BP25129`) | `~75` | `3.5` | `767 / 1,722` | **`94.7`** | `18.9×` | `0.34–0.61×` | `~59%` |
| Human SAD `160 mg` (`BP25129`) | — | `4.0` | `1,860 / 4,175` | **`229.6`** | `45.9×` | `0.81–1.49×` | `~78%` |
| Human SAD `330 mg` (`BP25129`) | — | `4.0` | `2,120 / 4,759` | **`261.7`** | `52.3×` | `0.93–1.70×` | `~80%` |
| **Human `240 mg BID ×14d` (4h)** | — | `~4.0` | **`4,030 / 9,047`** | **`497.6`** | **`99.5×`** | **`1.76–3.23×`** | **`94 ± 1.5%`** |
| Human MAD peak (`n=6`) | — | — | `~8,250 / 18,520` | **`1,019`** | `203.7×` | `3.61–6.62×` | `~94%` |
| Human DDI + itraconazole (`n=12`) | — | — | `~14,500 / 32,550` | **`1,790`** | `358.0×` | `6.34–11.6×` | `~96%` |
| Human PET `EC50` (`[11C]`-Ro 15-4513) | — | — | `541 / 1,214` | **`66.8`** | `13.4×` | `0.24–0.43×` | **`50%`** |
| Mouse / Rat / Dog / Cyno | `25/41/61/48` | `0.3–1.5` | `520/400/788/3,650` | — | — | — | Rat `EC50=171 nM` |

†Human `fu = 0.055` (94.5% PPB, `PMID:33833333`); rat `fu = 0.14` (methods) vs `~0.187` in PTZ conversions. `BP25129` `CL/F = 7.45 / 7.88 / 10.82 L/h` (`AUC0-last = 6,040 / 20,300 / 30,500 ng·h/mL`). *Nominal `Kd,pred = 154 nM` (298 K)–`283 nM` (310 K), docking RMSE `±2–3 kcal/mol`. BBB entry confirmed by human PET (`PMID:27466376`), EEG theta↑/beta↓ shift, and mouse brain PK (`PMID:38772437`). **Math takeaway:** At `240 mg BID` (`Cmax,u = 498 nM`), true NLRP3 `IC50 ≥ 1 µM` gives `Cmax,u/IC50 ≤ 0.5×` (sub-therapeutic), while `IC50 = 150–500 nM` gives `1.0–3.3×` **only with `88–94%` α5 saturation** (`Cmax,u/Ki(α2) = 1.09×`!).

## 4. Clinical Safety, Toxicology & Regimen Fit
| Domain | Key Evidence | Status |
| :--- | :--- | :--- |
| **Phase 2 DS (`NCT02024789`, 26 wk, n=173)** | `120–240 mg BID` (trough RO `83%/92%`); AEs matched placebo; `5` unrelated SAEs; `4` AE withdrawals (headache/nausea/vomiting, sleep apnea, nightmares, altered consciousness); no QTcF/seizure/C-SSRS signal (`PMID:35123401`). | Tolerated; failed efficacy |
| **Phase 2b CIAS (`NCT02953639`, 24 wk, n=214)** | **0 deaths**. SAEs: PBO `5/81` (6.2%), `80 mg` `0/54`, `240 mg` `4/78` (5.1%: cholecystitis, diabetic comp., psychotic ×2). Common AEs: headache `7/78` vs `1/81`, somnolence `4/78` vs `0/81`, diarrhoea `2/78` vs `4/81`, fatigue `1/78` vs `6/81` (`PMID:41983730`). | Tolerated; mild CNS AEs |
| **Other Trials (`15` total on CT.gov)** | `NCT02484703` (DS kids, n=45) futility; `NCT02928393` (stroke, n=5) enrollment; `NCT05307679` (Dup15q, n=7) sponsor decision (not safety; 1 unspec. SAE/5); **`NCT07846215`** (Dup15q, Newleos, n=30, TID×12 wk) **Recruiting**. | Active development |
| **Seizure / PTZ (`PMID:33833333`)** | Rat PTZ NOEL: `100 mg/kg` M (`1,622 nM` free), `30 mg/kg` F (`2,452 nM` free); **`100 mg/kg` F (`12,100 ng/mL`, `5,079 nM` free) → `5/8` tonic convulsions (`p<0.05`)**. Margin vs 240 mg BID (`498 nM`): **`10.2×`** (DDI: **`2.8×`**). Zero human EEG epileptiform events or dog GLP signs (`≤4,590 ng/mL`). | Adequate margin; avoid epilepsy |
| **hERG / QTc (`PMID:32572738`)** | C-QT + itraconazole DDI model: upper 1-sided 95% CI ΔQTc at `240 mg` + DDI **`<10 ms`**; slope attributed to hERG alone. | Clean |
| **DILI / Cytotox / Warnings** | **0 ChEMBL warnings**; not FDA-approved. `HEK-293T`/`U2OS` 24 h IncuCyte `10 µM` (`CHEMBL5303304`): GR `0.82–0.97` (DMSO `1.00–1.01`). *(5 fibroblast entries had aberrant DMSO GR `24.03` / `1.68×10⁶` at 0–6 h, 12–18% confluency: edge artifacts, not validated cytotox.)* No DILI signal; GLP repro/carc unpublished. | No acute red flag |
| **CYP / DDI & Class History** | **CYP3A4 substrate** (`NCT02470832`, `~3.6×` peak w/ itraconazole); `NCT02254759` (midazolam) & `NCT02342925` (metformin) completed. Predecessor `RO4938581` halted (rat CYP1A2 autoinduction); `α5IA` (renal tox). | Moderate DDI risk |
| **Aging / AD Circuit (`PMID:33262690`)** | Aged `APP^{NL-F/NL-F}` mice: α5-NAM worsened **inhibitory deficits** on hippocampal CCK/pyramidal cells; authors advise against α5-NAMs in AD. | Chronic elderly CNS caveat |

**Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** (NOT `REJECTED_CLINICAL_SAFETY`—Phase 2 safety/QTc/EEG are benign; NOT `CHRONIC_DAILY_CANDIDATE` for NLRP3 aging use given full CNS α5 saturation, mild CNS AEs, CYP3A4 DDI, seizure ceiling at high exposure, and AD circuit risk).

## 5. CAS, IP & Commercial Access
- **CAS:** `1159600-41-5` (PubChem/Wikidata; UNII `788PET5SUA`; DrugBank `DB11877`).
- **Status / Access:** **Investigational Phase 2** (`openFDA`: 404). **NOT OTC, NOT approved, NOT a cheap generic.** Research reagent widely listed (`PubChem`: 107 SIDs, active vendor flag; EUbOPEN member). Roche patent **`US8846719B2`** (`AID 1800683`; `52,687` PubChem patent links); licensed/recruiting under **Newleos Therapeutics** (`NCT07846215`).

## 6. Gate Experiments to Advance
1. **Direct NLRP3 Wet-Lab Gate:** LPS+nigericin THP-1/PBMC IL-1β/pyroptosis `IC50` (0.001–30 µM vs MCC950 `5–8 nM`) + recombinant NACHT SPR/DSF or ATPase assay (`WT` vs `Nlrp3-/-`). **Kill if `IC50 > 500 nM` or no binding.**
2. **MD Validation:** ≥100 ns × 3 explicit-solvent MD on `PDB:7ALV` pose without an anionic Walker A anchor.
3. **Decoupling:** If active `<500 nM`, design peripheral/α5-sparing analogs away from `PDB:8BHA` (`PMID:37903907`, `PMID:39688538`).