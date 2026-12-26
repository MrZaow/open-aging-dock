<!-- task_key=deep_red_team:nlrp3_BROAD_04290:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Review: Tecovirimat (`nlrp3_BROAD_04290`) — NLRP3 Inflammasome

**Verdict:** `DOWNGRADE_RISK` *(prior: `PROMISING_NOVEL`, R1)*
**Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`) — NACHT domain docking (`-9.43 kcal/mol`; **no MD**, `md_verdict: null`)
**Candidate:** Tecovirimat / ST-246 / SIGA-246 / TPOXX (`CHEMBL1257073`, free base `C19H15F3N2O3`, MW `376.33 g/mol`, CAS `869572-92-9`, InChIKey `CSKDFZIMJXRJGH-VWLPUNTISA-N`; commercial monohydrate `CHEMBL5315121`, MW `394.35 g/mol`, CAS `1162664-19-8`)
**Key Properties:** Phase 4 (FDA-approved July 13, 2018; NDA `208627` capsules, NDA `214518` IV), oral, ALogP `2.40` (cLogP `~2.94`), TPSA `66.48 Å²`, HBD `1`, HBA `3`, RotB `2`, QED `0.6368`, Ro5 violations `0`, BCS Class II (aqueous solubility `1.6–4.0 µg/mL`, pH 1.2–6.8, 37 °C; pKa `~7.77`).

---

## Executive Summary

Tecovirimat is a safe *acute-use* (14–28 day) orthopoxvirus VP37/OPG057 inhibitor (`CHEMBL5308522`; Vaccinia Copenhagen `IC50 = 2.66 nM`, `CHEMBL4296170`) with **zero experimental NLRP3 validation** and **zero prior-art NLRP3/aging IP**, meaning repurposing novelty is genuine. However, this Tier 6 audit **downgrades** `nlrp3_BROAD_04290` from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`** due to five converging translational liabilities:

1. **Collapsed *unbound* canine seizure margin:** Accounting for species plasma protein binding (human `f_u = 0.20` [77–82% bound] vs. dog `f_u = 0.10` [90% bound]), the dog `100 mg/kg` Day 1 severe-toxicity threshold (`5,575 ng/mL`, study `246-TX-014`) shrinks from `2.5–2.7×` *total* to **`1.26–1.32×` *unbound*** relative to human mean `Cmax,u` (`1.12–1.17 µM`) — and **`0.62×`** vs. the maximum observed individual human `Cmax,u` (`892 ng/mL` = `2.37 µM`, `SIGA-246-008`). Frank EEG-confirmed tonic-clonic seizures (`300 mg/kg`) occur at only **`3.15–3.73×`** mean human `Cmax,u`.
2. **Absent chronic toxicology & carcinogenicity package:** No pivotal `>3-month` repeat-dose tox studies exist, and rodent carcinogenicity bioassays were waived under ICH S1A strictly for a **14-day acute indication**. Human safety stops at **28 days** (`NCT04971109`).
3. **Active Orange Book polymorph/formulation patents through 2031–2032:** Although foundational genus/compound patents (`WO2004112718`, `EP1638938`, `US8124643`) **expired June 18, 2024**, SIGA retains live US Orange Book patents on commercial **Form I monohydrate**, particle-size oral unit doses, and IV liquid formulations until **March 2031–August 2032** (`US9339466`, `US12433868`, `US11890270`, `US10576165`), creating substantial near-term commercial FTO friction without polymorph design-around or licensing.
4. **Tight target-engagement potency ceiling:** Without dose escalation, sustained NLRP3 engagement (`≥70%` peak / `≥50%` trough) at 600 mg BID requires **`IC50 ≤ 0.37–0.50 µM`**, unverified for a `Tanimoto = 0.225` docking hit lacking MD stability (`md_verdict: null`).
5. **Chronic PK/DDI/alert burden:** Twice-daily fed dosing (`+39%` AUC with fat-containing meal), weak `CYP3A4`/`CYP2B6` induction + `CYP2C8`/`CYP2C19` inhibition (repaglinide hypoglycemia warning; midazolam AUC `−32%`), and `acylhydrazide` (`Hetero_hetero`) metabolic hydrolysis liability (`M4`, `M5`, `TFMBA`).

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

