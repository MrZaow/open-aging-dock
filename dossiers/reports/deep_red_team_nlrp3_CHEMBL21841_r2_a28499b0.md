<!-- task_key=deep_red_team:nlrp3_CHEMBL21841:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `nlrp3_CHEMBL21841` (`CHEMBL21841`)

**Verdict:** `DOWNGRADE_RISK` | **Target:** NLRP3 (`CHEMBL1741208`) | **Stage:** Catalog / Pre-Experimental | **Round:** 2 (prior: `PROMISING_NOVEL`)

> **Executive Summary:** `CHEMBL21841` is **not** a generic catalog singleton—it is the **4-hydroxy (O-desmethyl) analog of ZD2138** (`CHEMBL20403`, Tanimoto `0.80`), a discontinued 1990s Zeneca/ICI non-redox 5-LOX inhibitor. While **NLRP3 R&D FTO is clear** (foundational ICI patents lapsed in 1997/2000), `PROMISING_NOVEL` must be downgraded to **`DOWNGRADE_RISK`**: (1) **zero experimental NLRP3 data** exist (`0/169` scaffold analogs tested); (2) its `1.1 µM` HWB 5-LOX activity is a **direct biological confounder** of cellular NLRP3/IL-1β assays via the LTB4–BLT1 axis; (3) its **1-methylquinolin-2(1H)-one (carbostyril)** fluorophore and **acid-labile tertiary benzylic alcohol** pose assay-interference and dehydration/metabolite risks; and (4) **no AMES, hERG, QT, DILI, PPB, or human `Cmax` data** exist across all 39 analogs (`≥ 0.50` Tanimoto).

---

## 1. Identity, Physicochemistry & Binding-Site Context

- **IUPAC:** `6-((3-fluoro-5-(4-hydroxytetrahydro-2H-pyran-4-yl)phenoxy)methyl)-1-methylquinolin-2(1H)-one`
- **Canonical SMILES:** `Cn1c(=O)ccc2cc(COc3cc(F)cc(C4(O)CCOCC4)c3)ccc21`
- **InChIKey:** `ZLIRHRGDDUHGHJ-UHFFFAOYSA-N` | **Formula:** `C22H22FNO4` | **MW:** `383.42` Da
- **Descriptors (ChEMBL):** ALogP `3.25`, PSA `60.69 Å²`, HBD `1`, HBA `5`, RTB `4`, Aromatic rings `3`, Heavy atoms `28`, Ro5 violations `0`, QED `0.75` (`0.7514` pipeline), NP-likeness `-0.72`, ChEMBL structural alerts `0`, `max_phase = null`.
- **Docking/MD vs NLRP3 Pocket:** Consensus score `-9.599 kcal/mol`, `STABLE_BINDER` (RMSD `1.213 Å`, interaction `-42.15 kcal/mol`, `max_tanimoto = 0.1818` vs known NLRP3 ligands). Contact residues (`ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE575_A, SER626_A`) map to the **canonical NACHT/Walker A/HD2 allosteric CRID3 (MCC950) pocket**, as defined structurally in human NLRP3 complexes (`PDB: 7ALV`, X-ray `2.835 Å`, *J. Mol. Biol.* 2021; `PDB: 7PZC`, Cryo-EM `3.9 Å`, *Nature* 2022; `PDB: 7VTP`, Cryo-EM `3.23 Å`, 2022). However, **absent the acidic sulfonylurea warhead** of MCC950 (`CHEMBL3183703`, NLRP3 `IC50 = 5.0–8.1 nM` in HMDM/THP-1), docking stability of a neutral tertiary alcohol near `ARG578`/`ALA227–228` warrants **orthogonal experimental skepticism** (water-network displacement & desolvation penalty).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Document / Source | Assignee / Authors | Priority / Issue | Legal Status & Est. Expiry | Scope & FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`US 5,137,913`** (*Diaryl ether cyclic ethers*) | ICI (Bird & Edwards) | Issued Aug 11, 1992 | **Expired Aug 16, 2000** (unpaid 7.5-yr fee) | Public domain; foundational THP diaryl ether 5-LOX genus. **No block.** |
| **`US 5,208,259`** (*Diaryl ether heterocycles*) | ICI (Bird & Edwards) | Issued May 4, 1993 | **Expired May 7, 1997** (unpaid 3.5-yr fee) | Public domain; quinolone/heterocycle 5-LOX genus (ZD2138 series). **No block.** |
| **`CHEMBL1127840`** (`PMID: 8289184`) | Lambert-van der Brempt et al., *JMC* 1994 | Published 1994 | Prior art (30+ yrs) | Explicitly discloses `CHEMBL21841` (`5-LOX IC50 = 1,100 nM`). **Precludes CoM novelty.** |
| **`US 10,500,178 B2`** (*LTB4 inhibition for lymphedema*) | Stanford Univ. (Rockson et al.) | Filed Mar 11, 2016; granted Dec 10, 2019 | **Active** (est. expiry **~Mar 2036**, subj. to fees) | Exemplifies ZD2138 for **lymphedema** via LTB4 inhibition. **Tangential MoU fencepost; does not claim NLRP3 or aging.** |
| **NLRP3 / Aging Patent Landscape** | Google Patents / USPTO searches | Through 2026 | No blocking hit identified | No granted patent found linking `CHEMBL21841`/ZD2138 specifically to NLRP3 inhibition or inflammaging. |

