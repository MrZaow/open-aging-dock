<!-- task_key=deep_red_team:15pgdh_AI_DES_5e025525:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `AI_DES_5e025525` (`PIP-AMIDE-ACID`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `DOWNGRADE_RISK` (revises Round 2 `PROMISING_NOVEL`; **not** a confirmed `PATENT_BLOCK`).  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; `CHEMBL1293255`; `UniProt: P15428`; PDBs `2GDZ`, `8CVN`, `9PFL`).

---

## 1. Identity, Physicochemical Profile & Data-Hygiene Audit

- **SMILES:** `N#Cc1cccc(C2CCCN(C(=O)Cc3ccc(C(=O)O)cc3)C2)c1`
- **Systematic Name:** 4-[2-[3-(3-cyanophenyl)piperidin-1-yl]-2-oxoethyl]benzoic acid
- **Computed Exact Properties:** Formula `C21H20N2O3` | MW **348.40 Da** (exact mass `348.1474 Da`) | Heavy atoms `26` | Rings `3` (2 aryl, 1 piperidine) | DBE/DoU `13` | `Fsp3 = 0.286` (6/21 carbons) | Ertl TPSA **`81.40 Å²`** neutral (`~84.23 Å²` carboxylate anion at pH 7.4: nitrile `23.79` + tert-amide `20.31` + COOH `37.30` / COO⁻ `~40.13`) | HBD `1` | HBA `3` (Lipinski N+O `5`) | Rotatable bonds `4` | **Unassigned chiral center at piperidine C3 (racemate)**. *(Note: RDKit unavailable locally; PubChem PUG REST returned HTTP 429; exact-name web/ChEMBL queries found no registry entry.)*
- **Pre-Fetch Data-Hygiene Flag (CRITICAL):** All **6** pre-fetched ClinicalTrials.gov entries (`NCT03860844`, `NCT00402727`, `NCT00488189`, `NCT02466438`, `NCT06972537`, `NCT00044928`) are **false positives** caused by `"PIP"` matching **piperacillin-tazobactam (`PIP-TAZO`/Tazocin/Zosyn)** or unrelated leukemia chemo (`NCT03860844`, isatuximab). True clinical comparator for 15-PGDH aging indications is oral **MF-300** (Epirium Bio; Phase 2b sarcopenia **`NCT07921420`**, 75 mg & 200 mg QD × 24 wks).
- **In Silico Docking/MD Scrutiny:** `consensus_kcal = -10.959` (`NAD302`, `GLN148`, `ASN95`, `GLY184`, `LEU139`, `ALA140`, `ILE190`, `LEU191`, `ILE194`, `MET213`) lacks experimental biochemical validation. **`md_rmsd_mean_A = 2.882 Å`** is borderline elevated (approaching a 3.0 Å stability cutoff) despite `md_interaction_kcal = -38.7`, and was simulated without explicit resolution of the `R`/`S` C3 stereoisomers.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No exact structure match for `AI_DES_5e025525` was retrieved in Google Patents/web or ChEMBL searches (`>= 0.70` Tanimoto = **0 hits**). Crucially, commercial 15-PGDH estates center on **structurally distinct scaffolds**, though **un-inspected full Markush claims** and **method-of-use (MoU)** patents create residual FTO risk requiring formal counsel review (SciFinder/Reaxys/Orbit).

| Patent / Pub | Assignee / Inventors | Structural Class / Representative Compound | Potency Benchmark | FTO Risk to `AI_DES_5e025525` |
| :--- | :--- | :--- | :--- | :--- |
| **`US9790233B2` / `US9789116B2` / `US10869871B2`** (`WO2013158649`) | Case Western / UT System → Rodeo → Amgen | Thienopyridyl/thienopyrimidyl sulfoxides (`SW033291` `CHEMBL4061483`; `(+)-SW209415` `CHEMBL4070789`) | `Ki = 0.06–0.1 nM`; `IC50 = 0.76–1.3 nM` (`PMID:28398755`, `PMID:29472361`) | **Low (CoM)** — distinct core; check broad MoU claims for regeneration |
| **`WO2021151014A1` / `US11345702B1`** (`CHEMBL5729136`) | Myoforte Therapeutics (R. Rai, R. Booth, M. Green) | N-aryl fused 5,6-bicyclic (indole/azaindole) **piperidine amides** (`CHEMBL5915247`, `CHEMBL5856725`) | `IC50 = 0.5–0.6 nM` (129 rows in ChEMBL) | **Low–Moderate (CoM)** — shares **piperidine tert-amide** & optional cyanophenyl motif; lacks fused bicyclic core |
| **`WO2024233563A1`** (`PMID:40104792`, `CHEMBL6115043`) | Amgen Inc. | 5,6- and 6,6-fused bicyclic alcohols/ethers/amides (`CHEMBL6170291`, `CHEMBL6151495`) | `IC50 = 0.05–0.30 nM` (`ACS Med Chem Lett` 2025) | **Low (CoM)** — distinct fused bicyclic scaffold |
| **`WO2024158929A1` / `WO2024158931A1`** & `MF-300` | Epirium Bio, Inc. | Proprietary 15-PGDH inhibitors (`MF-300` exact SMILES **undisclosed** publicly) | Phase 1 SAD 75–800 mg, MAD 75–200 mg QD (`T1/2 12.2–15.9 h`) | **Moderate (Residual Markush)** — must verify `MF-300` & claim scope |
| **`US20240100027A1`** (`PMID:41308124`) | Stanford University (Blau/Bhutani) | Method-of-use: 15-PGDH inhibition for **joint/cartilage regeneration & OA** (`Science` 2025/2026) | N/A (MoU patent) | **Moderate–High (MoU)** — blocks un-licensed OA/cartilage indications |