Comprehensive searches across patent literature, FDA Orange Book listings (NDA `208627` / `214518`), EMA regulatory docs, and EuropePMC (`PMID:36146675`) establish a **split IP landscape**: the *naked molecule* and *NLRP3 indication* are unblocked, but *commercial Form I drug product* is blocked in the US through **2031–2032**.

| Patent / Pub. | Assignee / Status | Scope / Claims | Key Dates (Exp.) | FTO Impact on NLRP3 Repurposing |
| :--- | :--- | :--- | :--- | :--- |
| `WO2004112718` / `EP1638938` / `US8124643` | SIGA Technologies (**Expired**) | Foundational ST-246 genus, compositions, orthopoxvirus treatment | **Expired June 18, 2024** | **No block** on naked chemical entity or non-viral repurposing |
| `US7737168` | SIGA Technologies (**Active**, Orange Book) | Method-of-use for orthopoxvirus infections (Hatch-Waxman PTE, Docket `FDA-2019-E-3183`, 4,601-day review) | **Sept 4, 2031** | **Low direct risk** — claims limited to orthopoxvirus use, not NLRP3/inflammaging |
| `US9339466` (`WO2011119698` / `PCT/US2011/029576`) | SIGA Technologies (**Active**, Orange Book DS/DP) | Crystalline **polymorphs Forms I–VI** of ST-246 & preparation (`CN105111131A`; EP/JP filings) | **Mar 23, 2031** | **HIGH RISK** — blocks commercial use of approved Form I monohydrate API/tablets |
| `US12433868` | SIGA Technologies (**Active**, Orange Book DP/DS) | Polymorphic forms / oral dosage formulations of ST-246 | **Mar 23, 2031** | **HIGH RISK** — reinforces US Form I oral product barrier |
| `US10576165` | SIGA Technologies (**Active**, Orange Book) | Solubilized liquid / IV formulations of ST-246 (SBECD) | **Aug 2, 2031** | Blocks commercial IV liquid formulation (non-essential for oral aging use) |
| `US11890270` | SIGA Technologies (**Active**, Orange Book) | Form I oral unit doses (particle size `D90` limits) & methods | **Aug 8, 2032** | **HIGH RISK** — extends oral commercial Form I formulation barrier to 2032 |
| NLRP3 / Aging Method-of-Use | **None found** | Patents citing `tecovirimat`/`ST-246` + `NLRP3`, pyroptosis, Alzheimer's, Parkinson's, gout, NASH, atherosclerosis | N/A | **Open white space** — patentable repurposing MoU if wet-lab activity confirmed |

**Prior-Art Novelty:** EuropePMC returned only `11` hits for `tecovirimat AND NLRP3` and `3` for `"ST-246" AND NLRP3` — all viral/mpox pathogenesis reviews or unrelated combination discussions (e.g., `PMID:38148355`, `PMID:39988865`, `PMID:41798865`). **Zero** direct NLRP3 binding, ASC-speck, caspase-1, or IL-1β inhibition papers or patents exist. **Design-around note:** Because `US8124643` expired in 2024, an amorphous solid dispersion (ASD), co-crystal, alternate non-claimed polymorph, or novel analog (`Tanimoto ≥ 0.7` SAR scaffold) could sidestep Form I patents — though any commercial path using TPOXX capsules in the US requires Bolar exemption (35 U.S.C. §271(e)(1)) for trials and waits until **Aug 2032** (or SIGA license) for launch.

---

## 2. ChEMBL Close-Analog Selectivity (`≥0.70` Tanimoto), SAR & Structural Alerts

