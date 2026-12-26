# OpenAgingLab Tier 1 Primary Audit: Butanserin (`CHEMBL1742433`) vs ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(not eligible as `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*  
**Target:** Rho-associated protein kinase 2 (ROCK2, UniProt `O75116`, `CHEMBL2973`)  
**Compound:** Butanserin (INN; Janssen code `R-53393`; `CHEMBL1742433`; PubChem CID `65652`; CAS `87051-46-5`)

---

## Executive Summary

Butanserin (`R-53393`) is a discontinued, never-marketed 1980s Phase 2 antihypertensive candidate with **zero** published evidence of ROCK2/ROCK1 inhibition, **zero** kinase or GPCR records in ChEMBL, and a **non-canonical docking pose that completely misses the ROCK2 ATP-binding hinge** (`GLU170`/`MET172`, PDB `7JNT`). More critically, it fails clinical safety on two independent axes: (1) **extreme pan-α1-adrenoceptor antagonism** (`2.3×` more potent than prazosin and `335×` more potent than ketanserin *in vivo*; `PMID:6148393`), predicting severe orthostatic hypotension and syncope long before hypothetical kinase engagement; and (2) **class-inherited potent hERG blockade, QTc prolongation, and proarrhythmic mortality risk** from its direct C2-linker homolog ketanserin (`CHEMBL51`, `88.68%` ChEMBL similarity), which blocks hERG at `IC50 = 110 nM` (`PMID:18574455`), yields a `5.2–8.7×` free-plasma safety margin (vs. `30×` threshold), prolongs QTc by `+29` to `+46 ms`, and carried `RR = 2.44` excess mortality with potassium-losing diuretics (`PMID:2676253`).

---

## 1. Compound Identity, Physicochemistry & Structural Relationship

Butanserin is the **C4 (butyl) homolog** of ketanserin (`CHEMBL51`, CID `3822`, `88.68%` ChEMBL structural similarity), sharing the identical `1H-quinazoline-2,4-dione` and `4-(4-fluorobenzoyl)piperidine` pharmacophores.

| Parameter | Butanserin (`CHEMBL1742433`) | Ketanserin (`CHEMBL51`, Comparator) |
| :--- | :--- | :--- |
| **IUPAC Name** | `3-[4-[4-(4-fluorobenzoyl)piperidin-1-yl]butyl]-1H-quinazoline-2,4-dione` | `3-[2-[4-(4-fluorobenzoyl)piperidin-1-yl]ethyl]-1H-quinazoline-2,4-dione` |
| **Identifiers** | CAS `87051-46-5`; CID `65652`; `DB19943`; UNII `4I933V848G`; NCI `C73061`; `DTXSID40236109` | CID `3822`; `FPCCSQOGAWCVBH-UHFFFAOYSA-N` |
| **InChIKey** | `MLDQSYUQSLUEPG-UHFFFAOYSA-N` | `FPCCSQOGAWCVBH-UHFFFAOYSA-N` |
| **Formula / MW** | `C24H26FN3O3` / `423.49 Da` (`31` heavy atoms) | `C22H22FN3O3` / `395.43 Da` (`29` heavy atoms) |
| **Lipophilicity** | `XLogP3 = 3.3` (PubChem); `ALogP = 3.20` (ChEMBL) | `XLogP3 = 2.6` (PubChem); `ALogP = 2.42` (ChEMBL) |
| **TPSA / HBD / HBA** | `69.7 Å²` (PubChem) / `75.17 Å²` (ChEMBL); `1` / `5` | `69.7 Å²` (PubChem) / `75.17 Å²` (ChEMBL); `1` / `5` |
| **Rot. Bonds / QED** | `7` / `0.47` (docking input `0.4678`); `0` Ro5 violations | `5` / `0.67`; `0` Ro5 violations |
| **Clinical Status** | ChEMBL `max_phase = 2.0`; `first_approval = null`; `oral = false`; `0` CT.gov trials; `0` OpenFDA records | ChEMBL `max_phase = 4.0` (ex-US e.g. Sufrexal); `0` OpenFDA records; never FDA-approved |