*Additional check:* `CHEMBL1156934` (`PMID:20122835`, thiazolidinediones) is structurally unrelated. **Conclusion:** Composition-of-matter appears open (not `PATENT_BLOCK`), **but** piperidine-amide overlap (`US11345702B1`), undisclosed `MF-300`/Epirium PCT claims, and Stanford MoU claims (`US20240100027A1`) require formal legal claim-charting prior to clinical investment.

---

## 3. ChEMBL Close-Analog Selectivity & Off-Target Audit

ChEMBL REST similarity search returned **0 analogs at ≥ 70%**, **17 analogs at ≥ 50%** (max **54.2%**), and **104 analogs at ≥ 40%**. Crucially, **only one ≥ 40% analog hits 15-PGDH (`CHEMBL1293255`)**, and it is weak (`28.2 µM`). Substructure search for `3-(3-cyanophenyl)piperidine` returned **35 entries**, dominated by CNS **D2/D3/5-HT1A** ligands (`PMID:8064801`) — NOT SDR enzymes.

| ChEMBL ID | Tanimoto | Scaffold Relation | Key Target Activity (`nM`) | Source / Relevance |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL93646`** | `54.2%` | `N`-phenethyl `3-(3-CN-Ph)`-pip (`ALogP 3.98`) | `D2` (`CHEMBL217`) `Ki = 22`; `D3` `Ki = 59`; `5-HT1A` `Ki = 120` | `PMID:8064801` — basic amine drives GPCR risk |
| **`CHEMBL94811`** | `52.5%` | `N`-phenylpropyl `3-(3-CN-Ph)`-pip | `D2` `Ki = 29`; `D3` `Ki = 36`; `5-HT1A` `Ki = 180` | `PMID:8064801` — basic amine GPCR series |
| **`CHEMBL92183`** | `51.7%` | `(S)`-`N`-propyl (`(−)-DS121`-like) | `D2` `Ki = 119`; `D3` `Ki = 249`; `5-HT1A` `Ki > 10,000` | `PMID:8064801` — preferential autoreceptor ligand |
| **`CHEMBL1554230`** | `51.7%` | `(R)`-enantiomer of `CHEMBL92183` | `TSHR` `158.5`; `M1` `10,000`; `CYP2D6` `AC50 = 31,623` | Confirms **stereospecific** off-target shifts |
| **`CHEMBL93682`** | *(substruct.)* | **Free `(S)`-`3-(3-CN-Ph)`-pip (deacylated)** | `D2` (`CHEMBL217`) `Ki = 314`; `D3` `Ki = 631`; `5-HT1A` `8,000` | **Potential amide-cleavage metabolite!** |
| **`CHEMBL4593525`** | `50.8%` | Acylated `3-(3-CN-Ph)`-azetidine + **cyanamide** | **USP30/UCHL30** `IC50 = 100–550` | `WO2018060689A1` / `US11014912B2` (covalent CN) |
| **`CHEMBL1492237`** | `51.9%` | Unsubstituted phenylacetyl-phenylpip | `DNA pol β` `708`; `miR-21` `9,268`; `ALDH1A1` `25,119` | Weak promiscuity control (no CN/COOH) |
| **`CHEMBL4303229`** | `50.0%` | Acylated 3-arylpip **carboxylic acid** | No potent human hit (`SARS-CoV-2` 9% inh.) | Closest neutral-amide-acid comparator |
| **`CHEMBL1385844`** | `42.6%` | `4-MeO-PhCH2CO-(2-Me-pip)` | **15-PGDH** `Potency = 28,184` (**`28.2 µM`**) | `CHEMBL1614038` (PubChem qHTS) — **weak!** |
| **`CHEMBL93570`** | *(substruct.)* | `N`-thienyl `3-(3-CN-Ph)`-pip | `D2` `Ki = 11`; `D3` `Ki = 56`; `5-HT1A` `Ki = 320` | Strongest D2 hit in substructure |

**Red-Team Selectivity Assessment:**
1. **Parent D2/D3/USP30 clearance is directionally sound:** Removing the protonated piperidine amine eliminates the `Asp3.32` salt bridge required for `D2`/`D3`/`5-HT1A` binding and reduces classic basic-amine hERG risk; replacing the electrophilic **cyanamide** (`N–C#N`, `CHEMBL4593525`) with a stable **benzonitrile** (`Ar–C#N`) eliminates covalent USP30 reactivity.
2. **Residual metabolic reversion hazard (`CHEMBL93682`):** Tertiary piperidine amides are relatively stable to plasma esterases, but hepatic **amidase/CYP-mediated N-deacylation** must be monitored in hepatocytes (`MetID`), because cleavage regenerates **`CHEMBL93682`** (`D2 Ki = 314 nM`, `D3 Ki = 631 nM`).
3. **Unresolved SDR/COX/transporter selectivity:** Screen against closely related short-chain dehydrogenases (`HSD17B`, `CBR1`, `DHRS`, `ALDH1A1`), `COX-1`/`COX-2`/`mPGES-1` (phenylacetamide/acid motif), `OAT1`/`OAT3`/`OATP1B1`/`OATP1B3`, and `SLCO2A1`/PGT.

