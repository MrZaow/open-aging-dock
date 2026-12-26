<!-- task_key=deep_red_team:15pgdh_CHEMBL17809:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL17809` (`CHEMBL17809`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD⁺] (`15-PGDH` / `HPGD` / `PGDH1` / `SDR36C1`, `CHEMBL1293255`, UniProt `P15428`)  
**Compound:** `1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide` (`CHEMBL17809`, InChIKey `QYDVDPFQULSOPV-UHFFFAOYSA-N`, `C17H13F3N2O3S`)  
**SMILES:** `O=S(=O)(Nc1cccc(OCc2cnc3ccccc3c2)c1)C(F)(F)F`  
**Verdict:** **`DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`)  
**Docking / MD Baseline:** Consensus `-10.317 kcal/mol`, `STABLE_BINDER`, RMSD mean `2.593 Å`, interaction `-19.65 kcal/mol`, max Tanimoto `0.2432` (vs known 15-PGDH set), QED `0.7222` (`0.72` in ChEMBL), Ro5 `0` violations.

> **Executive Red-Team Rebuttal:** Round 1 characterized `CHEMBL17809` as a clean catalog binder with an inactive CysLT1 screen. Multi-source auditing refutes that framing on four counts: (1) it is a **1989 Wyeth-Ayerst leukotriene antagonist analog** (`PMID:2498516`, `CHEMBL1124479`), **not** an uncharacterized catalog hit; (2) its **quinolin-2-yl regioisomer** is **ritolukast (`Wy-48,252`, `CHEMBL17344`, CAS `111974-60-8`, Tanimoto `0.6852`—just `0.015` below the `0.70` filter!)**, a discontinued Phase 2 CysLT1 antagonist (`Ki = 35 nM`) that also inhibits **PGE2 synthesis (`IC50 = 4.3 µM`)**, directly opposing 15-PGDH pharmacology; (3) the acidic **aryl triflamide** (`pKa ≈ 4.0–4.5`, `ALogP = 4.08`) is a recognized **protonophoric mitochondrial uncoupler / DILI liability**; and (4) **zero biochemical 15-PGDH potency data** exist while active 15-PGDH method-of-use patents (`US9790233B2`, Stanford `WO2020252146A1` family) constrain commercial aging deployment.

---

## 1. Compound Identity, Physicochemistry & Structural Verification

| Property / ID | Value (Source) | Medicinal Chemistry Assessment |
| :--- | :--- | :--- |
| ChEMBL / Formula / MW | `CHEMBL17809` / `C17H13F3N2O3S` / `382.36 Da` | Good lead-like MW; `26` heavy atoms, `3` aromatic rings |
| InChIKey / Phase | `QYDVDPFQULSOPV-UHFFFAOYSA-N` / `Catalog` (`max_phase = null`) | PubChem returned HTTP 429 on pre-fetch & retry (no CID asserted) |
| `ALogP` / `PSA` / `QED` | `4.08` / `68.29 Å²` / `0.72` (`0.7222` pipeline) | Lipophilic acid; `HBA = 4`, `HBD = 1`, `RTB = 5`, NP-likeness `-1.31` |
| Acidic motif (`pKa` est.) | Aryl triflamide (`-NHSO2CF3`, `pKa ≈ 4.0–4.5`, ref. triflanilide) | >99% ionized (anionic) at pH 7.4; drives high PPB & low passive permeability |
| Structural Alerts | ChEMBL MLSMR `Hetero_hetero` (`alert_id: 1064`, `*[N,S,O]-&!@[N,S,O][#6]`) | Triggered by `N–S` sulfonamide bond (benign itself); however, **non-PAINS ≠ non-toxic** |
| Primary ChEMBL Data | `CHEMBL685980` (`CHEMBL1124479`, `PMID:2498516`): `-3.0%` inh. LTD4 bronchoconstriction at `25 mg/kg` i.d. (guinea pig) | **Only 1 activity record** in ChEMBL; **0 nM records on `CHEMBL1293255`**; **0 AMES/hERG/CYP/DILI assays** |

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No active composition-of-matter (CoM) patent blocks `CHEMBL17809` itself because it is **1989 public-domain prior art** (`Musser JH et al., J. Med. Chem. 1989, 32:1176–1183`, `PMID:2498516`, `DOI:10.1021/jm00126a006`). However, **active target/indication method-of-use (MoU) patents** for 15-PGDH inhibition in regeneration and aging create **material FTO exposure** (requiring formal counsel claim-charting before commercialization).

| Patent / Prior Art | Assignee / Authors | Legal Status (Verified) | Structural / Claim Relevance | FTO Risk Rating |
| :--- | :--- | :--- | :--- | :--- |
| `PMID:2498516` (`J. Med. Chem. 1989`) | Wyeth-Ayerst (Musser et al.) | Published prior art (1989); 1980s CoM expired | Discloses `CHEMBL17809` explicitly as LTD4 analog series | **GREEN** (no active CoM) |
| `WO1991006539A1` | Various (cites `Wy-48,252`) | Expired | Benchmark reference only (PLA2/LOX series) | **GREEN** |
| `ES2425746T3` / `RU2416601C2` | Indexed aryl-quinoline triflamide filings | Disclosed `7-Cl-quinolin-2-ylmethoxy` dihydrochromen triflamide | Structurally distinct core (`3,4-dihydrochromen` vs simple *m*-phenyl) | **GREEN–LOW** |
| `WO2013158649A1` → **`US9790233B2`** | Case Western Reserve Univ., UKRF, UT System (licensed via Rodeo) | PCT ceased; **`US9790233B2` ACTIVE** (granted Oct 17, 2017; est. expiry **Apr 16, 2033**) | *Compositions and methods of modulating 15-PGDH activity* (thienopyridine/thiophene/sulfonyl scaffolds; broad MoU scrutiny) | **YELLOW–AMBER** (MoU claim check) |
| `WO2020160151A1` | 15-PGDH inhibitor filing | Published 2020 (check national phases) | Nitrogen-fused bicyclic/quinoline 15-PGDH inhibitors | **YELLOW** |
| `WO2020252146A1` (+ US/EP national phase) | Stanford Univ. (Blau, Palla, Ho; licensed incl. Epirium) | PCT ceased post-entry; **regional family active** | *Methods of rejuvenating aged tissue by inhibiting 15-PGDH* (direct aging/sarcopenia MoU overlap!) | **AMBER–HIGH** (indication MoU) |

**Clinical Competitive Context (ClinicalTrials.gov v2):** Oral 15-PGDH inhibitor **`MF-300`** (Epirium Bio) has **completed Phase 1** (`NCT07613684`, `n = 100`, Dec 2024–Oct 2025, SAD/MAD) and is registered for **Phase 2b age-related sarcopenia** (`NCT07921420`, `n = 225` est., `NOT_YET_RECRUITING`). Benchmark chemical probes achieve **sub-nanomolar potency**: `SW033291` (`Ki ≈ 0.1 nM`, `IC50 ≈ 1.5 nM`, `PMID:26068857`), induced-fit series (`PMID:36774348`), and 2025 ChEMBL leads `CHEMBL6151495` / `CHEMBL6170291` (`IC50 = 0.05 nM`, `pChEMBL = 10.30`, `CHEMBL6115043` / `PMID:40104792`). By contrast, `CHEMBL17809` has **zero** experimental 15-PGDH activity and zero clinical trials (`ritolukast`/`Wy-48252`: `0` trials on CT.gov).

---

## 3. ChEMBL Close-Analog Selectivity & SAR Audit

A strict `≥ 0.70` Tanimoto screen retrieves only **3 molecules** (including `CHEMBL17809`), missing **two high-risk analogs** at `0.66–0.69` Tanimoto—including a **Phase 2 clinical drug regioisomer**!

| ChEMBL ID (Name) | Tanimoto | Scaffold Delta vs `CHEMBL17809` | MW / `ALogP` / `PSA` | Verified Bioactivities (`Document`) | Selectivity / Mechanism Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL17809` | `1.000` | *m*-(quinolin-**3**-ylmethoxy)Ph triflamide | `382.36` / `4.08` / `68.29` | CysLT (`CHEMBL2094254`): `-3.0%` inh. at `25 mg/kg` i.d. (`CHEMBL1124479`) | Single *in vivo* point; no binding `Ki` |
| `CHEMBL277748` | `0.740` | Naphthalen-2-ylmethoxy (no ring N) | `381.38` / `4.68` / `55.40` | CysLT: `-63.0%` inh. at `25 mg/kg` i.d. (`CHEMBL1124479`) | Apparent bronchoconstriction potentiation/noise |
| `CHEMBL17774` | `0.731` | **Quinoxalin-2-ylmethoxy** (adds N1) | `383.35` / `3.47` / `81.18` | CysLT: **`96%` i.d. / `97%` p.o.** LTD4; **`78%` i.d. / `23%` p.o.** OVA at `25 mg/kg` (`CHEMBL1124479`) | **HIGH:** 1 N-atom restores potent CysLT1 |
| **`CHEMBL17344`** (`RITOLUKAST`, `Wy-48,252`, `CID 60539`) | **`0.685`** | **Quinolin-2-ylmethoxy** (regioisomer; Phase 2) | `382.36` / `4.08` / `68.29` | **CysLT1 `Ki = 35 nM`** (`pChEMBL 7.46`, `pKB = 7.7–7.8`, `Kd = 23.99 nM`); **`5-LO` `IC50 = 2.0–4.6 µM`**; **`COX` `IC50 = 3.3–9.1 µM`**; **`LTC4` `IC50 = 4.4 µM`**; **`PGE2` synth `IC50 = 4.3 µM`** (`CHEMBL1124479`, `1124940`, `1125472`, `1124744`, `1125922`, `1129361`) | **CRITICAL:** Regioisomer suppresses **PGE2** (counteracts 15-PGDH!) & hits CysLT1/5-LO/COX |
| `CHEMBL17868` | `0.661` | Benzothiazol-2-ylmethoxy | `388.39` / `4.14` / `68.29` | CysLT: **`94%` i.d.** LTD4; `2%` p.o. OVA (`CHEMBL1124479`) | Poor p.o. vs i.d. separation / PK gap |
| `CHEMBL17937` (`Wy-48,090` series) | `0.550` | 7-(quinolin-2-ylmethoxy)-2-naphthyl | `432.42` / `5.23` / `68.29` | CysLT `99%` i.d. (`pKB 7.04`); **`5-LO IC50 = 230 nM`**; `COX IC50 = 11.9 µM` (`CHEMBL1124479`) | **Sub-µM 5-LO liability** in series |
| `CHEMBL184558` | `0.544` | *m*-(`CF3O`)-`N`-(quinolin-3-ylmethyl)aniline | `318.30` / `4.75` / `34.15` | `mGluR2` `ED50 = 5.2 µM` (`40%` potentiation, `CHEMBL1137892`) | Weak CNS GPCR flag on 3-quinolyl motif |

**Docking / Structural Biology Critique (PDB `2GDZ`, 1.65 Å):** `CHEMBL17809`'s contact list (`ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`) occupies the hydrophobic substrate tunnel (`Ile190/Leu191/Ile194/Ile210`) near `Gln148`, **without confirmed direct H-bonding to the canonical SDR catalytic triad (`Ser138–Tyr151–Lys155`)** or `Phe185` induced-fit closure (`PMID:36774348`). Docking scores (`-10.317 kcal/mol`) for lipophilic anions (`ALogP = 4.08`, `-SO2CF3`) can be artificially inflated by desolvation/electrostatic terms; **X-ray or SPR/enzymatic IC50 confirmation is mandatory.**

**Why `-3%` Guinea-Pig LTD4 Does Not Clear Off-Target Risk:** The single historical `25 mg/kg` i.d. readout (`CHEMBL1124479`, `PMID:2498516`) cannot distinguish true CysLT1 receptor inactivity from low duodenal dissolution/absorption, rapid hepatic clearance, or **5-LO / COX / PGE2-synthesis** inhibition. Because `CHEMBL17344` (`Wy-48,252`, `PMID:2454830`, `PMID:2780767`, `PMID:3399681`) inhibits **PGE2 synthesis (`IC50 = 4.3 µM`)**, any `CHEMBL17809` COX/mPGES-1 cross-activity would **self-antagonize** 15-PGDH-mediated PGE2 elevation.

---

## 4. Toxicity, Reactive Metabolites, Assay Interference & PK / `Cmax,u` Audit

### Liability Matrix

| Liability Domain | Evidence / Risk Basis | Severity | Required Counter-Screen / Mitigation |
| :--- | :--- | :--- | :--- |
| **Mitochondrial uncoupling / DILI** | Lipophilic acidic aryl triflamides (`pKa ≈ 4.0–4.5`, `ALogP = 4.08`) act as classic **protonophoric OXPHOS uncouplers** (`PMID:8388210`, McCracken 1993; `PMID:31774672`, Zhang 2019), driving ATP collapse & intrinsic DILI | **HIGH** | Seahorse OCR (isolated mitochondria/HepG2) + galactose vs glucose cytotoxicity + HepG2/PHH viability (`IC50 ≥ 30 µM`) |
| **Reactive metabolites / PFAS persistence** | `O`-debenzylation → `N-(3-hydroxyphenyl)triflamide` (*m*-aminophenol analog, potential quinone-imine bioactivation) + quinolin-3-ylmethanol/aldehyde; `–SO2CF3` resists CYP cleavage (metabolic/PFAS persistence) | **MODERATE–HIGH** | HLM/hepatocyte MetID + GSH/KCN trapping; avoid *o/p*-OH oxidation motifs |
| **hERG / QT prolongation** | Acidic charge mitigates classic basic-amine hERG binding, but `ALogP = 4.08` + `3` aromatic rings + quinoline still pose cardiac ion-channel risk; zero experimental data | **MODERATE** | Manual/QPatch hERG (`IC50 ≥ 30× Cmax,u`), Nav1.5/Cav1.2 panel |
| **AMES / Genotoxicity** | No classic DNA-alkylating alert (no primary aromatic amine unless sulfonamide hydrolyzes); **zero AMES data** | **LOW–MOD** | 5-strain Ames (±S9) + in-vitro micronucleus before IND |
| **Assay interference / Aggregation** | Non-PAINS, but lipophilic mono-anion (`ALogP 4.08`, flat tricyclic-like span) can form colloidal aggregates or quench fluorescence in NAD⁺/NADH (`340 nm`) assays | **MODERATE** | Detergent-shift (`0.01%` Triton X-100) + orthogonal LC-MS 15-PGDH PGE2/15-keto-PGE2 readout + DLS |
| **CYP / DDI & Class Warnings** | Quinoline + acidic LTRA benchmark **montelukast** (FDA label: `>99%` PPB; CYP3A4/2C8/2C9 substrate; boxed neuropsychiatric warning) | **MODERATE** | CYP1A2/2C8/2C9/2C19/2D6/3A4 inhibition + TDI; BBB/neuropsych check |
| **On-target chronic aging safety** | **15-PGDH (`HPGD`) is a tumor suppressor** lost in CRC, HCC, lung & cervical cancers (`PMID:40708835`, `PMID:42528719`, `PMID:26068857`); chronic systemic PGE2 elevation risks GI neoplasia | **HIGH (Class)** | **Pulsed / intermittent** or tissue-targeted dosing vs chronic daily exposure; colon polyp surveillance in long-term tox |

### PK & Explicit Free-Concentration (`Cmax,u`) Margin Math

No human PK exists for `CHEMBL17809`. For its Phase 2 regioisomer `CHEMBL17344` (`Wy-48,252`), ChEMBL (`CHEMBL1125472`, `PMID:1635053`) reports wide preclinical variance (`F = 49–102%`, `T1/2 = 0.5–17.7 h`), and secondary literature reports a **short ~2 h human oral half-life** with extensive Phase-II conjugation (consistent with its discontinuation in favor of longer-acting LTRAs). By analogy to montelukast (`>99%` PPB, FDA label) and acidic sulfonamides (`pKa ≈ 4.0–4.5`, `ALogP = 4.08`), predicted human **`f_u ≈ 0.005–0.01`** (`99.0–99.5%` bound). Converting MW `382.36 g/mol` (`1 µM = 382.4 ng/mL`):

| Scenario (`Cmax,total`) | Assumed `f_u` | `Cmax,u` (nM) | Required 15-PGDH `IC50` for `Cmax,u/IC50 ≥ 3` | Margin vs Ritolukast CysLT1 (`35 nM`) | Margin vs `Wy-48,090` 5-LO (`230 nM`) | Margin vs `PGE2`-synth (`4,300 nM`) | Min hERG `IC50` (`≥30× Cmax,u`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0.1 µM` (`38.2 ng/mL`) | `0.010` | `1.0 nM` | `≤ 0.33 nM` | `35×` | `230×` | `4,300×` | `≥ 0.03 µM` |
| `1.0 µM` (`382 ng/mL`) | `0.005` | `5.0 nM` | `≤ 1.7 nM` | `7.0×` (tight) | `46×` | `860×` | `≥ 0.15 µM` |
| `1.0 µM` (`382 ng/mL`) | `0.010` | `10.0 nM` | `≤ 3.3 nM` | **`3.5×` (FAIL)** | `23×` | `430×` | `≥ 0.30 µM` |
| `10.0 µM` (`3,824 ng/mL`) | `0.010` | `100.0 nM` | `≤ 33 nM` | **`0.35×` (FAIL)** | **`2.3×` (FAIL)** | `43×` (local GI <10×) | `≥ 3.0 µM` |

**Key Translational Takeaway:** With `f_u ≈ 0.005–0.01`, achieving 3× unbound target coverage at a realistic oral `Cmax = 1 µM` demands **low single-digit nanomolar 15-PGDH potency (`IC50 ≤ 1.7–3.3 nM`)**—comparable to `SW033291` (`PMID:26068857`)—while maintaining **clean separation from protonophoric uncoupling** (typically `1–20 µM` total), **PGE2-synthesis suppression**, and **CysLT1/5-LO** activity.

---

## 5. Recommended De-Risking Gate (Go / No-Go Criteria)

1. **Primary orthogonal 15-PGDH assay (`P15428`)**: Measure biochemical `IC50` (±`0.01%` Triton X-100) via **LC-MS PGE2→15-keto-PGE2** alongside NADH fluorescence; **abort if `IC50 > 100 nM` or detergent-shifted >3×**.
2. **Lipid-mediator selectivity panel**: Human `CysLT1` radioligand binding, `5-LO`, `COX-1/2`, and **cellular PGE2 synthesis** (LPS/zymosan macrophages); **require >100× selectivity** and zero suppression of PGE2 output.
3. **Triflamide tox & PK package**: Seahorse mitochondrial uncoupling (OCR), HepG2 gal/glu ratio, PPB (`f_u` exact), HLM/hepatocyte `t1/2` + GSH trapping, and hERG; **replace `-NHSO2CF3` with less acidic/non-PFAS isosteres** (acyl sulfonamide, tetrazole, sulfonylurea, or neutral H-bond acceptor) if uncoupling or low `f_u` persists.
4. **IP / Strategy**: Conduct formal national-phase claim-charting on **`US9790233B2`** and **`WO2020252146A1` family** prior to any translational investment; design **pulsed dosing** (not chronic daily) to respect 15-PGDH tumor-suppressor biology (`PMID:40608981`, `PMID:41308124`, `PMID:43176735`).