**FTO Conclusion:** **Clear to operate** for NLRP3/aging preclinical research and non-lymphedema use, **NOT `PATENT_BLOCK`**. However, **commercial IP protection is weak**: exact composition-of-matter (`CoM`) is barred by 1994 prior art (`PMID: 8289184`), requiring novel analogs (likely departing from the `4-OH` THP), formulations, or narrow NLRP3 method-of-use claims. Confirm national-phase EP/WO equivalents of `US10500178B2` and run full Markush FTO search before IND-enabling spend.

---

## 3. ChEMBL Close-Analog SAR, Selectivity & Off-Target Audit

Only **2** ChEMBL entries share `≥ 0.70` Tanimoto (`CHEMBL21841` self + `ZD2138`), expanding to **39** analogs at `≥ 0.50` Tanimoto and **169** substructure hits (`Cn1c(=O)ccc2cc(CO)ccc21`).

| Compound | Relation / Sim. | Key Change vs `CHEMBL21841` | 5-LOX `IC50` (nM) | Other Measured Data |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL21841`** | Self (`1.00`) | `1-Me`, `3-F`, **`4-OH` THP** | **1,100** (HWB, `pChEMBL 5.96`, `CHEMBL1127840`) | ALogP `3.25`, PSA `60.69`. **0 NLRP3 / 0 ADMET records.** |
| **`CHEMBL20403` (ZD2138)** | `0.80` (CAS `140841-32-3`) | `4-OH → 4-OMe` | **27** (HWB, same doc: **40.7× tighter**); 20–83 HWB; 330 rh5-LOX; 10 HPMN | `LogD7.4 3.52`, Sol `3.2–3.8 µM` (`CHEMBL3301361`); COX-1/2 `>100 µM`; TXB2 `>500 µM`; **gp CysLT1 `300 nM`** (`CHEMBL5346900`). |
| **`CHEMBL459236` (ZM230487)** | `0.642` (CAS `155944-23-3`) | `1-Et`, `4-OMe` THP | 60–90 (`CHEMBL1131525`/`1156358`) | `LogD7.4 3.89`, Sol `1.7 µM` (`CHEMBL3301361`). |
| **`CHEMBL316091`** | `0.631` | des-F, `4-OMe` THP | 30 (HWB, `CHEMBL1125479`) | Rat exudate `ED50 3.0 mg/kg p.o.` |
| **`CHEMBL2092747`** | `0.652` | `4-Et`, `2'-Me` THP isomer A | 60 (HWB, `CHEMBL1127840`) | **31.7×** more potent than epimer `CHEMBL2092993` (`1,900 nM`). |
| **`CHEMBL21908` / `20448`** | `0.651` / `0.646` | des-F, `4-Me` / `4-CH2OH` | 440 / 2,300 (`CHEMBL1127840`) | Polar `-OH`/`-CH2OH` steeply degrades 5-LOX potency. |
| **`CHEMBL160020`** | `0.567` | Core swap, **`4-OH` THP** | `>1,000` (HWB, `CHEMBL1138836`) | Confirms `4-OH` lowers 5-LOX affinity across cores. |