---

## 4. PK, Unbound `Cmax` Math & Structural/Translational Liability Matrix

### 4.1 The Cytosolic-Target / Carboxylic-Acid Paradox
Human 15-PGDH is **cytosolic**. The para-benzoic acid (`pKa ~4.0–4.2`, est.) is **`>99.9%` ionized at pH 7.4**, yielding an estimated `ΔlogD7.4 ≈ −3.2 to −3.4` relative to neutral `cLogP` (putting `LogD7.4` in the low `-0.7 to +0.4` range, *est.*; pending RDKit/shake-flask measurement). While restricting CNS entry (beneficial against D2/D3 effects), this mirrors the **exact SAR liability noted for 15-PGDH carboxylic acid analogs**: weak passive permeability (`Kpuu,cell < 0.1–0.3` est. absent active import via `SLCO2A1`), potential **renal OAT1/OAT3 tubular secretion**, high HSA binding (`fu ~0.01–0.05` typical for aryl-benzoic acids), and steep cell-based potency shift.

### 4.2 Quantitative Free-Concentration (`Cmax,u`) Feasibility Matrix
*(MW = `348.40 g/mol` ⇒ `1 nM = 0.3484 ng/mL`; target occupancy `80–90%` requires `Cmax,u = 4–9 × IC50` assuming rapid equilibrium, ignoring `Kpuu,cell < 1` penalty.)*

| Potency Scenario (`IC50`) | Required `Cmax,u` (80–90% inh.) | Total `Cmax` if `fu = 0.02` | Total `Cmax` if `fu = 0.05` | If `Kpuu,cell = 0.2` (`fu = 0.02`) | Translational Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A. Best-in-class (`1 nM`, SW209415-like)** | `4–9 nM` (`1.4–3.1 ng/mL`) | `200–450 nM` (`70–157 ng/mL`) | `80–180 nM` (`28–63 ng/mL`) | `1.0–2.25 µM` (`348–784 ng/mL`) | **Feasible**; wide hERG margin (`>1,000×` if `IC50,hERG >10 µM`) |
| **B. Moderate hit (`100 nM`)** | `400–900 nM` (`139–314 ng/mL`) | `20–45 µM` (`7.0–15.7 µg/mL`) | `8–18 µM` (`2.8–6.3 µg/mL`) | `100–225 µM` (`34.8–78.4 µg/mL`) | **Marginal/High Dose**; DILI/OAT/DDI & AG load risk |
| **C. HTS analog (`28.2 µM`, `CHEMBL1385844`)** | `113 µM` (80% inh.) | **`5.64 mM` (`1.96 mg/mL`)** | `2.25 mM` (`785 µg/mL`) | **`28.2 mM`** | **Unachievable** — must hit `<50 nM` |