Adding two methylenes (`C2→C4`) increases lipophilicity by **`+0.70` to `+0.78` logP units** and flexibility by `+2` rotatable bonds—features that lower QED (`0.67→0.47`) and heighten risk for promiscuous basic-amine hERG binding.

---

## 2. Target Novelty, Pharmacology & ROCK2 Docking Audit

### 2.1 PubMed, EuropePMC, ChEMBL & PubChem Novelty
- **Zero ROCK2/ROCK1 evidence:** No PubMed/EuropePMC publication, ChEMBL assay, or PubChem bioassay links either Butanserin (`CHEMBL1742433`) or Ketanserin (`CHEMBL51`) to `ROCK2` (`CHEMBL2973`) or `ROCK1` (`CHEMBL3231`).
- **Extreme literature sparsity:** Only **3 primary PubMed records** exist for Butanserin across all spells/codes (`butanserin`, `butanserine`, `R 53393`, `87051-46-5`): `PMID:6148393` (1984), `PMID:2872314` (1986), and `PMID:2575152` (1989). (EuropePMC also returned `PMID:8282781` [1994] via full-text indexing only; not verified as primary butanserin pharmacology and absent from its abstract.)
- **ChEMBL/PubChem activity records:** Only **2 total records** exist for `CHEMBL1742433`, both **inactive** SARS-CoV-2 VeroE6 CPE assays (`CHEMBL4303835`, doc `CHEMBL4651402`, PubChem `AID 1671498`: `IC50 > 20,000 nM` and `> 19,952.62 nM`). No GPCR, kinase, ADME, or hERG data are deposited.
- **Confirmed primary pharmacology:**
  - *In vivo* noradrenaline lethality antagonism (`PMID:6148393`, rat): **Butanserin `ED50 = 0.014 mg/kg`** vs **prazosin `0.032 mg/kg`** (`2.29×` weaker) vs **ketanserin `4.69 mg/kg`** (`335.0×` weaker); clonidine antidiarrhoeal `ED50 > 5.0 mg/kg`, giving **`α2/α1` selectivity `> 357`**.
  - Pithed rat & `[3H]prazosin`/`[3H]mianserin` binding (`PMID:2872314`): most potent and selective α1-adrenoceptor antagonist among tested drugs (vs ketanserin, ritanserin, `R 56413`, flufylline, fluprofylline), plus 5-HT2 antagonism.
  - Subtype selectivity (`PMID:2575152`): monophasic inhibition of `[3H]prazosin` across rat liver, heart, cortex, and hippocampus (non-discriminating **pan-α1** blocker, akin to prazosin).

### 2.2 Benchmark ROCK2 Inhibitors vs. Docking Pose Sanity Check
Reference human `ROCK2` (`CHEMBL2973`) clinical inhibitors span sub-nM to ~1 μM potency: **netarsudil** (`CHEMBL4594250`, topical ocular only: `Ki = 1–4.2 nM`, `IC50 = 11.2 nM`, `PMID:31330446`), **ripasudil** (`CHEMBL3426621`, `IC50 = 3.8–197 nM`, `Kd = 83 nM`), **belumosudil** (`CHEMBL2005186`, FDA-approved: `Ki = 100–105 nM`, `IC50 = 60–153 nM`, `PMID:40811902`), and **fasudil** (`CHEMBL38380`, `IC50 = 400–1,900 nM`).

