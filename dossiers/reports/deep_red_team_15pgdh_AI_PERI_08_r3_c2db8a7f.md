<!-- task_key=deep_red_team:15pgdh_AI_PERI_08:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier — `15pgdh_AI_PERI_08` (`AI_PERI_08`)

**Verdict:** `DOWNGRADE_RISK`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (15-PGDH; `CHEMBL1293255`; `UniProt: P15428`, gene `HPGD`, 266 aa)  
**Structure:** 4-((1-(4-hydroxy-1H-indole-2-carbonyl)piperidin-4-yl)methyl)benzoic acid  
**SMILES:** `O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1`  
**Calculated Physicochemical Baseline:** `C22H22N2O4` | MW `378.43 Da` | Heavy atoms `28` | Arom rings `3` | HBD `3`, HBA `4` | RotB `4` | Fsp3 `0.273` | TPSA `93.63 Å²` (`56.33` + `37.30 Å²` COOH) | Est. cLogP `~3.7–4.0` (derived from `CHEMBL124873`: ALogP `3.97`, PubChem XLogP `4.2`) | Est. LogD7.4 `~0.5–1.0` (monoanion, benzoic acid pKa ~4.2) | QED `0.6457`.

---

## 1. Executive Summary & Prior-Round Audit Flags

`AI_PERI_08` is an *in silico* `AI De Novo` candidate (`consensus = -10.974 kcal/mol`, `md_verdict = STABLE_BINDER`, `md_interaction_kcal = -40.39 kcal/mol`) with **zero PubChem/ChEMBL exact records, zero biochemical `IC50`/`Ki`, and zero PK/ADME/tox data**. While its alkyne removal and `para-COOH` substitution are chemically sensible attempts to lower BBB penetration and mitigate reactivity, deep multi-database auditing uncovered **four material downgrade triggers**:

1. **Major Cross-Target Similarity Oversight (`84.31%` vs reported `0.2564`):** The pipeline metric `max_tanimoto = 0.2564` only checked known 15-PGDH ligands. Across full ChEMBL, `AI_PERI_08` exhibits **`84.31%` Tanimoto similarity** to **`CHEMBL124873`** (`CID 9902229`), its exact des-carboxy parent `(4-benzylpiperidin-1-yl)(4-hydroxy-1H-indol-2-yl)methanone`, a potent **`16–39 nM` NR2B/GRIN2B NMDA receptor antagonist** (`PMID:14552795`, `PMID:17290978`).
2. **Metadata Reproducibility Discrepancy:** JSON `md_rmsd_mean_A` reports **`2.31 Å`**, conflicting with `prior_reason` (`"GPU a 1.224 A"`). Trajectory source (ligand-only vs pocket-aligned, prod vs equ) must be reconciled.
3. **Unproven Target Engagement & Phase II/Redox Liabilities:** Adding a `para-COOH` eliminates the neutral/basic lipophilic motif of benchmark NR2B ligands, yet **0 `-COOH` analogs** exist in `CHEMBL1142862`, so NR2B washout is unproven. Simultaneously, the `4-hydroxyindole` phenol drives rapid Phase II clearance (`UGT`/`SULT`) and carries oxidative quinone/dimerization risk (`PMID:34062028`), while the benzoic acid raises PPB, permeability, and acyl-glucuronide DILI screening needs (`PMID:39679134`).
4. **Competitive & Mechanism-Based Safety Bar:** Epirium Bio's **`MF-300`** completed Phase 1 (`NCT07613684`, `n=100`, Oct 2025) and is launching Phase 2b in age-related sarcopenia (`NCT07921420`, `n=225`, 75/200 mg QD × 24 weeks). Chronic systemic 15-PGDH inhibition carries on-target risk mirrored by human `HPGD` loss-of-function (Primary Hypertrophic Osteoarthropathy, PHO) and PGE2-driven colorectal neoplasia (`PMID:41465616`, `PMID:40095474`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