ChEMBL similarity search (`≥70%` Tanimoto vs. tecovirimat SMILES) retrieved **13 molecules** (**4** at `100%` — `CHEMBL5315121`, `CHEMBL1257073`, `CHEMBL485653`, `CHEMBL221054`; **9** analogs at `72.7–75.0%` — `CHEMBL375768` [75.0%], `CHEMBL1716233`/`CHEMBL1707970`/`CHEMBL376645`/`CHEMBL220610` [74.4%], `CHEMBL1894234`/`CHEMBL1543236`/`CHEMBL220150`/`CHEMBL219690` [72.7%]) spanning **624 bioactivity records**:

- **NLRP3 (`CHEMBL1741208`) Hits:** **`0 / 624`** records across parent and all analogs. By contrast, benchmark NLRP3 inhibitors in ChEMBL include `CY-09` (`CHEMBL488823`, `IC50 = 2,400 nM`, pChEMBL `5.62`) and `dapansutrile` (`CHEMBL3989943`, `IC50 = 1,000 nM`, pChEMBL `6.00`); canonical sulfonylurea `MCC950` (`CHEMBL4288808`) achieves `IC50 ≈ 7.5–14.3 nM` in macrophages (literature).
- **Off-Target Selectivity (Human Single Proteins):** **`0` active confirmed human single-protein targets.** PubChem BioAssay qHTS entries imported into ChEMBL (`doc=CHEMBL1201862`) for `p-Br`, `p-Cl`, and `p-Me` analogs (`CHEMBL1707970`, `CHEMBL1716233`, `CHEMBL1543236`, `CHEMBL1894234`) show strictly *inactive* or *inconclusive* flags: `CHEMBL1741209` (ATAD5, inconclusive `4.1–29.1 µM`), `CHEMBL3577` (ALDH1A1, inconclusive `39.8 µM`), `CHEMBL1075094` (Nrf2, inconclusive `20.6 µM`), `CHEMBL1293258` (TGF-β, inconclusive `5.6 µM`), `CHEMBL1795085` (ATXN, inconclusive `11.2 µM`), `CHEMBL1784` (GLP-1R, inconclusive `15.8 µM`), `CHEMBL4377` (gsp, inconclusive `7.1 µM`), `CHEMBL1075138` (TDP1, inconclusive `25.9 µM`), `CHEMBL5391` (Pol ι, inactive `89.1 µM`), `CHEMBL1793` (PTHR1, inactive `22.4–35.5 µM`), `CHEMBL395` (TGF-β cytotox, inactive `4.5 µM`), `CHEMBL5619` (APE1, inactive). Direct tecovirimat profiling confirms clean host margins: HFF `CC50 > 100 µM` (`CHEMBL614071`), HEK293 `CC50 > 20 µM` (`CHEMBL614818`), Vero `CC50 > 266 µM` (`CHEMBL391`), RBC `HC10 > 20 µM` (`CHEMBL4296518`), HDAC6 inactive (`-23.6%`/`3.0%`, `CHEMBL1865`), SARS-CoV-2 3CL-Pro `19.4%` at `20 µM` (`CHEMBL4523582`), and CO-ADD antibacterial/antifungal `MIC > 20 µM`. *(Note: PubChem REST PUG returned `HTTP 429` both pre-fetched and live; active AIDs outside ChEMBL could not be directly enumerated. Also note a ChEMBL curation swap in `CHEMBL1257073` 400 mg/day Day 21 PK records where `AUC` and `Cmax` labels are inverted.)*
- **Docking / Pocket Plausibility & Structural Alerts:** Docked residues (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PRO352_A, THR439_A`) map canonically onto the **MCC950 allosteric NACHT cleft** (PDB `7ALV`, `7PZC`, `8EJ4`, `8WSM`). The `acylhydrazide` (`-C(=O)-NH-N<`) could plausibly mimic the central urea/oxadiazolone H-bond bridge to `ALA228` and `ARG578` while the rigid bicyclo[2.2.2]octene/cyclopropane cage fills the hydrophobic pocket (`ILE411`, `PRO352`, `PHE410`). However, **without MD**, stability of the strained cage and `p-CF3` phenyl vector against `ASP662`/`MET661` is unverified.
- **ChEMBL Structural Alerts on `CHEMBL1257073`:**
  - `Hetero_hetero` (MLSMR, priority 3; `*[N,S,O]-&!@[N,S,O][#6]`): **REAL medicinal-chemistry flag** — acyclic N–N acylhydrazide undergoes amide/hydrazide hydrolysis in vivo to `M4`, `M5`, and `TFMBA` (`PMID:37287302`), and synthetic routes require strict ICH M7 control of mutagenic hydrazine/hydrazide impurities.
  - `phthalimide` (Dundee, priority 4) & `isolated alkene` (Dundee, priority 4): Moderate alerts (non-conjugated strained bicyclic olefin and cyclic imide; no covalent Michael-acceptor reactivity observed clinically, negative Ames).
  - `N4 Cytochalasin derivatives` (Glaxo, priority 8) & `cytochalasin` (MLSMR, priority 3): **False-positive** SMARTS match (`O=C1NCC2CCCCC21`) on the fused imide ring.
  - Assay interference: Unlikely to be a classic PAINS pan-assay aggregator/quencher (clean across viral non-pox panel `EC50 > 40 µM`, HIV `IC50 > 200 µM`, and HEK293/HFF), **but** mandatory orthogonal SPR/DSF/ITC confirmation is required to exclude low-solubility (`1.6–4.0 µg/mL`) precipitation artifacts at `>10 µM`.

---

## 3. Clinical PK, Free-Concentration Math & Safety Margin Audit

Clinical exposure is well-characterized at **600 mg BID (fed)** (`t1/2 ≈ 19–20 h`; FDA NDA `208627` / EMA EPAR; `NCT04971109`). Applying measured species plasma protein binding (equilibrium dialysis: **human `77–82%` [central `f_u = 0.20`]**, **dog `90%` [`f_u = 0.10`]**, **NHP `88%` [`f_u = 0.12`]**, **mouse `87%`**, **rabbit `88.7%`**, **rat `96%`**) transforms the apparent canine safety margin:

| Scenario / Species | Total `Cmax` (`ng/mL` / `µM`) | `f_u` | Unbound `Cmax,u` (`µM`) | Total Margin vs. `2,209 ng/mL` | **Unbound Margin** vs. Mean / Max Indiv. Human |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Human D14 fed 600 mg BID (FDA label) | `2,106` / `5.60` (CV 33%) | `0.20` (0.18–0.23) | **`1.12`** (1.01–1.29) | `0.95×` | `0.95×` / `0.47×` |
| Human D14 fed 600 mg BID (`SIGA-246-008` / EMA) | `2,209` / `5.87` | `0.20` (0.18–0.23) | **`1.17`** (1.06–1.35) | `1.00×` | `1.00×` / `0.50×` |
| Human D14 fed 600 mg BID trough (`Cmin`) | `587–690` / `1.56–1.83` | `0.20` (0.18–0.23) | **`0.31–0.37`** (0.28–0.42) | — | — |
| Human D28 fed 600 mg BID (`NCT04971109`, gMean) | `1,950` / `5.18` (gCV 45.1%) | `0.20` (0.18–0.23) | **`1.04`** (0.93–1.19) | `0.88×` | `0.88×` / `0.44×` |
| Human D28 trough (`NCT04971109`, gMean `Cmin`) | `792` / `2.10` (gCV 52.5%) | `0.20` (0.18–0.23) | **`0.42`** (0.38–0.48) | — | — |
| Human `SIGA-246-008` max individual `Cmax,u` | `~4,460*` / `~11.9*` | `0.20` | **`2.37`** (`892 ng/mL`) | `~2.0×` | `2.02×` / `1.00×` |
| **Dog 100 mg/kg D1** (`246-TX-014`; 2/3 convulsions) | `5,575` / `14.81` | **`0.10`** | **`1.48`** | `2.52×` (`2.65×` vs `2,106`) | **`1.26×` / `0.62×` ⚠️** |
| **Dog 300 mg/kg** (EEG tonic-clonic seizures/death) | `13,900–16,500` / `36.9–43.8` | **`0.10`** | **`3.69–4.38`** | `6.29–7.47×` | **`3.15–3.73×` / `1.56–1.85×` ⚠️** |
| **NHP IV NOAEL** (`SIGA-246-TX-019`, no CNS tox) | `~16,017*` / `~42.6*` | **`0.12`** | **`5.11`** (`1,922 ng/mL`) | — | **`4.35×` / `2.15×`** |
| **hERG patch-clamp** (`7%` inhib. at `30 µM`) | `IC50 > 30 µM` | — | **`>30 µM`** | **`>5.1×`** | **`>25.6×` (`>22.2×` at `f_u=0.23`) / `>12.7×`** |

*\*Back-calculated from EMA EPAR directly reported unbound `Cmax,u` values (`892 ng/mL` human, `1,922 ng/mL` NHP).*

**NLRP3 Target-Engagement Feasibility Math (`Cmax,u = 1.17 µM`, `Cmin,u = 0.37 µM`, Hill = 1):**

| Hypothetical NLRP3 `IC50` | `Cmax,u / IC50` (Peak Occ.) | `Cmin,u / IC50` (Trough Occ.) | Chronic 600 mg BID Feasibility |
| :---: | :---: | :---: | :--- |
| `0.10 µM` (`100 nM`) | `11.7×` (`92.2%`) | `3.67×` (`78.6%`) | Viable — rare potency for unoptimized hit |
| `0.37 µM` (`370 nM`) | `3.17×` (`76.0%`) | `0.99×` (`49.8%`) | Borderline minimum threshold |
| `1.00 µM` (`1,000 nM`) | `1.17×` (`54.0%`) | `0.37×` (`26.8%`) | Insufficient trough coverage (`<30%`) |
| `5.00 µM` (`5,000 nM`) | `0.23×` (`19.0%`) | `0.07×` (`6.8%`) | **Not feasible** without toxic dose escalation |

*Key Clinical Trial Safety Findings (14–28 Days):* `NCT04971109` (Phase 3, 28 days, `N=467`, ages 18–80) showed `1/369` SAE (spontaneous abortion) vs `1/95` placebo (dengue fever), `0` deaths, and mild GI/CNS imbalance: headache `31/369` (`8.4%`) vs `4/95` (`4.2%`), nausea `25/369` (`6.8%`) vs `4/95` (`4.2%`), diarrhea `18/369` (`4.9%`) vs `2/95` (`2.1%`), **ALT increased `1/369` vs `2/95`** (no DILI signal). `NCT02474589` (`N=449`, 14d): `1/359` SAE (PE) vs `0/90`; `NCT05534984` (`STOMP`, `PMID:41740032`, `DOI:10.1056/NEJMoa2506495`, NEJM 2026): Day 29 mpox resolution `0.83` vs `0.84` (futile), grade `≥3` AEs `4%` vs `3%`; `NCT05559099` (`PALM007`, `PMID:40239067`, `DOI:10.1056/NEJMoa2412439`, NEJM 2025): SAEs `15/295` vs `15/302` (`1` hepatic failure SAE vs `0`, confounded by severe clade I mpox/sepsis). EMA CHMP subsequently restricted mpox use while keeping smallpox/cowpox approvals. **Pulse vs. chronic:** Acute/pulse dosing (≤28 days) is clinically well-tolerated, whereas **chronic (>90-day) daily dosing for inflammaging is currently unsupported** by FDA/EMA tox data and burdened by fed BID compliance.

---

## 4. Consolidated FTO & Liability Matrix

| Liability Domain | Status / Severity | Quantitative Evidence | Required Mitigation / Gate |
| :--- | :---: | :--- | :--- |
| **Patent / FTO (Polymorph/DP)** | **HIGH (2031–2032)** | Core `US8124643`/`EP1638938` exp. 2024; live `US9339466`/`US12433868`/`US11890270` block Form I until Mar 2031–Aug 2032 | Design-around (ASD/alternate polymorph/analog) or post-2032 launch |
| **NLRP3 Evidence Gap** | **CRITICAL** | `0` ChEMBL `CHEMBL1741208` hits; `md_verdict: null`; docking-only `-9.43 kcal/mol` | Run 100 ns MD + cell-free ATPase/SPR + THP-1/PBMC IL-1β `IC50` (go gate: **`≤0.37 µM`**) |
| **CNS / Seizure Margin** | **HIGH** | Unbound dog margin `1.26–1.32×` mean (`0.62×` max indiv.); NHP `TX-019` `2.15×` max indiv.; BBB-penetrant | Hard cap at 600 mg BID; EEG monitoring; screen GABA_A/glutamate/K+ channels |
| **Chronic Tox / Carc.** | **HIGH** | Max `3-mo` mouse/NHP tox; **no carcinogenicity** (ICH S1A acute waiver); max `28-d` human (`NCT04971109`) | 6-mo rat / 9-mo NHP tox + ICH S1B weight-of-evidence before chronic trials |
| **AMES / Genotoxicity** | LOW | Negative Ames, mouse lymphoma, in vivo rodent micronucleus | Control ICH M7 hydrazine/hydrazide synthesis impurities |
| **hERG / QTc** | LOW | `7%` inhib. at `30 µM` (`IC50 > 30 µM`); Redfern margin `>25.6×` (`>12.7×` max indiv.); no TQT | Confirm hERG at `100 µM` + Nav1.5/Cav1.2 if proceeding chronically |
| **DILI / Hepatic** | LOW–MOD | No FDA label ALT/AST warning; `NCT04971109` ALT `1/369` vs `2/95`; 1 confounded hepatic failure in PALM007 | Standard chronic LFT monitoring + BSEP/reactive-metabolite trapping |
| **CYP DDI / Hypoglycemia** | MODERATE | Weak `CYP3A4`/`2B6` inducer (midazolam `−32%`), `CYP2C8`/`2C19` inhibitor (repaglinide `+1.3×`) | Geriatric polypharmacy DDI review (sulfonylureas/meglitinides, DOACs, statins) |
| **Structural Alerts / PK** | MODERATE | `Hetero_hetero` hydrazide hydrolysis (`M4`/`M5`/`TFMBA`), BCS II (`1.6–4.0 µg/mL`), fed BID | Orthogonal SPR/DSF anti-aggregation check; evaluate ER/ASD formulation |

## 5. Recommended De-Risking Plan (Go/No-Go Gate)

1. **Counter-screen Gate (Cost: Low):** 100 ns MD simulation of `tecovirimat` in PDB `7PZC` (`ALA228`/`ARG578` H-bond persistence) → recombinant human NLRP3 NACHT binding (`SPR`/`DSF`) + LPS/nigericin THP-1/hPBMC IL-1β `IC50` with **MCC950** positive control and **primary-target counter-screen** (`F13L`/VP37 irrelevant for host; check **NLRC4 / AIM2 / NLRP1** inflammasome selectivity + SafetyScreen44/CNS ion channels incl. GABA_A, NMDA, Kv7 to explain dog seizures). **Kill criterion:** `NLRP3 IC50 > 1.0 µM` (inadequate trough occupancy at capped clinical dose) or non-selective cytotoxicity.
2. **If `IC50 ≤ 0.37 µM` confirmed:** Prioritize **pulse/short-course** (14–28 day) acute inflammasome flares (e.g., gout flare, pericarditis) where existing tox/28-day clinical data (`NCT04971109`) support immediate Phase 2a — **avoid** chronic multi-year inflammaging trials until >3-month tox and Form I IP design-around are secured.