Verification against the **human ROCK2 crystal structure PDB `7JNT`** (`2.214 Å`, `O75116`, kinase domain `92–354`) exposes a severe docking artifact:
- **Canonical `7JNT` ATP-site hinge H-bonds (≤3.3 Å):** **`GLU170:O` (`3.01 Å`)** and **`MET172:N` (`2.82–2.93 Å`)**; gatekeeper `MET169`; catalytic `LYS121`; plus `PHE103:N` (`3.20 Å`), `GLY234:O` (`3.08 Å`), `VAL106`, `VAL153`, `ASP133`, `TYR171`, `ASP232`.
- **Butanserin docking contacts (`consensus_kcal = -10.413`, `conf1 = -10.53`, `conf2 = -10.296`, `16` contacts, `4` polar, `max_tanimoto = 0.2125`, `md_verdict = null`):** `ILE98`, `ARG100`, `GLY101`, `ALA102`, `GLY104` (outer P-loop `98–106`), `ALA119`, `LEU123` (β3 rim flanking `LYS121`), `LEU221`, `ALA231`, `ASP232` (DFG edge).
- **Critical defect:** **Zero hinge contacts (`GLU170`, `TYR171`, `MET172`), zero gatekeeper (`MET169`), and zero `LYS121` engagement**, with **no MD validation**. A `-10.41 kcal/mol` score on a flexible, hydrophobic 31-heavy-atom ligand lacking hinge H-bonding is a textbook docking false positive.

---

## 3. Human Oral PK, Metabolism & Free-Concentration Math

**No human PK data exist for Butanserin** (0 CT.gov studies, 0 PK publications). Translation is therefore anchored to **ketanserin (`CHEMBL51`, `88.68%` similar)**, explicitly distinguishing measured ketanserin PK from hypothetical Butanserin scaling:

- **Ketanserin absorption & first-pass (`PMID:2036747`, `PMID:6617728`, `PMID:3161741`, `PMID:3595699`, `PMID:2379381`):** Oral absorption **`> 98%`** (`Tmax = 0.5–2 h`, tablet `0.97–1.1 h`). Absolute oral bioavailability is **`%F ≈ 48–53%`** (range `27–69%`; `52.7%` in elderly, `PMID:3161741`) due to **extensive hepatic first-pass extraction**, *not* poor permeability or UGT/SULT conjugation: the major route is **hepatic ketone reduction to inactive `ketanserin-ol` (`ketanserinol`)**, which is partly re-oxidized to parent drug, prolonging terminal `t1/2` to **`12.4–19.1 h`** (range `12–25 h`; `29.2 h` in mild hypertension; `ketanserinol t1/2 = 21–35 h`). Unchanged renal excretion `< 2–4%`. `Vd = 3–6 L/kg` (up to `18 L/kg`). In cirrhosis (`PMID:2379381`), first-pass extraction drops markedly.
- **Plasma protein binding:** **`94.0 ± 1.8%`** bound (mainly albumin), **`fu = 0.05–0.06`** (`PMID:6617728`, `PMID:2036747`).
- **CNS/BBB penetration:** Robust central penetration — oral ketanserin `40 mg` occupies human cortical `5-HT2A` receptors and blocks systemic psychedelic effects (`PMID:39349427`), and `[18F]altanserin` (`CHEMBL62919`, `72.9%` similar) is a standard brain PET radioligand.

### Free-Concentration (`Cmax,u`) & Cardiac Safety Margin Analysis