- **Critical Selectivity Finding:** All **39** `≥ 0.50` analogs have **`0` NLRP3 (`CHEMBL1741208`), `0` hERG (`CHEMBL240`), and `0` CYP (`CHEMBL340/3356/3397/3622/3729`) records** in ChEMBL. Among the broader **169** `6-oxymethylene-1-methylquinolin-2(1H)-one` derivatives, **`0` hit NLRP3**, **`0` hit hERG**, and **`5` inhibit CYP3A4** (`IC50 = 275–2,345 nM`: `CHEMBL1097187`, `471195`, `1097078`, `1097079`, `1097772`). **Crucial SAR deconvolution:** inspecting those 5 SMILES reveals **every one bears an N-methyl-1H-imidazol-5-yl heme binder** (`c1cncn1C`) absent from `CHEMBL21841`—exonerating the quinolinone core for heme coordination, though non-basic CYP inhibition remains untested.
- **Hidden Off-Target (`CysLT1`):** ZD2138 inhibits guinea-pig **CysLT1 (`CHEMBL5645`) at `300 nM`** (`PMID: 36731273`), warning that eicosanoid-receptor cross-reactivity should be screened for `CHEMBL21841`.
- **Biological Confounding Alert (High Priority):** The `5-LOX → LTB4 → BLT1/BLT2` pathway **directly promotes NLRP3 inflammasome priming, activation, and IL-1β synthesis** (`PMID: 34064821`, *Biomedicines* 2021; `PMID: 26907476`, *Nat. Commun.* 2016). Even though `CHEMBL21841` is 40.7× weaker than ZD2138 on 5-LOX, `IC50 = 1.1 µM` in **whole blood** still puts **5-LOX modulation squarely inside typical cell-assay screening doses (`0.5–10 µM`)**! Plus, **androgen-mediated sex bias** impairs 5-LOX inhibitor efficiency in males (`PMID: 28737505`, *JCI* 2017)—a confounder for aging cohorts.

---

## 4. Structural Alerts, Reactive Metabolites & Assay Interference