*Clinical comparator:* **MF-300** (`NCT07921420`) achieved dose-dependent exposure in Phase 1 (`SAD 75–800 mg`, `MAD 75–200 mg QD × 5 d`, `Tmax 1.17–2.58 h`, `T1/2 12.2–15.9 h`, elevated urinary `PGE2`/reduced `PGE-MUM`, mild–moderate AEs, no SAEs). **Chronic vs. Pulse Feasibility:** Chronic daily dosing for aging/sarcopenia demands low dose (`<50 mg/day` target to minimize idiosyncratic DILI burden), whereas **pulsed/intermittent or local intra-articular dosing** markedly mitigates systemic on-target risk.

### 4.3 Comprehensive FTO & Liability Summary Table

| Liability Domain | Status / Severity | Evidence & Quantitative Rationale | Mandatory De-Risking Assay |
| :--- | :--- | :--- | :--- |
| **FTO / Patent (CoM & MoU)** | **Medium (Residual)** | No exact hit; CoM distinct from `US11345702B1`/`WO2024233563A1`/`US9790233B2`; undisclosed `MF-300` & Stanford MoU **`US20240100027A1`** | Full Markush claim-chart (Orbit/SciFinder) + MoU review |
| **Permeability / Intracellular PK** | **High** | Cytosolic target + `>99.9%` anionic `-COO⁻` (`pKa ~4.0–4.2` est.); `Kpuu,cell` penalty | Biochemical vs. whole-cell `IC50` shift, Caco-2/MDCK (+efflux), `PPB` |
| **Chirality (C3 Stereocenter)** | **High** | Unassigned racemate; `15-PGDH` & `3-Ar-pip` series strongly stereoselective (`PMID:28398755`, `8064801`) | Chiral separation + `(R)`/`(S)` eutomer enzyme & ADME profiling |
| **On-Target Chronic Cancer/PHO** | **High (Chronic)** | Human *HPGD* LOF → **PHO (`OMIM 259100`)**: clubbing, periostosis (`PMID:18500342`, `21426412`). `Hpgd−/−;ApcMin/+` → **7.6–8× colon tumors** (`PMID:16880406`). *(Acute/7-mo `SW209415` clean: `PMID:29472361`.)* | Exclude FAP/colorectal polyp history; GI endoscopy/Ki-67 in chronic tox; evaluate **pulsed or local** dosing |
| **DILI / Acyl Glucuronide (AG)** | **Low–Medium** | Benzoic acid AGs are *more* stable than arylacetic acids (e.g., diclofenac AG `t1/2 ~0.5–0.9 h` vs. `>3.6–4.0 h` low-risk threshold); no reactive cyanamide | AG buffer `t1/2` (pH 7.4, 37 °C), GSH/KCN trapping, BSEP, HepG2/spheroid |
| **hERG / QT** | **Low (Predicted)** | Neutral tert-amide + anion lacks basic-amine hERG motif; **untested** | Patch-clamp hERG (`IC50 >30 µM` target; `≥30×` `Cmax,u`), Nav1.5/Cav1.2 |
| **AMES / Genotox & Assay Artifacts** | **Unknown / Low PAINS** | No classic PAINS/cyanamide/nitro/aniline; aryl nitrile & amide generally AMES-clean, **untested**. Carboxylate may quench/precipitate only at >50 µM; check aggregation (DLS + Triton) | Mini-AMES ±S9, micronucleus, orthogonal LC-MS/PGE2 turnover assay |
| **Metabolite D2/D3 Reversion** | **Low–Medium** | Deacylation would form **`CHEMBL93682`** (`D2 Ki = 314 nM`, `D3 Ki = 631 nM`) | Human/rat hepatocyte MetID + quantitation of `CHEMBL93682` |

---

## 5. Recommended Gate Decisions (Before Lead Progression)

1. **Synthesize/resolve both `(R)` and `(S)` enantiomers** + neutral **bioisostere/prodrug comparators** (methyl/ethyl ester, primary amide, acylsulfonamide) to decouple active-site binding from the `-COOH` permeability penalty.
2. **Go/No-Go Biochemical & Cellular Gate:** Human 15-PGDH (`P15428`) `IC50 < 50 nM` **and** cellular PGE2-elevation `EC50 < 250 nM` (`<5×` shift), orthogonal LC-MS readout (no NADH optical artifacts), plus SDR/COX/OAT/D2/D3/5-HT1A/USP30 panel.
3. **Safety & FTO Gate:** `MetID` confirming minimal `CHEMBL93682` formation, AG `t1/2 > 4 h`, AMES −, hERG `IC50 > 30 µM`, formal Markush/MoU opinion covering `WO2021151014A1`, `WO2024158929A1`/`931A1`, `MF-300`, and `US20240100027A1`. Adopt **pulsed or localized** dosing regimens given `HPGD` PHO/GI-tumor suppression biology (`PMID:16880406`, `18500342`).