> *Lookup Caveat:* Live `search_web` queries returned HTTP 429 during this run. FTO screening therefore relied on EuropePMC (`SRC:PAT`), PubChem patent xrefs, and ChEMBL patent documents. **No patent-block is confirmed, but live Google Patents / WIPO / USPTO / EPO full-text Markush claim review is mandatory before chemical synthesis or investment.**

| Patent / Pub ID | Assignee / Inventors (Year) | Chemical Class / Scope | Relevance to `AI_PERI_08` & FTO Status |
| :--- | :--- | :--- | :--- |
| **`WO2002034718A1`**, **`EP1328514A1`**, **`JP2004512324A`** | Gedeon Richter Ltd. — Bartane Szalai, Borza et al. (2002–2003) | Indole-/benzimidazole-2-carboxamide NR2B antagonists; explicitly indexes `CID 9902229` (`CHEMBL124873`), `CID 9863233`, `CID 9797767` | **High prior-art relevance (composition-of-matter neighborhood); likely expired** (>20-yr term from ~2001 priority). Verify national-phase extensions & any `para-COOH` exemplification. |
| **`US-11345702-B1`** (`CHEMBL5729136`) | Unlisted in ChEMBL metadata (2022) | *N*-arylindole-5-carbonyl-piperidines, e.g. `CHEMBL5915247` (`IC50 = 0.5 nM`), `CHEMBL5856725` (`0.6 nM`), `CHEMBL5906331` (`1.5 nM`) | **Direct FTO watch.** Shares indole-carbonyl-piperidine motifs for 15-PGDH, but different regioisomer (C5-CO / N1-aryl vs C2-CO / C4-OH / 4-benzyl-COOH). Requires legal claim chart. |
| **`US-9789116-B2`** (`CHEMBL5726493`), **`US-9790233-B2`** (`CHEMBL5726509`) | Markowitz / Ready / UT Southwestern lineage (2017) | Thieno[2,3-*b*]pyridine sulfoxides (`SW033291`, `SW209415` class; `IC50 = 1.23–2.53 nM`) | Structurally distinct core; low CoM risk, potential broad method-of-use overlap for tissue regeneration / aging. |
| `PMID:40104792` (`CHEMBL6115043`) | Patent highlight, Rong & Liang (2025) | 5,6-/6,6-fused bicyclic 15-PGDH modulators (`CHEMBL6151495`, `CHEMBL6170291`, `IC50 = 0.05 nM`) | Very potent next-gen series; inspect underlying `WO` application for broad bicyclic-amide Markush coverage. |
| `WO2010129712`, `US2010284989` | Markowitz & Bertagnolli (2010) | *15-PGDH in colon cancer* (diagnostic/modulatory claims) | Background biology IP; aging/sarcopenia distinct, but review claims. |
| `US7705041`, `US2006034786`, `US2008206320` | L'Oréal — Michelet & Commo (2006–2010) | Tetrazole, styrylpyrazole, phenylfuran, pyrazolecarboxamide 15-PGDH inhibitors (hair/skin pigmentation) | Non-overlapping scaffold & indication. |
| `WO2010077101`, `EP2383263`, `US2011269954` | Cho et al. (2010–2011; `CHEMBL1156934`, `PMID:20122835`) | Thiazolidinedione 15-PGDH inhibitors (`IC50 = 31–526 nM`) | Non-overlapping scaffold (PAINS/TZD-like chemotype). |

**Prior-art novelty check:** `AI_PERI_08` returned `PUGREST.NotFound` (PubChem), 0 exact ChEMBL hits, 0 PubMed novelty hits, and 0 ClinicalTrials hits. Thus `AI_PERI_08` appears **compositionally novel**, though *obviousness* vs `WO2002034718A1` (single `para-COOH` derivatization of `CHEMBL124873`) and *method-of-use/genus* overlap with `US-11345702-B1` and Epirium/Stanford/Nimbus 15-PGDH filings (`PDB:9PFL`, `9PFM`, `12YV`; `PMID:40864846`, `PMID:43097690`) remain open FTO questions.

---

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & 15-PGDH SAR Context

### 3.1 Cross-Target Off-Target Hits (ChEMBL Full-Database Scan)

