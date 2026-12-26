<!-- task_key=deep_red_team:15pgdh_CHEMBL113750:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Round 3): `15pgdh_CHEMBL113750`

**Verdict:** `DOWNGRADE_RISK` (downgraded from `PROMISING_NOVEL`)  
**Candidate:** `CHEMBL113750` | **PubChem CID:** `10640029` | **BindingDB:** `BDBM50091638`  
**IUPAC Name:** `5-[3-(4-benzylpiperidin-1-yl)prop-1-ynyl]-1H-indole`  
**InChIKey:** `BNDIBKWJLYSUCC-UHFFFAOYSA-N` | **Formula / MW:** `C23H24N2` / `328.46 Da` (exact `328.193949`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, `HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)  
**Modeling Inputs:** Consensus docking `-10.968 kcal/mol` (dispersion `0.925 kcal/mol`); MD `STABLE_BINDER` (RMSD `1.975 Å`, E_int `-36.79 kcal/mol`); `max_tanimoto = 0.1519`; `QED = 0.7027`; `Phase = Catalog`  
**PubChem Depositors:** Thomson Pharma, DiscoveryGate, NextBio, ChEMBL, Abbott Labs, BindingDB, MolGenie (`CAS RN`: none found)

> **Executive Summary:** Although `CHEMBL113750` is **not** blocked by any active 15-PGDH composition-of-matter (CoM) patent (legacy CoCensys/Warner-Lambert NMDA patents are expired, and `PMID:10978188` places the compound in 2000 public prior art), **novelty cuts both ways**: CoM exclusivity is forfeited while broad **method-of-use** claims (Stanford `AU2020291533B2`; Epirium `AU2024310849A1`) restrict aging/sarcopenia indications. Crucially, the prior Round-2 claim (*"seul hors-cible connu a 15 uM"*) misses a **severe polypharmacology SAR cliff** among `>= 0.70` Tanimoto analogs (`GluN2B Ki = 11 nM`, `sigma-1 Ki = 26 nM`, `sigma-2 Ki = 11 nM`), **ifenprodil-class hERG liability** (`IC50 = 100 nM`), a **ChEMBL `C#C` structural alert** (aryl-propargylamine metabolic/TDI liability), an extreme **CNS-penetrant amphiphile profile** (`XLogP = 5.0`, `TPSA = 19 Å²`), **zero docking contacts to catalytic `Tyr151`/`Ser138`/`Lys155`**, and **no experimental 15-PGDH potency or ADMET data**.

---

## 1. Patent, Freedom-to-Operate (FTO) & Prior-Art Audit

Searches across **Google Patents**, **PubChem PatentID cross-references**, **ChEMBL patent records**, and **EuropePMC (`SRC:PAT`)** establish **no exact CoM patent hit** for `CHEMBL113750` (`PubChem xrefs/PatentID`: HTTP 404 / 0 entries; Google Patents exact InChIKey `BNDIBKWJLYSUCC`: **0 hits**). Note: automated searches are **not** a formal legal FTO opinion; a Markush-claim sequence/structure search via CAS Registry/Derwent/Orbit is mandatory before synthesis.

| Patent / Publication | Assignee / Authors | Priority / Year | Status (as of 2026-12) | Scope vs `CHEMBL113750` | FTO Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PMID:10978188` (`10.1021/jm000023o`) | Wright et al., CoCensys (Pfizer) | 2000 | Public prior art | Discloses exact compound (`CHEMBL113750`) as NR1A/2B antagonist | **Kills CoM novelty** (`§102`); no exclusivity |
| `US6534522B2` | CoCensys / Warner-Lambert | 1995-12-22 | **Expired** (fee-related) | Broad NMDA Formula (I); `0` hits for `1H-indole`/`prop-1-ynyl` (`48×` `4-benzylpiperidin`) | **Clear** (expired) |
| `US6284774B1` | Warner-Lambert / CoCensys | 1998-06-26 | **Expired** (lifetime/fee) | 4-benzylpiperidine alkylsulfoxide heterocycles; `0` hits for `indole`/`propynyl` | **Clear** (expired) |
| `US9789116B2` | Case Western / UT System | 2013-10-15 | **Active** | Formula (V) `SW033291` thieno[2,3-b]pyridine class; `0` claim hits `indole`/`piperidine`/`benzyl` (`4×` `alkynyl` substituent) | **Low CoM risk** (distinct scaffold; `Tanimoto 0.1519`) |
| `US11345702B1` (`US20240262820A1` cont.) | Myoforte -> **Epirium Bio Inc.** | 2020-01-23 | **Active** | Formula IIq bicyclic carboxamide/`CF3` inhibitors (e.g., `CHEMBL5901364`, `IC50 = 57.4 nM`); `0` claim hits `indole`/`piperidine`/`alkynyl`/`benzyl` | **Low CoM risk** (non-overlapping linker/core) |
| `EP4377314A1` / `EP4376841A1` | **Epirium Bio Inc.** | 2021-07-28 | **Pending** | Bicyclic / pyrrolo[2,3-b]pyridine PGDH inhibitors (full claims unindexed in XML) | **Monitor** (bicyclic overlap check) |
| `AU2020291533B2` (`US20230210829A1`, `US20250002919A1` fam.) | **Stanford Univ.** | 2019-06-11 | **Active** (AU granted `2026-01-08`) | **Claim 1:** *any* 15-PGDH inhibitor directly blocking activity/expression for enhancing geriatric skeletal muscle | **HIGH Method-of-Use Barrier** (requires license for sarcopenia) |
| `AU2024310849A1` / `CA3296148A1` | **Epirium Bio Inc.** | 2023-06-28 | **Pending** | **Claim 1:** intermittent dosing of *any* 15-PGDH inhibitor to reduce toxicity vs QD dosing | **Moderate MoU Risk** (pulse-dosing claims) |

**Commercial Paradox:** `CHEMBL113750` offers **no CoM patent protection** (2000 prior art) yet encounters **active/pending indication-level FTO barriers** for both sarcopenia rejuvenation (Stanford) and toxicity-sparing intermittent dosing (Epirium Bio).

---

## 2. ChEMBL Close-Analog Selectivity & SAR Cliff (`>= 0.70` and `0.57–0.69` Tanimoto)

All `CHEMBL113750` bioactivity records derive from a single paper (`CHEMBL1133639`, `PMID:10978188`, *J. Med. Chem.* 2000; plus PubChem `AID 493017` Wombat BeliefDocking entry). **Crucially, ChEMBL maps several `NR1A/2AB` (typo for `NR1A/2B`) oocyte assays to `CHEMBL2015` (NR1) or `CHEMBL401` (NR2C); assay descriptions confirm subtype selectivity is specifically for `NR1A/2B` (`GluN2B`).**

| ChEMBL ID | Tanimoto | Key Modification vs `CHEMBL113750` | GluN1A/2B (Functional) | Human GluN2B (`Ki`) | Sigma-1 / Sigma-2 (`Ki`) | Other Off-Targets / PhysChem | Source Doc |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL113750`** | **100.0%** | **5-indole, prop-1-ynyl (C3)** | **`IC50 = 15,000 nM`** (`pCh 4.82`; 2A/2C `>100 µM`) | NT | NT | `XLogP 5.0`, `TPSA 19 Å²` | `CHEMBL1133639` |
| `CHEMBL114514` | **80.8%** | **+1 CH2** (but-1-ynyl, C4) | **`IC50 = 630 nM`** (**24×**↑; `pCh 6.20`; 2A/2C `>100 µM`) | NT | NT | MW `342.49` | `CHEMBL1133639` |
| `CHEMBL114644` | **70.9%** | **Indole -> Indazole** (C->N) | **`IC50 = 380 nM`** (**39×**↑; `pCh 6.42`; 2A/2C `>100 µM`) | **`11.0 nM`** (`pCh 7.96`) | **σ1 `26.0 nM` / σ2 `11.0 nM`** | **`LogD7.4 = 4.17`** (LC-MS) | `CHEMBL1133639`, `CHEMBL5360654` |
| `CHEMBL117533` | 69.1% | 6-indole, but-1-ynyl | `IC50 = 6,100 nM` (`pCh 5.21`) | NT | NT | — | `CHEMBL1133639` |
| `CHEMBL117260` (`46b`) | 65.5% | Benzimidazolone, but-1-ynyl | **`IC50 = 5.3 nM`** (**2,830×**↑; `pCh 8.28`) | — (ratio `0.048` vs ifenprodil) | NT | **α1 `500 nM`, D2 `2,600 nM`**, rat oral `MED 10 mg/kg` | `CHEMBL1133639`, `CHEMBL1221329` |
| `CHEMBL116223` | 65.5% | 2-thio-benzimidazole, C4 | **`IC50 = 16.0 nM`** (`pCh 7.80`) | NT | NT | 2A `25 µM` | `CHEMBL1133639` |
| `CHEMBL115761` | 64.9% | Benzotriazole, C3 | **`IC50 = 420 nM`** (`pCh 6.38`) | NT | NT | — | `CHEMBL1133639` |
| `CHEMBL5435626` | 64.9% | Indazole regioisomer, C3 | NT | **`53.0 nM`** | **σ1 `12.0 nM` / σ2 `520 nM`** | — | `CHEMBL5360654` |
| `CHEMBL79904` (`9`) | 61.5% | Phenol, C3 | **`IC50 = 100 nM`** (`pCh 7.00`) | NT | NT | **α1 `1,500 nM`, D2 `1,700 nM`** | `CHEMBL1133639`, `CHEMBL1132273` |
| `CHEMBL5435194` | 57.4% | p-F benzyl + indazole, C3 | NT | **`13.0 nM`** | **σ1 `6.6 nM` / σ2 `13.0 nM`** | **`LogD7.4 = 4.35`**; RLM glucuronide | `CHEMBL5360654` |
| **`IFENPRODIL`** (`CHEMBL305187`) | *Proto.* | 4-benzylpiperidine prototype | NR2B selective (`Max Phase 2`) | — | **σ1 `IC50 = 3.9 nM`** | **hERG `IC50 = 100 nM`** (`CHEMBL1671772`); **cell `AC50 = 670 nM`** (`CHEMBL5291721`); D2 `>1 µM` | `CHEMBL1671772`, `CHEMBL5291721`, `CHEMBL1125775` |

*Key Takeaway:* `CHEMBL113750` sits inside a **privileged CNS polypharmacology series** (`GluN2B` / `σ1` / `σ2` / `α1-adrenergic` / `D2`). One single-atom edit (`CHEMBL114644`, `Tanimoto = 70.9%`) shifts affinity to **`11–26 nM`** (`PMID:37580890`). Notably, **`LogD7.4 = 4.17`** measured on the *more polar* indazole (`CHEMBL114644`) implies `CHEMBL113750` itself has **`LogD7.4 > 4.2–4.8`**.

---

## 3. Structural Alerts, Assay Interference & Binding-Mode Skepticism

- **ChEMBL Structural Alerts (API-verified):** Flagged **`triple bond` (`C#C`)** on `CHEMBL113750`, `CHEMBL114514`, `CHEMBL114644`, and `CHEMBL117533`. *(Note: local RDKit filters were unavailable in this environment; PAINS/Brenk were assessed structurally rather than programmatically.)*
- **Reactive Metabolite & TDI Alert (`Aryl-propargylamine`):** `Ar-C≡C-CH2-NR2` resembles propargylamine warheads (e.g., `selegiline` `CHEMBL972`, `rasagiline` `CHEMBL887`, approved covalent MAO-B inhibitors). Although internal alkynes are generally less reactive toward flavin-dependent MAO inactivation than terminal alkynes, **disubstituted aryl alkynes undergo CYP450-mediated oxidation (oxirene/ketene/α,β-unsaturated carbonyls)** risking **time-dependent CYP inactivation (TDI/MBI)**, glutathione-reactive adducts, and idiosyncratic **DILI**. The **C3-unsubstituted 5-substituted indole** and **unblocked benzylic CH2** add Phase I soft-spot/reactive-metabolite liabilities (`CYP3A4`/`CYP2D6`).
- **Assay Interference / PAINS:** No classical PAINS core (no rhodanine, quinone, catechol, or Michael acceptor). However, **`XLogP = 5.0` + `TPSA = 19 Å²` + basic piperidine** creates strong risk of **colloidal aggregation** (in non-detergent 15-PGDH biochemical assays), nonspecific membrane adsorption, and **false-positive hydrophobic docking enrichment**.
- **Binding-Site Red Flag vs UniProt `P15428`:** The predicted contact shell (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`) engages **only one** UniProt-annotated binding residue (**`GLN148`**) and **omits the entire catalytic triad**: **`Tyr151` (proton acceptor)**, **`Ser138`**, and **`Lys155`**, as well as `Gly186–Thr188`. By contrast, true sub-nM 15-PGDH inhibitors (`SW033291` `CHEMBL4061483`, `Ki = 0.1 nM`, `TPSA = 62.0 Å²`, `HBA = 5`; `SW209415` `CHEMBL5794676`, `PDB: 8CVN`/`9PFM`; `A1DEI` `PDB: 12YV`; `RLD` `PDB: 8CWL`; `A1CH2` `PDB: 9PFL`; `CHEMBL6170291`, `IC50 = 0.05–0.22 nM`, `PMID:40104792`) rely on ordered-water/polar H-bond networks (`PMID:34641449`, `PMID:43097690`). The `-36.79 kcal/mol` MD energy therefore risks being **hydrophobic/π-stacking bias** against `PHE185` and `NAD302`.
- **Note on Prior-Round `NLRP3` Flag:** `CHEMBL113750` has **zero NLRP3 bioassay records** in ChEMBL/PubChem. EuropePMC (`PMID:42676423`, `PMID:42375082`, `PMID:41332414`) links 15-PGDH and NLRP3 functionally via PGE2/inflammasome crosstalk, making NLRP3 a secondary biology read-out rather than a primary chemical off-target alert.

---

## 4. Quantitative PK, Unbound `Cmax,u` Margin & Safety/Clinical Audit

**No experimental PK, human dose, PPB, AMES, hERG, CYP, or DILI data exist for `CHEMBL113750`.** The table below benchmarks the verified **preclinical/clinical 15-PGDH landscape** (`SW033291`, `MF-300`) against modeled **`Cmax,u` exposure scenarios** for `CHEMBL113750` assuming typical basic-amine `PPB = 99%` (`fu = 0.01`, plausible given `XLogP = 5.0` and `CHEMBL114644 LogD7.4 = 4.17`) and target-engagement floor `Cmax,u >= 3 × IC50`:

| Compound / Scenario | `15-PGDH IC50 / Ki` | `Cmax,total` | `PPB` (`fu`) | **`Cmax,u`** | `Cmax,u / Potency` | Margin vs `CHEMBL113750` NR1A/2B (`15 µM`) | Margin vs Ifenprodil hERG (`0.10 / 0.67 µM`) | Margin vs `CHEMBL114644` σ1 (`26 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`SW033291` (`CHEMBL4061483`, mouse, verified)** | `2.2 nM` / **`0.1 nM`** | `1.50 µM` (`AUC 3,353 nM·h`) | `99.98%` (`0.0002`) | **`0.30 nM`** (`AUC_u 0.67 nM·h`) | **`3.0× Ki`** / `0.14× IC50` | N/A (`T1/2 = 1.38 h`, sol `0.3 µg/mL`) | N/A | N/A |
| `CHEMBL113750` @ **Weak Hit (`10 µM`)** | `10 µM` (hyp.) | `3,000 µM` (`fu 0.01`) | `99%` (`0.01`) | `30.0 µM` | `3.0×` | **`0.50×`** (toxic!) | **`0.003×` / `0.02×`** | **`0.001×`** |
| `CHEMBL113750` @ **Mod. Hit (`1.0 µM`)** | `1.0 µM` (hyp.) | `300 µM` (`fu 0.01`) | `99%` (`0.01`) | `3.0 µM` | `3.0×` | **`5.0×`** (narrow) | **`0.033×` / `0.22×`** | **`0.009×`** |
| `CHEMBL113750` @ **Lead (`0.10 µM`)** | `0.10 µM` (hyp.) | `30 µM` (`fu 0.01`) | `99%` (`0.01`) | `0.30 µM` | `3.0×` | `50×` | **`0.33×` / `2.2×`** | **`0.087×`** |
| `CHEMBL113750` @ **Optimized (`10 nM`)** | `0.01 µM` (hyp.) | `3.0 µM` (`fu 0.01`) | `99%` (`0.01`) | `0.030 µM` | `3.0×` | `500×` | **`3.3×` / `22×`** (<<30×!) | **`0.87×`** |

**Physicochemical & Clinical Liabilities:**
- **hERG / QTc & Phospholipidosis (CAD):** `TPSA = 19 Å²`, `XLogP = 5.0`, `Fsp3 = 0.304`, basic piperidine mimics classic hERG/CAD motifs (ifenprodil `hERG IC50 = 100 nM`). Even after an unproven 100–1,000× optimization to `10 nM`, proxy hERG margin (`3.3×`) fails the **>= 30×** ICH S7B threshold by an order of magnitude. Benzylpiperidine ureas also carry documented **CYP2D6** inhibition risk (e.g., `DPC168`, `PMID:17418570`).
- **Clinical Benchmark (`MF-300`, Epirium Bio):** `NCT07613684` (Phase 1 SAD/MAD, completed Oct 2025, `n = 100`, SAD `75–800 mg`, MAD `75–200 mg`, food effect `500 mg`); `NCT07921420` (Phase 2b age-related sarcopenia, not yet recruiting, `n = 225`, `75/200 mg QD × 24 wk`, est. start `2027-01`).
- **On-Target Aging / Chronic vs Pulse Risk:** While `15-PGDH` inhibition rejuvenates muscle/cartilage (`PMID:26068857`, `PMID:33303683`, `PMID:41308124`, `PMID:43176735`) and shows neuroprotection (`PMID:42398271`), **chronic systemic PGE2 elevation** raises **tumorigenesis/immune-suppression risks** (`HPGD` loss in CRC/gastric/PDAC; `PMID:43027797`, `PMID:43000400`, `PMID:42626236`) and phenocopies **hereditary `HPGD` loss-of-function** (*primary hypertrophic osteoarthropathy*: digital clubbing, periostosis, pachydermia; `PMID:37705574`). Notably, Epirium Bio filed `AU2024310849A1` specifically for **intermittent dosing** to mitigate QD toxicity. Because `CHEMBL113750` is **heavily CNS-penetrant** (`TPSA = 19 Å²`), chronic dosing in older polymedicated adults is **unacceptable** without peripheral restriction or localized/pulse delivery (e.g., topical nanotherapy, `PMID:42748895`).

---

## 5. Consolidated FTO & Liability Matrix and Gate-Keeping Plan

| Risk Domain | Rating | Primary Evidence | Required Go/No-Go Experiment |
| :--- | :---: | :--- | :--- |
| **CoM Patent / Exclusivity** | **Amber** | No active CoM hit; expired `US6534522B2`/`US6284774B1`; `PMID:10978188` destroys novelty | Scaffold-hop off 4-benzylpiperidine/propargylamine for patentable IP |
| **Method-of-Use FTO** | **Red** | Stanford `AU2020291533B2` (granted), Epirium `AU2024310849A1` (pending) | Legal claim-charting (US/EP/AU); consider non-sarcopenia / topical niche |
| **On-Target Validation** | **Unproven** | Zero wet-lab IC50; missing `Tyr151`/`Ser138`/`Lys155` contacts; `XLogP 5` risk | Recombinant human 15-PGDH IC50 ± `0.01%` Triton X-100 (vs `SW033291`) |
| **GluN2B / σ1 / σ2 / α1 / D2** | **Red** | `CHEMBL114644` (`11/26/11 nM`), `CHEMBL114514` (`630 nM`), `CHEMBL117260` (`5.3 nM`) | Safety panel: human GluN2B, σ1, σ2, α1A, D2, MAO-A/B (`<1 µM` = kill) |
| **hERG / QTc / CAD** | **Red** | Ifenprodil `hERG IC50 = 100 nM`; `XLogP 5.0`, `TPSA 19 Å²`, basic amine | Manual patch-clamp hERG (`IC50 >= 30 × Cmax,u` required) + phospholipidosis |
| **AMES / DILI / CYP TDI** | **High Risk** | ChEMBL `triple bond` (`C#C`) alert; propargylamine/indole bioactivation; no data | Ames (TA98/TA100 ±S9), CYP2D6/3A4 IC50 & **TDI shift**, GSH trapping, HLM `CLint` |
| **Chronic Aging On-Target** | **Amber-Red** | `HPGD` PHO phenocopy (`PMID:37705574`), CRC/tumor PGE2 (`PMID:43027797`), `AU2024310849A1` | Pulse/intermittent dosing PK/PD; avoid chronic high CNS exposure |

**Decision & Next Steps:** **DOWNGRADE to `DOWNGRADE_RISK` (deprioritize vs polar non-alkynyl scaffolds).** Do **not** invest in GPU MD refinement before purchasing/testing `CHEMBL113750` in a detergent-controlled **human 15-PGDH biochemical IC50** assay with `SW033291` as positive control. If confirmed potent (`IC50 < 1 µM`, Hill slope ~1.0, detergent-insensitive), immediately run **hERG**, **GluN2B/σ1/σ2/MAO-A/B**, **CYP2D6 + TDI**, **GSH trapping**, **Ames**, and **plasma protein binding (`fu`)**. If inactive (`IC50 > 10 µM`) or polypharmacological, **terminate immediately** — prioritize polar, non-alkynyl scaffolds engaging the `Tyr151–Ser138–Gln148` catalytic network (cf. `PMID:43097690`).

**Verified References:** `PMID:10978188`, `PMID:37580890`, `PMID:17418570`, `PMID:26068857`, `PMID:28398755`, `PMID:33303683`, `PMID:34641449`, `PMID:40104792`, `PMID:41308124`, `PMID:42398271`, `PMID:42748895`, `PMID:43097690`, `PMID:43176735`, `PMID:37705574`, `PMID:43027797`, `PMID:43000400`, `PMID:42626236`, `NCT07613684`, `NCT07921420`, `UniProt:P15428`, `PDB:2GDZ/8CVN/8CWL/12YV/9PFL/9PFM`.