| Scenario (Human PO / IV) | Total `Cmax` | `fu` | Unbound `Cmax,u` | `hERG IC50 (110 nM) / Cmax,u` | `Cmax,u / ROCK2 (100 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ketanserin** 40 mg BID SS trough (`PMID:2036747`) | `40 ng/mL` (`101.2 nM`) | `0.05` | **`5.06 nM`** | **`21.7×`** | `0.051×` |
| **Ketanserin** 40 mg BID SS peak (`PMID:2036747`) | `100–140 ng/mL` (`252.9–354.0 nM`) | `0.05` | **`12.6–17.7 nM`** | **`6.2–8.7×`** *(fail <30×)* | `0.13–0.18×` |
| **Ketanserin** 40 mg BID SS elderly (`PMID:3161741`) | `155.1 ng/mL` (`392.2 nM`) | `0.05` | **`19.6 nM`** | **`5.6×`** *(fail <30×)* | `0.20×` |
| **Ketanserin** 40 mg BID SS (`fu=0.06`, `PMID:6617728`) | `140 ng/mL` (`354.0 nM`) | `0.06` | **`21.2 nM`** | **`5.2×`** *(fail <30×)* | `0.21×` |
| **Ketanserin** 40 mg single PO (`PMID:6617728`) | `193 ng/mL` (`488.1 nM`) | `0.06` | **`29.3 nM`** | **`3.8×`** *(fail <30×)* | `0.29×` |
| **Ketanserin** 0.15 mg/kg IV (`PMID:2446080`) | `389 ng/mL` (`983.7 nM`) | `0.05` | **`49.2 nM`** | **`2.2×`** *(fail <30×)* | `0.49×` |
| *Butanserin scaled 40 mg BID (est.†)* | `~120 ng/mL` (`283.4 nM`) | `0.05` | *`~14.2 nM`* | *N/A (likely ≤ ketanserin)* | *`0.14×` (unachievable due to α1)* |
| *Butanserin α1-ceiling 0.5–1 mg PO (est.†)* | `~1.5–3 ng/mL` (`3.5–7.1 nM`) | `0.05` | *`~0.18–0.35 nM`* | *N/A* | *`0.002–0.004×`* |

*†Order-of-magnitude hypothetical scaling assuming ketanserin-like `%F` and `fu` (MW `423.49`); NOT measured human PK.* **Key takeaway:** Because Butanserin is `335×` more potent at α1 than ketanserin (`2.3×` vs prazosin), tolerable human doses would be capped near `≤ 0.5–1 mg/day`, delivering sub-nanomolar `Cmax,u` (`< 0.4 nM`)—**250–500× below** a `100 nM` belumosudil-like ROCK2 target!

---

## 4. Clinical Safety, Cardiac Ion-Channel & Off-Target Liability Profile

| Safety / Off-Target Domain | Evidence & Quantitative Metrics | Citation / Source | Risk Level |
| :--- | :--- | :--- | :--- |
| **Pan-α1 Blockade / Hypotension** | Butanserin `ED50 = 0.014 mg/kg` (vs prazosin `0.032`, ketanserin `4.69`), `α2/α1 > 357`; monophasic rat pan-α1 binding | `PMID:6148393`, `2872314`, `2575152` | **CRITICAL** |
| **hERG (`KCNH2`) Blockade** | Butanserin: untested. Ketanserin (`88.7%` sim): WT HEK293 **`IC50 = 0.11 μM`** (open-channel pore/S6); oocyte `0.38 ± 0.04 μM` (`Y652A` `72×` loss); membrane/cell `AC50 = 1.77–3.55 μM` | `PMID:18574455`, `18690396`, `37468498`; `CHEMBL240`; `AID 1961785`, `588834`, `1671200`, `2284432` | **CRITICAL** (margin `5.2–8.7×`) |
| **Clinical QTc Prolongation** | Ketanserin: single 40 mg `+35 ms`; chronic 20–40 mg BID **`+45–46 ms`**; 167 mg/d up to **`+80 ms`**; healthy 40 mg BID ×3d `+29 ± 7 ms`; RCT `n=221`: `30%` had `ΔQTc > 30 ms` vs `8%` placebo | `PMID:3050936`, `2722900`, `2648788`, `3325090`, `1983424` | **CRITICAL** |
| **Proarrhythmia / Mortality** | Blinded female rabbit heart flags ketanserin proarrhythmic. **PACK RCT (`n=3,899`)**: ketanserin + K⁺-losing diuretics **`RR = 2.44` (`P = 0.007`)** excess mortality | `PMID:12716112`, `2676253`, `9546928` | **CRITICAL** |
| **DILI / Cytotoxicity** | No human DILI database record for Butanserin. Ketanserin Tox21 HepG2 cytotoxicity `AC50 = 16.20 μM` (40 h) | `AID 2283888` | **MODERATE / DATA GAP** |
| **CYP Inhibition / DDI** | Ketanserin: **CYP2D6** `AC50 = 4.36–5.94 μM`; **CYP2C19** `2.51 μM`; **CYP2C9** `3.98 μM`; **CYP3A4** `19.95 μM`; **CYP1A2** `39.81 μM` | `AID 1645840`, `1671196`, `2284394`; `CHEMBL3622`, `3397`, `340`, `3356` | **LOW–MODERATE** (at nM) |
| **GPCR / Monoamine Off-Targets** | Ketanserin: `5-HT2A Ki = 0.23–1.3 nM`, `H1 Ki = 2.0 nM`, `D4 Ki = 3.5 nM`, `5-HT2C Ki = 43.7–100 nM`, `5-HT2B Ki = 180 nM`, **`VMAT2 Ki = 77–353 nM`** (cryo-EM structure) | `CHEMBL224`, `231`, `219`, `225`, `1833`, `1893`; `PMID:38081299` | **HIGH** (sedation, hypotension, CNS) |
| **Carcinog. / Repro / Black Box** | No regulatory black-box label (`OpenFDA = 0` for both); no Butanserin GLP carcinogenicity/Ames/reproductive tox data published | `CHEMBL1742433`, `CHEMBL51`, OpenFDA | **DATA GAP** |

*Note on direct Butanserin hERG risk:* Higher lipophilicity (`+0.78 ALogP`) and the longer flexible C4 basic-amine linker on the identical `4-fluorobenzoylpiperidine` motif typically maintain or exacerbate hERG channel affinity; **absence of direct hERG data does not exonerate Butanserin—class liability compels rejection**.

---

## 5. Regimen Fit, Delivery Assessment & Commercial Access

- **Regimen fit:** **`REJECTED_CLINICAL_SAFETY`**. Neither chronic daily nor intermittent pulse dosing is justifiable: even brief single doses of ketanserin (`40 mg PO`) prolonged QTc by `+35 ms` at `2 h` (`PMID:3050936`), and Butanserin's extreme α1 potency (`0.014 mg/kg` rat) risks acute syncope/falls in older adults.
- **Delivery check:** Phytosomal, liposomal, or sublingual formulations would be **futile and hazardous**. Oral absorption of the quinazolinedione analog class is already **`> 98%`**; bypassing hepatic first-pass ketone reduction would *increase* peak free `Cmax,u` and directly worsen α1 collapse and hERG/QTc toxicity.
- **Commercial / OTC access:** CAS **`87051-46-5`** (`57` PubChem SIDs, `253` linked patents including recent `US-2025/2026` applications). **Not marketed as a medicine, no generic, no OTC supplement.** Available strictly as a research chemical (PubChem vendor synonyms: `HY-105798`, `CS-0026665`, `T25185`, `DA-61953`, `A58730`).
- **Bottom line for OpenAgingLab:** **Do not advance** to MD, SPR, or kinase testing. Prioritize clinically validated, hinge-binding, low-hERG ROCK2 scaffolds instead.

---

## 6. Key Verified References & Identifiers

- **Primary Butanserin:** `PMID:6148393` (Megens & Niemegeers 1984); `PMID:2872314` (Korstanje et al. 1986); `PMID:2575152` (Hanft et al. 1989); `CHEMBL1742433`; `CHEMBL4651402`; CID `65652`; `DB19943`; CAS `87051-46-5`; `AID 1671498`.
- **Ketanserin PK, hERG & Safety:** `PMID:2036747` (Persson et al. 1991); `PMID:6617728` (1983); `PMID:3161741` (Kurowski 1985); `PMID:3595699` (1987); `PMID:2379381` (Lebrec et al. 1990); `PMID:2446080` (1987); `PMID:18574455` (Tang et al. 2008); `PMID:18690396` (Tu et al. 2008); `PMID:3050936` (Cameron et al. 1988); `PMID:2722900` (Stott et al. 1989); `PMID:2648788` (Zehender et al. 1989); `PMID:12716112` (2003); `PMID:2676253` (1989); `PMID:9546928` (PACK 1996); `PMID:38081299` (2024); `PMID:39349427` (2024); `PMID:37468498` (`AID 1961785`); `CHEMBL51`; CID `3822`.
- **ROCK2 Structure & Benchmarks:** UniProt `O75116`; PDB `7JNT` (`2.214 Å`), `6ED6`, `4WOT`; `CHEMBL2973`; `CHEMBL4594250`; `CHEMBL3426621`; `CHEMBL2005186`; `CHEMBL38380`; `PMID:31330446`; `PMID:40811902`.