`CHEMBL` returned **1 hit `>= 0.70` Tanimoto** (`CHEMBL124873`, **`84.31%`**) and **38 hits `>= 0.50` Tanimoto**, overwhelmingly dominated by **NR2B/GRIN2B NMDA antagonists** (Gedeon Richter series):

| ChEMBL ID (PubChem CID) | Tanimoto | Key Structural Delta vs `AI_PERI_08` | Primary Target(s) & Potency | Citation / Assay |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL124873`** (`CID 9902229`) | **84.31%** | Des-carboxy (`4-H` instead of `4-COOH`) | **NR2B (`CHEMBL311`):** `IC50 = 16.0 nM` (pChEMBL `7.80`, func), `18.0 nM` (`[3H]Ro 25-6981`); **GRIN1/2B:** `39.0 nM`; **NMDA:** `18.0 nM` | `PMID:17290978`, `PMID:14552795` (`AID:143378`, `143455`) |
| `CHEMBL373977` | 66.7% | `4-NH2`, des-COOH | NR2B (`CHEMBL311`): `IC50 = 4.3 / 12.0 nM` | `CHEMBL` |
| `CHEMBL126929` (`CID 9863233`) | 66.7% | `4,6-diOH`, des-COOH | NR2B `6.5 nM`; NMDA `6.0 nM`; GRIN1/2B `10.0 nM` | `PMID:14552795` |
| `CHEMBL373890` | 62.3% | `4-NHBn`, des-COOH | NR2B `47.0 / 191.0 nM` | `CHEMBL` |
| `CHEMBL220441` | 59.4% | `4-NHSO2Me`, des-COOH | NR2B `119.0 / 215.0 nM` | `CHEMBL` |
| `CHEMBL123908` | 59.3% | `7-OH`, des-COOH | GRIN1/2B `77.0 nM`; NR2B `165.0 nM`; NMDA `380.0 nM` | `PMID:14552795` |
| `CHEMBL1518025` | 57.4% | `4,6-diMe`, des-COOH | **13 hits (`CHEMBL1201862`):** `TXNRD1 501.2 nM`, Tau `3.55 µM`, **HepG2 `4.47 µM`**, Geminin `16.4 µM`, TDP1 `18.4–29.1 µM`, SMAD3 `22.4 µM`, IDH1 `23.1 µM`, GLP1R `28.2 µM` | `CHEMBL1201862` (qHTS) |
| `CHEMBL333936` (`CID 9797767`) | 56.7% | `6-OH` (cmpd `6a`), des-COOH | NMDA `12.0 nM`; GRIN1/2B `20.0 nM` (PO active in mouse formalin) | `PMID:17290978` |
| `CHEMBL126228` (`CID 9902230`) | 56.7% | `5-OH`, des-COOH | NMDA `31.0 nM`; GRIN1/2B `40.0 nM` | `PMID:14552795` |
| `CHEMBL2047266` | 56.4% | *N*-Me-piperazine amide | Histamine H4 (`CHEMBL3759`): `Ki = 158.49 nM` (`pChEMBL 6.80`) | `CHEMBL` |
| `CHEMBL231793` | 54.7% | `6-OH` quinolone + `4-F-benzyl` | NMDA `8.7 nM`; mouse `ED50 = 9.5 mg/kg` | `CHEMBL` |

**Key MedChem Insight:** Every close `4-hydroxyindole-2-carbonyl` / `4-benzylpiperidine` analog lacking `-COOH` is a **low-nanomolar NR2B/NMDA antagonist**, a class historically plagued by **hERG/QT cardiotoxicity, hypotension, and CNS dissociation** (`PMID:41811034`). Because `CHEMBL1142862` tested **zero carboxylic acid analogs**, assuming `para-COOH` abolishes NR2B binding without testing GRIN1/GRIN2B (`[3H]Ro 25-6981` + patch-clamp) is unacceptable. Additionally, `CHEMBL1518025` flags scaffold-level **redox/cytotoxicity promiscuity** (`TXNRD1 501.2 nM`, `HepG2 4.47 µM`).

### 3.2 On-Target `CHEMBL1293255` (15-PGDH) Structural Benchmarking

Across `26,086` ChEMBL activities (`504` with `pChEMBL >= 7`), **zero verified free `4-hydroxyindole-2-carboxamide` inhibitors** are potent on 15-PGDH. Ten weak hits (`19.95–31.62 µM`) found in the `CHEMBL1201862` qHTS screen (e.g., `CHEMBL1383688`, `CHEMBL1340379`, `CHEMBL1343914`, `CHEMBL1582761`, `CHEMBL1510789`) are actually *methyl 4-methoxy-3-(acylamino)-1H-indole-2-carboxylates* (not free 4-OH amides) with 6–14 total assay hits each, consistent with screening noise.

Structurally, however, co-crystal/cryo-EM structures of human 15-PGDH (`PDB:2GDZ` NAD+, `8CVN` SW209415, `8CWL` SW222746, `9PFL` `1.65 Å`, `9PFM` `1.88 Å`, `12YV` `1.9 Å`) confirm the docking pocket residues (`LEU139`, `ALA140`, `MET143`, `GLN148`, `PRO183`, `GLY184`, `PHE185`, `ILE190`, `ILE194`, `NAD302`) lie adjacent to catalytic `SER138`/`TYR151`/`LYS155` and the dynamic lid (`PMID:36774348`). Notably, **quinoxaline-piperidine-amide `CHEMBL5219440`** (`O=C(O)c1ccc(-c2cnc3ccc(C(=O)N4CCCCC4)cc3n2)cn1`, **`IC50 = 1.7 nM`**, `PMID:36322935`) proves that a solvent-facing `para-COOH` *can* be tolerated on a 15-PGDH inhibitor—though its rigid quinoxaline/terminal-piperidine topology differs materially from `AI_PERI_08`'s flexible `4-benzylpiperidine` linker.

---

## 4. Structural Alerts, Reactive Metabolites & Assay Interference

- **4-Hydroxyindole Moiety (Moderate-High Metabolic/Redox Alert):** Unlike psilocin (`4-OH-DMT`, electron-rich C3-alkylamine that readily oxidizes to quinonoid blue/green chromophores/dimers, `PMID:34062028`, `PMID:38741590`), the C2-carbonyl in `AI_PERI_08` is electron-withdrawing and reduces ring oxidation potential. Nevertheless, the unprotected **4-phenol** remains vulnerable to: (i) **Phase II rapid clearance** (`UGT1A/2B` glucuronidation and `SULT` sulfation -> short oral `t1/2`), and (ii) **CYP/peroxidase-mediated bioactivation** to 4,7-indoledione or vinylogous iminoquinone intermediates (GSH-trapping + Ames ±S9 mandatory).
- **Benzoic Acid Moiety (`para-COOH`, Low-Moderate Alert):** Aromatic carboxylic acids form more stable `1-O-β-acyl glucuronides` than arylacetic acids, lowering idiosyncratic DILI risk relative to NSAID/FFAR1 scaffolds (`PMID:39679134`), **but** acyl-glucuronide rearrangement/reactivity must still be profiled in hepatocytes, and `para-COOH` drives **OATP1B1/1B3 hepatic uptake, MRP2/4/BCRP efflux, and high albumin binding**.
- **Assay Interference / PAINS:** No classic PAINS core (unlike TZDs in `CHEMBL1156934`), **but** indole-2-carboxamides + phenols can cause **UV/NADH fluorescence quenching** (critical in 15-PGDH `340 nm` NADH-coupled enzymatic assays!) and `LogP ~3.9` aggregation at `>= 10 µM`. Orthogonal **PGE2 LC-MS/MS** or **SPR/ITC** confirmation with `0.01%` Triton/Tween is required.

---

## 5. PK, Free-Concentration (`Cmax,u`) Math, Dose & Safety Margin

### 5.1 Verified Benchmark: `SW033291` (`CHEMBL4061483`, `CID 3337839`)

Data from `CHEMBL4049436` (`PMID:28398755`), `CHEMBL5214995` (`PMID:36322935`), and `US-9789116-B2` / `US-9790233-B2`:
- **Potency:** `Ki = 0.1 nM` (12 h preincubation; tight-binding); `IC50 = 2.2 nM` (recomb. h15-PGDH; `2.53 nM` / `1.23 nM` in patents).
- **Mouse PK:** `Cmax = 1,500 nM` (`1.5 µM`), `Cp = 260 nM` (`0.26 µM`), `AUC = 1,383.33 ng·h/mL`, liver `t1/2 = 1.383 h`, solubility `0.3 µg/mL`.
- **Plasma Protein Binding:** `PPB = 99.98%` → `fu = 0.0002`.
- **Unbound Exposure Math:**
  - `Cmax,u = 1,500 nM × 0.0002 = 0.30 nM` → **`Cmax,u / Ki = 3.0×`** | `Cmax,u / IC50 = 0.14×`
  - `Cp,u = 260 nM × 0.0002 = 0.052 nM` → `Cp,u / Ki = 0.52×`  
  *(Notice why `SW033291` functions in vivo despite `0.14× IC50`: sub-nanomolar `Ki = 0.1 nM` and slow-off residence time; rapid `1.38 h` clearance effectively delivers pulsed PGE2 spikes.)*

### 5.2 Hypothetical `AI_PERI_08` Free-Concentration Scenario Matrix (No Wet-Lab Data!)

Assume an optimistic systemic total `Cmax = 1,000 nM` (`1.0 µM`, comparable to `SW033291`) and typical lipophilic benzoic acid `PPB = 99%` (`fu = 0.01`) vs `95%` (`fu = 0.05`):

| Assumed `fu` (`PPB`) | `Cmax,u` at `1 µM` total | Required `IC50,15-PGDH` for `Cmax,u/IC50 >= 3×` | Margin if true `IC50 = 1 µM` (docking-hit tier) | NR2B Safety Margin if `10%` of `CHEMBL124873` (`IC50 = 160 nM`) | NR2B Margin if `1%` (`IC50 = 1.6 µM`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.01` (`99%`) | `10 nM` | `<= 3.3 nM` | `0.01×` (**FAIL** — needs `300 µM` total!) | `16×` (**tight** if BBB leaky) | `160×` (acceptable) |
| `0.05` (`95%`) | `50 nM` | `<= 16.7 nM` | `0.05×` (**FAIL** — needs `60 µM` total!) | `3.2×` (**UNACCEPTABLE**) | `32×` (borderline) |