- **PAINS / Standard Alerts:** `0` ChEMBL structural alerts; non-redox, non-iron-chelating chemotype (avoids zileuton's N-hydroxyurea redox/chelating liability).
- **Acid-Labile Tertiary Benzylic Alcohol (Unflagged Liability):** `Ar-C(OH)(CH2CH2)2O` can undergo **E1 dehydration** in gastric fluid (pH 1–2) or enzymatically to a **styrene-like 4-aryl-3,6-dihydro-2H-pyran** alkene—susceptible to CYP epoxidation, covalent adduct formation, and rapid clearance—plus Phase II **O-glucuronidation**. `CHEMBL21841` is also the **O-desmethyl congener of ZD2138** (potential reverse/in vivo metabolite relationship requiring MetID).
- **Quinolin-2(1H)-one (Carbostyril) Fluorophore Risk:** Planar `1-methylquinolin-2(1H)-one` is a classic **UV/blue-emitting aza-coumarin fluorophore**. High risk of **fluorescence interference / quenching** in HTRF, TR-FRET, caspase-1 AMC/AFC, and Sytox/PI pyroptosis readouts; validate with **orthogonal label-free assays**.
- **Low-Solubility / Colloidal Aggregation Risk:** With `3` aromatic rings and ZD2138 pH 7.4 solubility of only `3.2 µM` (`1.27 µg/mL`), `CHEMBL21841` (estimated `LogD7.4 ≈ 2.8–2.9` from `ΔALogP = -0.66`) may still precipitate above `10–30 µM` in PBS, driving false-positive NLRP3 inhibition via aggregates. Mandatory `+0.01%` Tween-20 / DLS check.

---

## 5. Clinical PK, Unbound `Cmax` Math & Safety Pharmacology

- **Clinical Status:** `0` ClinicalTrials.gov records for `ZD2138`, `ZM230487`, `ICI D2138`, or `D2138`. `CHEMBL21841` has **zero human/animal PK, `Cmax`, `AUC`, `fu` (PPB), AMES, hERG, QT, or DILI data**. PubChem API returned `429` during pre-fetch/check; ChEMBL `drug_warning` is empty (`0`).
- **ZD2138 Human Translational Proxy:** Single `200 mg` p.o. achieved **`t1/2 = 12.0 h`** with `>95%` ex vivo LTB4 inhibition through 18 h (`CHEMBL1129361`, `PMID: 8709092`). At **`350 mg` p.o.**, ZD2138 suppressed HWB LTB4 by **`72–82%`** and urinary LTE4 by **`52–74%`**, blunted aspirin-induced FEV1 fall (`20.3% → 4.9%`, `PMID: 8091318`), but **failed to attenuate allergen-induced early/late asthma** (`PMID: 8091317`). Development halted due to mixed clinical efficacy. Exact human **`Cmax` and `fu` are undisclosed** in open literature.
- **Dissolution-Limited Absorption (`D0 = Dose / [250 mL × Cs]`):**
  - **ZD2138:** `Cs(pH 7.4) = 3.2 µM = 1.27 µg/mL` → `D0 = 629` (`200 mg`), **`1,101`** (`350 mg`) — severe **BCS Class II** risk.
  - **`CHEMBL21841` (illustrative `10 µM = 3.83 µg/mL`):** `D0 = 209` (`200 mg`) — still dissolution-limited unless formulated or dosed low (`< 20 mg`).
- **Class Benchmark — Zileuton (`CHEMBL93`, FDA label, `MW 236.30`):** `Cmax = 4.98 µg/mL = 21.07 µM`; PPB `93%` (`fu = 0.07`) → **`Cmax,u = 1.48 µM`** vs 5-LOX `IC50 = 740–5,120 nM` (`Cmax,u/IC50 ≈ 0.3–2.0×`). FDA hepatotoxicity warning: **ALT ≥ 3× ULN = `1.9%`** (controlled vs `0.2%` placebo), **`3.2%`** pooled (`n > 5,000`), **`4.4–4.6%`** in 12-mo surveillance; contraindicated in active liver disease.
- **Quantitative Free-Concentration Window (`CHEMBL21841`, `MW 383.42`, `1 µg/mL = 2.61 µM`; HWB 5-LOX `IC50 = 1,100 nM` is already protein-adjusted *total* blood!):**

| Assumed `Cmax,total` | `Cmax,u` (`fu = 0.05` / `0.10`) | 5-LOX Engagement (`Cmax,tot / 1,100 nM`) | Hyp. NLRP3 `IC50 = 100 nM` (`Cmax,u/IC50`) | Hyp. NLRP3 `IC50 = 1,000 nM` (`Cmax,u/IC50`) | Min. hERG `IC50` for 30× Margin (`fu = 0.05` / `0.10`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `0.3 µM` (`0.11 µg/mL`) | `15` / `30 nM` | `0.27×` (partial) | `0.15–0.30×` (sub-eff.) | `0.02–0.03×` (inactive) | `0.45` / `0.90 µM` |
| `1.0 µM` (`0.38 µg/mL`) | `50` / `100 nM` | `0.91×` (~50% block) | `0.50–1.0×` (borderline) | `0.05–0.10×` (sub-eff.) | `1.5` / `3.0 µM` |
| `3.0 µM` (`1.15 µg/mL`) | `150` / `300 nM` | **`2.7×` (dominant 5-LOX)** | `1.5–3.0×` (active) | `0.15–0.30×` (sub-eff.) | `4.5` / `9.0 µM` |
| `10.0 µM` (`3.83 µg/mL`) | `500` / `1,000 nM` | **`9.1×` (full 5-LOX block)** | `5–10×` | `0.5–1.0×` (borderline) | `15` / `30 µM` |

**Interpretation:** Unless true biochemical NLRP3 `IC50` proves **`≤ 50 nM`**, achieving efficacious unbound exposure (`Cmax,u ≥ IC50`) forces **`Cmax,total ≥ 1–3 µM`**, **saturating 5-LOX** (`0.9–9.1×`), colliding with solubility (`~3–10 µM`), and requiring **hERG `IC50 > 10–30 µM`**.
- **Hepatic / Chronic-Dosing Feasibility:** In rats (`200 mg/kg/day`), ZD2138 **spared liver weight and total CYP** vs zileuton/CJ-11,802, yet **elevated cytochrome c reductase and p-NOD** (`PMID: 11509739`, *Toxicol. Sci.* 2001, 5-LO-independent!). Combined with zileuton's DILI baggage, **chronic lifelong aging dosing is NOT supported** without full 28-day tox, CYP induction (AhR/CAR/PXR), and DILI profiling; **pulse dosing** is premature until direct NLRP3 potency and PK are established.

---

## 6. Consolidated FTO & Liability Matrix

| Dimension | Rating | Evidence Basis |
| :--- | :--- | :--- |
| **FTO (NLRP3 / Aging)** | **LOW–MOD** | `US5137913` & `US5208259` expired 1997/2000; `US10500178B2` active (~2036) for lymphedema only. |
| **IP Value (CoM)** | **HIGH RISK** | Exact molecule published in 1994 (`PMID: 8289184`); no CoM novelty. |
| **Direct NLRP3 Validation** | **CRITICAL GAP** | `0` experimental records (`0/169` scaffold hits); pure docking/MD (`-9.60 kcal/mol`). |
| **5-LOX / LTB4 Confounder** | **HIGH RISK** | `1.1 µM` HWB 5-LOX potency upstream of NLRP3 (`PMID: 34064821`); CysLT1 risk (`300 nM` on ZD2138). |
| **Fluorescence / Aggregation** | **MOD–HIGH** | Carbostyril fluorophore + low aqueous solubility (`ZD2138`: `3.2 µM`, `D0 = 629–1,101`). |
| **Reactive Met. / Stability** | **MODERATE** | Acid-labile tertiary benzylic alcohol (E1 dehydration → dihydropyran alkene; O-glucuronidation). |
| **AMES / hERG / QT / DILI** | **DATA GAP** | `0/39` cluster records; ZD2138 caused selective CRed/p-NOD rise (`PMID: 11509739`); zileuton ALT `1.9–4.6%`. |
| **Human PK / `Cmax,u`** | **DATA GAP** | `0` CT.gov trials; ZD2138 `t1/2 = 12 h`, but `Cmax` & `fu` undisclosed; chronic aging dosing unsupported. |

---

## 7. Mandatory Counter-Screens & Go/No-Go Plan

1. **Cell-Free Direct NLRP3 Binding (GATE 1):** SPR/ITC/DSF + ATPase assay on recombinant human NLRP3 NACHT (`MCC950`/`CHEMBL3183703` positive control, `+0.01%` Tween-20, DLS solubility). **Stop if `Kd/IC50 > 1 µM`.**
2. **Orthogonal Pathway Deconvolution:** LPS/nigericin THP-1 & HMDM IL-1β + pyroptosis (LDH, **non-fluorescent** readout) **paired with `ZD2138` (`27 nM` 5-LOX) and `zileuton` (`CHEMBL93`)** plus **`Alox5⁻/⁻` macrophages** and **human CysLT1 (`BLT1/BLT2`) counter-screen**; confirm absence of effect on NLRC4/AIM2.
3. **Stability & Tier-1 Safety:** pH `1.2` / `7.4` stability (watch `-18 Da` dehydration peak), kinetic solubility, `fu` (human/mouse PPB), hepatocyte/MLM MetID + GSH trap, **AMES (TA98/TA100 ±S9)**, **manual-patch hERG** (`IC50 > 30 µM` target), CYP `3A4/2C9/2D6` + TDI, PXR/CAR/AhR induction, and HepG2/PHH DILI cytotoxicity.

---

## 8. Verified Primary References

- Lambert-van der Brempt C et al. *J. Med. Chem.* 1994, 37(1), 113–124. `PMID: 8289184` | `DOI: 10.1021/jm00027a014` (`CHEMBL1127840`).
- Crawley GC et al. *J. Med. Chem.* 1992, 35(14), 2600–2609. `PMID: 1321908` | `DOI: 10.1021/jm00092a010` (`CHEMBL1125479`).
- Brooks CD, Summers JB. *J. Med. Chem.* 1996, 39(14), 2629–2654. `PMID: 8709092` | `DOI: 10.1021/jm960088k` (`CHEMBL1129361`).
- Nasser SM et al. *Thorax* 1994, 49(8), 743–748 (`PMID: 8091317`, `DOI: 10.1136/thx.49.8.743`) & 749–756 (`PMID: 8091318`, `DOI: 10.1136/thx.49.8.749`).
- Beierschmitt WP et al. *Toxicol. Sci.* 2001, 63(1), 15–21. `PMID: 11509739` | `DOI: 10.1093/toxsci/63.1.15`.
- LTB4/BLT1–NLRP3 axis: `PMID: 34064821` (`DOI: 10.3390/biomedicines9050535`), `PMID: 26907476` (`DOI: 10.1038/ncomms10760`).
- 5-LOX sex bias: `PMID: 28737505` (`DOI: 10.1172/jci92885`). CysLT1 review: `PMID: 36731273` (`CHEMBL5346900`).
- ChEMBL IDs: `CHEMBL21841`, `CHEMBL20403`, `CHEMBL459236`, `CHEMBL3183703`, `CHEMBL93`, `CHEMBL1741208`, `CHEMBL215`, `CHEMBL5645`, `CHEMBL3301361`.
- Patents: `US5137913`, `US5208259` (both expired), `US10500178B2` (active, lymphedema). PDBs: `7ALV`, `7PZC`, `7VTP`.