**Translational Takeaway:** Achieving therapeutic exposure *without* `<= 5–15 nM` 15-PGDH potency is unrealistic—especially with `para-COOH` limiting passive GI absorption and `4-OH` accelerating first-pass UGT/SULT clearance. **Aged-BBB caveat:** proposed aging/AD/TBI indications feature **impaired BBB integrity** (`PMID:40397680`), so peripheral `para-COOH` polarity is **not** a bulletproof guarantee against CNS NR2B exposure.

---

## 6. Chronic vs Pulse Feasibility & Target-Level Safety

- **Human Genetics (`UniProt: P15428`, `HPGD`):** Autosomal recessive LoF causes **Primary Hypertrophic Osteoarthropathy 1 (PHO)**, cranioosteoarthropathy, and isolated digital clubbing — driven by chronically elevated PGE2 (digital clubbing, periostosis, pachydermia, arthralgia; GI enteropathy/anemia/myelofibrosis seen in PGE2-excess PHO syndromes, `PMID:42453880`, `PMID:42996629`).
- **Oncology / Tumor-Suppressor Risk:** `15-PGDH` acts as a gastrointestinal/epithelial tumor suppressor (`PMID:40095474`). Sustained PGE2 elevation promotes colorectal adenoma/CRC progression and suppresses CD8+ T-cell immunity via EP2/EP4 (`PMID:41465616`, `PMID:41210682`, `PMID:43027797`).
- **Dosing Regime Recommendation:** **Intermittent/pulsed** or **locally delivered** dosing (e.g., short `t1/2` once-weekly/cycles or intra-articular/topical as in `PMID:41308124`, `PMID:42748895`) is strongly preferred over indefinite daily systemic blockade in elderly populations with elevated baseline adenoma/cancer incidence. Note Epirium Bio is nonetheless testing **24-week daily oral `MF-300`** (`75 mg` & `200 mg QD`, `NCT07921420`) after Phase 1 (`NCT07613684`)—meaning any follow-on candidate must show **clear potency, selectivity, and safety-margin superiority** over `MF-300`.

---

## 7. Consolidated FTO & Liability Matrix

| Dimension | Finding | Severity | Required Gate / Mitigation |
| :--- | :--- | :---: | :--- |
| **FTO / Patents** | `AI_PERI_08` novel; `WO2002034718A1`/`EP1328514A1` (~expired, NR2B); watch `US-11345702-B1` (indole-CO-pip, 15-PGDH) | **Moderate** | Full Google Patents/WIPO Markush claim chart before synthesis (resolve HTTP 429 gap). |
| **Cross-Target Selectivity** | **`CHEMBL124873` (`84.3%` sim) = `16–39 nM` NR2B antagonist**; `0` COOH analogs tested | **HIGH** | GRIN1/GRIN2B `[3H]Ro 25-6981` + patch-clamp (`IC50 > 10 µM` required); H4 (`CHEMBL2047266`), TXNRD1, 5-HT/σ1/D2/μ-opioid panel. |
| **15-PGDH Potency / Assay** | No wet-lab data; NADH 340 nm interference/quenching risk; RMSD mismatch (`2.31` vs `1.224 Å`) | **HIGH** | Recombinant h15-PGDH orthogonal LC-MS/MS (PGE2→15-keto-PGE2) + SPR/ITC; reconcile MD logs. |
| **hERG / QT** | Anionic `para-COOH` lowers classic hERG risk vs basic amines, but NR2B class has cardiotox history (`PMID:41811034`) | **Moderate** | Automated/manual patch-clamp hERG (`IC50 > 30 µM`; margin `>30× Cmax,u`), Nav1.5, Cav1.2. |
| **AMES / Genotox** | `4-hydroxyindole` bioactivation potential (less severe than psilocin due to C2-carbonyl EWG) | **Moderate** | Mini-Ames ±S9 + micronucleus + HLM GSH-trapping (LC-MS/MS for iminoquinone/dione adducts). |
| **DILI / Metabolism** | Phenol UGT/SULT rapid clearance + benzoic acyl-glucuronide rearrangement + OATP1B1/1B3 uptake | **Moderate** | Hepatocyte clearance, acyl-glucuronide `t1/2` in buffer (`>3–5 h` target), BSEP inhibition, HepG2 tox (cf. `CHEMBL1518025` `4.47 µM`). |
| **PK / Oral Bioavailability** | Monoanion at pH 7.4 (`TPSA 93.6 Å²`) limits passive permeability; expect high PPB (`fu <= 0.01`) | **HIGH** | Caco-2/MDCK efflux, `PPB` (`fu`), rodent IV/PO PK, `Kp,uu` (check BBB permeation in aged/inflamed model). |
| **Chronic On-Target Safety** | Human `HPGD` LoF → PHO/clubbing/enteropathy; PGE2 → CRC/EP2/EP4 tumor promotion | **HIGH** | Favor pulsed/localized dosing; GI mucosal safety + colonoscopy/adenoma exclusion in aging trials. |

**Bottom Line:** Downgrade from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`**. Synthesizing and advancing `AI_PERI_08` should be gated on: (1) legal Markush clearance of `US-11345702-B1` & `WO202*` 15-PGDH filings, (2) orthogonal h15-PGDH `IC50 <= 10–30 nM` confirmation, and (3) clean **NR2B/GRIN2B** (`>100×` margin), **hERG**, **Ames ±S9**, **GSH-trapping**, **acyl-glucuronide**, and **`fu` / `Kp,uu`** profiling.