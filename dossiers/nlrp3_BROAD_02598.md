# Primary Audit Dossier: LY2157299 (Galunisertib) vs. NLRP3 (`nlrp3_BROAD_02598`)

- **Audit Tier:** Tier 1 `primary_audit` (Clinical Repurposing Assessment)
- **Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable as `CHRONIC_DAILY_CANDIDATE` or geroprotective `INTERMITTENT_PULSE_ONLY`; oncology-only 14d-on/14d-off regimen with intensive cardiac surveillance)*
- **Bottom Line:** Although direct NLRP3 binding of LY2157299 (`CHEMBL2364611`) is **literature-novel** (0 ChEMBL assays; 0 direct EuropePMC title/abstract hits) and docks stably into the canonical NACHT allosteric pocket, it is an **unapproved, Lilly-discontinued (Jan 2020) ATP-competitive multi-kinase inhibitor** whose primary ALK5/TGFBR1 blockade causes **severe heart-valve hemorrhage/degeneration and aortic remodeling across species**, requiring intermittent 14d-on/14d-off oncology dosing with bimonthly echocardiography. Furthermore, nanomolar off-target inhibition of **RIPK3 (`11 nM`), ACVR1B/ALK4 (`16 nM`), MINK1 (`18 nM`), RIPK2 (`38 nM`), and TGFBR1 (`79 nM`)** completely confounds any putative NLRP3 anti-inflammatory benefit at clinically attainable concentrations.

---

## 1. Compound Identity & Physicochemical Profile

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / Code** | Galunisertib (`LY2157299`; clinical salt: monohydrate) | ChEMBL / EuropePMC |
| **CAS Number** | **`700874-72-2`** (freebase) | Wikidata `Q27077768`; `PMID:41378210`, `PMID:38545257` |
| **Identifiers** | ChEMBL **`CHEMBL2364611`** · PubChem **`10090485`** · DrugBank **`DB11911`** · FDA UNII **`3OKH1W5LZE`** | ChEMBL / Wikidata `Q27077768` |
| **Canonical SMILES** | `Cc1cccc(-c2nn3c(c2-c2ccnc4ccc(C(N)=O)cc24)CCC3)n1` | Exact match: task JSON & ChEMBL |
| **InChIKey** | `IVRXNBXKWIJUQB-UHFFFAOYSA-N` | ChEMBL / Wikidata |
| **Formula / MW** | `C22H19N5O` · **`369.43 Da`** (freebase); monohydrate **`387.44 Da`** | ChEMBL (`CHEMBL2364611`) / calc |
| **Physchem** | aLogP `3.51` · TPSA `86.69 Å²` · HBD `1` · HBA `5` · RB `3` · Arom. rings `4` · Ro5 violations `0` · QED `0.60` (`0.5986`) | ChEMBL / Task JSON |
| **Max Clinical Phase** | Phase 2/3 completed (`NCT02008318`); **unapproved** (`first_approval: null`) | ChEMBL / ClinicalTrials.gov |
| **Development Status** | Discontinued by Eli Lilly in **January 2020** (`NCT03470350` withdrawn: *"No study drug available"*) | ClinicalTrials.gov / public record |

---

## 2. Target Novelty, Structural Docking & Conserved Pocket Audit

- **Target:** Human NLRP3 (`CHEMBL1741208`, UniProt **`Q96P20`**, `NLRP3_HUMAN`, 1,036 aa).
- **Direct Bioactivity Novelty:** ChEMBL query `CHEMBL2364611 × CHEMBL1741208` returned **`0` records**. EuropePMC `TITLE:(galunisertib OR LY2157299) AND ABSTRACT:(NLRP3 OR inflammasome)` returned **`0` hits**. `ABSTRACT:(galunisertib OR LY2157299) AND ABSTRACT:NLRP3` returned **`1` hit** (`PMID:35279552`, DOI `10.1016/j.bioorg.2022.105715`, *Bioorg Chem* 2022), in which a comparator pyrazole (`J-1063`) outperformed LY2157299 in liver fibrosis via TGF-β/Smad and downstream NLRP3 suppression—**not** a direct LY2157299–NLRP3 binding report. Broader full-text co-mentions reflect pathway reviews only.
- **Computational Pose & Pocket Mapping:** Consensus docking `-9.43 kcal/mol` (`conf1 = -9.622`, `conf2 = -9.237`), `max_tanimoto = 0.1889` vs. known NLRP3 ligands (distinct dihydropyrrolopyrazole scaffold), `contacts = 9` (`polar = 2`), MD **`STABLE_BINDER`** (`RMSD = 1.292 Å`, `MD interaction = -31.45 kcal/mol`). The 10 contacting residues (`ALA227, ALA228, ARG351, ARG578, GLU629, LEU628, MET661, PHE410, PHE575, PRO352`) map to the **canonical NACHT-domain allosteric CRID3/MCC950 pocket** (structural references: PDB `7PZC`, 3.9 Å cryo-EM, `PMID:35114687`, DOI `10.1038/s41586-022-04467-w`; PDB `7ALV`, 2.835 Å X-ray, `PMID:34687713`, DOI `10.1016/j.jmb.2021.167309`; reviews `PMID:36669831`, `PMID:40374417`). Active disk (`8EJ4`) and NEK7-bound (`6NPY`) structures provide additional context.
- **Critical Caveat:** Docking/MD stability is **not** proof of binding. NLRP3's hydrophobic/cationic NACHT cleft often scores planar fused heteroaromatics favorably, and **benchmark inhibitor MCC950 itself stalled clinically due to hepatotoxicity** (`PMID:40374417`, `PMID:41983452`).

---

## 3. ChEMBL Pharmacology & Confounding Off-Target Kinase Matrix

From `448` ChEMBL bioactivities on `CHEMBL2364611` (notably Klaeger et al. 2017 Kinobeads, `CHEMBL3991601`, `PMID:29191878`, DOI `10.1126/science.aan4368`; Jin et al. 2014, `CHEMBL3259733`, `PMID:24786585`; *Bioorg Med Chem* 2018, `CHEMBL4184264`, `PMID:29422332`):

| Target (ChEMBL ID) | Assay Readout | Potency | Translational / Inflammasome Impact |
| :--- | :--- | :--- | :--- |
| **RIPK3** (`CHEMBL1795199`) | Kinobeads `Kd` | **`11.0 nM`** | Drives necroptosis & RIPK3–NLRP3 axis (`PMID:40953735`, `PMID:42346025`); major assay confound |
| **ACVR1B / ALK4** (`CHEMBL5310`) | Kinobeads `Kd` / `IC50` | **`16.0 nM`** / `199 nM` | Activin signaling off-target; class toxicity contributor |
| **MINK1** (`CHEMBL5518`) | Kinobeads `Kd` | **`18.0 nM`** | **Directly primes NLRP3 inflammasome in macrophages** (`PMID:34480147`); **severe phenotypic confound** |
| **RIPK2** (`CHEMBL5014`) | Kinobeads `Kd` / `IC50` | **`38.0 nM`** / `44.0 nM` | NOD1/2 innate immune kinase; NF-κB/cytokine confound |
| **TGFBR1 / ALK5** (`CHEMBL4439`) | `Kd` / `IC50` (WT; T204D) | **`79.0 nM`** / `50–290 nM` (`4.1 nM` T204D) | **Primary target**; SMAD2/3 cell `EC50 = 47.7 nM`; drives valvulopathy/aortic tox |
| **MAP4K4** (`CHEMBL6166`) | `IC50` / Kinobeads `Kd` | `263–280 nM` / `1,693 nM` | JNK/inflammatory kinase signaling |
| **MAPK14 / p38α** (`CHEMBL260`) | `IC50` / Kinobeads `Kd` | `405–783 nM` / `>30,000 nM` | Assay-dependent; suppresses NF-κB/pro-IL-1β priming |
| **KDR / VEGFR2** (`CHEMBL279`) | `IC50` | `442 nM` | Anti-angiogenic / CV endothelial liability |
| **GAK** (`CHEMBL4355`) | Kinobeads `Kd` | `495 nM` | Clathrin-mediated trafficking / off-target |
| **TNIK** (`CHEMBL4527`) | Kinobeads `Kd` | `1,208 nM` | Wnt/JNK pathway |
| **TGFBR2** (`CHEMBL4267`) | `IC50` | `1,300 nM` | Weak secondary TGF-β receptor inhibition |
| **NEK7** (`CHEMBL4849`) | Kinobeads `Kd` | `>30,000 nM` | Clean negative control: **no** NEK7 binding |
| **NLRP3** (`CHEMBL1741208`) | — | **Not tested (`0` assays)** | Completely unvalidated experimentally |

*(Minor weak binders: `CSNK1E` `7.9 µM`, `COQ8A` `12.2 µM`, `CSNK1D` `16.2 µM`, `CSNK1A1` `19.4 µM`.)* Any cellular IL-1β/pyroptosis suppression by LY2157299 **cannot** be attributed to direct NLRP3 binding without cell-free biophysical confirmation (SPR/ITC/DSF) or `MINK1`/`RIPK3`/`TGFBR1` knockout controls.

---

## 4. Human Oral PK, ADME, Metabolism & Free-Concentration Math

*Note:* ChEMBL flags `oral: false` due to curation gaps for unapproved drugs; clinically, galunisertib monohydrate is an **oral** tablet (`PMID:25529192`, `PMID:27990167`, `PMID:25424852`). Because **no FDA/EMA label exists** and PubChem returned HTTP 429, absolute human `%F`, mass-balance excretion, exact human `fu`, CYP/UGT/SULT `fm`, and `Kp,uu,brain` are **not retrieved / unpublished** in the accessed open-access literature and are flagged as **Data Gaps** below.

| PK / Safety Parameter | Verified Value / Status | Reference / Note |
| :--- | :--- | :--- |
| **Clinical Oncology Regimen** | **`150 mg` oral BID (`300 mg/day`), 14 days on / 14 days off** (28-d cycle; 50% duty cycle) | `PMID:25529192`, `PMID:24868575`, `PMID:37507657` |
| **Oral Absorption / `%F`** | Qualitatively *"well absorbed"*; **exact human `%F` = Data Gap**; PPI-insensitive | `PMID:27990167` (`PMC5147053`), `PMID:25529192` |
| **`Tmax` / Food-Formulation** | `0.5–2 h` (`HSWG`); RC tablets delay `Tmax` ~1 h, `-22%` `Cmax`, bioequivalent `AUC` | `PMID:27990167` (`PMC5147053`) |
| **Single-Dose 150 mg `Cmax`** | Geom mean **`954 µg/L` (`2.58 µM` / `2,582 nM`, CV 89.7%)**; LSM `960 µg/L` (90% CI `686–1,345`) | `PMID:27990167` (`HSWG`, `n=14`) |
| **Steady-State `Cmax,ss` (D14)** | `300 mg/d`: **`990 ng/mL` (`2.68 µM`, CV 57%, C1)**; `800 ng/mL` (`2.17 µM`, C2). `160 mg/d`: `630 ng/mL` | `PMID:25529192` (`PMC4387272`) |
| **`AUC(0-∞)` / `CL/F` / `Vz/F`** | SD 150 mg: `4,740 µg·h/L` (`12.83 µM·h`) · `CL/F = 31.7 L/h` · `Vz/F = 505 L` | `PMID:27990167`; D14 300 mg/d `AUC = 3,730 ng·h/mL` |
| **Half-Life (`t1/2`)** | **`~8 h` (review mean) to `11.1 h` (SD HSWG, CV 47%)**; no 14-d accumulation; animal `0.3–2.26 h` | `PMID:27990167`, `PMID:25529192`, `PMID:26309397` |
| **Variability / Dose Prop.** | Dose-proportional `40–300 mg/d`; intra-/inter-patient CV `29%/42%` (AUC), `31%/55%` (`Cmax,ss`) | `PMID:25529192` |
| **First-Pass / CYP / UGT / SULT** | **Data Gap** (`fm` unpublished); **PK unaffected by EIAEDs** (enzyme-inducing AEDs) or PPIs in glioma | `PMID:25529192` (reduces acute CYP3A4-inducer concern) |
| **Plasma Protein Binding (`fu`)** | **Data Gap** (not published in retrieved open-access sources); sensitivity modeled below | Explicit gap — no fabricated value |
| **BBB / CNS Penetration** | **Data Gap** (no quantitative human `Kp,uu,brain` / CSF ratio retrieved); glioma trials used systemic pSMAD2 | `PMID:25424852`, `PMID:25529192` |
| **hERG / QTc / DILI** | **`hERG IC50` = Data Gap**; FHD (`n=79`) monthly ECG/Echo/troponin/BNP reported no drug-related CV toxicity; Phase 2/3 oncology SAEs confounded by disease (see §5) | `PMID:25488804` (`PMC4575352`); CT.gov |
| **Primary Tox (Preclinical)** | **Heart-valve hemorrhage/degeneration/inflammation (all 4 valves), aortic remodeling, physeal dysplasia, skin/gut inflammation (precancer risk)** | `PMID:26309397` (`PMC4539082`), `PMID:21859884` |
| **Repro / Genotox / Carc.** | **Data Gap** for formal Ames/carc reports; TGF-βRI blockade impairs embryonic CV/skeletal development and promotes chronic epithelial inflammation | `PMID:26309397` |

**Free-Concentration Math (`Cmax,u` vs. Docking Proxy & Verified Kinases):**
Converting the Vina consensus score (`-9.43 kcal/mol`) via `Kd = exp(ΔG / RT)` yields an **uncalibrated proxy `Kd ≈ 122 nM` at 298 K (`227 nM` at 310 K)** — range `88.5–169.5 nM` (`conf1/2`, 298 K). Using verified human Day 14 Cycle 1 **`Cmax,ss = 990 ng/mL = 2,680 nM`** (`150 mg BID`, `PMID:25529192`; `MW = 369.43 Da`), unbound exposure across hypothetical `fu` values is:

| Assumed `fu` *(Data Gap)* | `Cmax,u` (nM) | `Cmax,u / Kd_proxy` (122 nM) | `Cmax,u / TGFBR1 Kd` (79 nM) | `Cmax,u / RIPK3 Kd` (11 nM) | `Cmax,u / MINK1 Kd` (18 nM) | `Cmax,u / RIPK2 Kd` (38 nM) | `Cmax,u / p38α IC50` (405 nM) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.05` (high binding) | **`134 nM`** | `1.1×` | **`1.7×`** | **`12.2×`** | **`7.4×`** | **`3.5×`** | `0.33×` |
| `0.10` | **`268 nM`** | `2.2×` | **`3.4×`** | **`24.4×`** | **`14.9×`** | **`7.1×`** | `0.66×` |
| `0.20` | **`536 nM`** | `4.4×` | **`6.8×`** | **`48.7×`** | **`29.8×`** | **`14.1×`** | `1.32×` |
| `0.50` (low binding) | **`1,340 nM`** | `10.9×` | **`17.0×`** | **`121.8×`** | **`74.4×`** | **`35.3×`** | `3.31×` |

**Interpretation:** Poor oral absorption is **not** the barrier—human plasma exposure is micromolar total (`2.17–2.68 µM`) with reasonable half-life (`8–11 h`), so phytosome/sublingual formulation is unnecessary. The fatal barrier is **zero selectivity window**: at *every* plausible `fu` (`0.05–0.50`) where `Cmax,u` even touches a `~122 nM` NLRP3 proxy, LY2157299 **simultaneously saturates ALK5 (`1.7–17×`), MINK1 (`7.4–74×`), RIPK3 (`12–122×`), and RIPK2 (`3.5–35×`)**.

---

## 5. Clinical Safety & Regimen Classification (`REJECTED_CLINICAL_SAFETY`)

1. **Class-Defining Cardiovascular Toxicity (Deal-Breaker):** Small-molecule ALK5 inhibitors produce **hemorrhagic, degenerative, and inflammatory lesions across all four heart valves** and **ascending aortic pathology** in rats and dogs (`PMID:26309397` / `PMC4539082`; `PMID:21859884` — observed in **all Han Wistar rats, all doses, all 4 valves within 3–7 days**). Herbertz et al. note lesions occur at high doses (1-month continuous) or 6-month continuous exposure, accompanied by paradoxical elevated valvular/aortic `pSMAD2` resembling **Loeys–Dietz syndrome** (`PMC4539082`).
2. **Bone, Mucosal & Oncogenic Risks:** ALK5 inhibition disrupts bone growth (**physeal dysplasia** in rats; `PMID:21859884`, `PMC4539082`) and causes **chronic skin and gut inflammation with precancerous progression risk** (`PMC4539082`). TGF-β1 is a dual tumor suppressor/promoter (`PMID:42429062`, `PMID:38916900`).
3. **Human Clinical Trial Footprint (ClinicalTrials.gov v2):** `26` trials (`19` completed, `3` active/not recruiting, `2` not yet recruiting, `1` terminated for accrual [`NCT02538471`], `1` withdrawn for no drug supply [`NCT03470350`]). In the FHD study (`n=79`, `PMID:25488804`), safety required **bimonthly 2D Echo/Doppler, monthly ECG/BNP/troponin I, and 6-month thoracic CT**, which is incompatible with preventive aging use. Phase 2/3 cancer cohorts recorded cardiac/hepatic SAEs (confounded by advanced malignancy/chemotherapy): `NCT02008318` (MDS, `150 mg`: `8/41` SAEs, `2/41` cardiac failure); `NCT01246986` (HCC, `300 mg`: `36/72` SAEs, LV dysfunction, hepatic failure/hemorrhage); `NCT01373164` (PDAC, `300 mg` + gemcitabine: `56/103` SAEs including cardiac failure, cardiogenic shock, myocardial ischemia, pericardial effusion vs. `0` in placebo + gemcitabine).
4. **Regimen Verdict:** **`REJECTED_CLINICAL_SAFETY`** for clinical repurposing in chronic or intermittent anti-aging NLRP3 indications.

---

## 6. Commercial Access & Strategic Recommendation

- **Access:** **Not FDA/EMA-approved, not OTC, and not a cheap generic.** Discontinued by Eli Lilly in January 2020; available solely as a **research-grade chemical reagent** (`CAS 700874-72-2`; freebase or monohydrate) for preclinical research.
- **If Studied Purely as a Chemical Probe / Scaffold:** Do **not** advance LY2157299 clinically. Only consider it for *in vitro* **hit-to-lead scaffold de-risking** (`max_tanimoto = 0.1889`): (1) run **cell-free SPR/DSF/TR-FRET** on purified NLRP3 NACHT (`Q96P20`) ± CRID3/MCC950 competition; (2) if validated (`Kd < 1 µM`), synthesize analogs eliminating the ATP-hinge-binding motif (quinoline/pyridyl nitrogens) to **dial out ALK5, ALK4, RIPK3, MINK1, and RIPK2 (`>100×` selectivity)** and re-screen hERG, hepatotoxicity, and cardiac valve safety.

## Verified References

- `PMID:29191878` (DOI `10.1126/science.aan4368`, *Science* 2017) · `CHEMBL3991601` (Kinobeads panel)
- `PMID:24786585` (DOI `10.1021/jm500115w`, *J Med Chem* 2014) · `CHEMBL3259733`
- `PMID:29422332` (DOI `10.1016/j.bmc.2018.01.014`, *Bioorg Med Chem* 2018) · `CHEMBL4184264`
- `PMID:26309397` / `PMC4539082` (DOI `10.2147/dddt.s86621`, *Drug Des Devel Ther* 2015) — Herbertz et al.
- `PMID:25529192` / `PMC4387272` (DOI `10.1007/s10637-014-0192-4`, *Invest New Drugs* 2015) — FHD PK/PD
- `PMID:25488804` / `PMC4575352` (DOI `10.1007/s12012-014-9297-4`, *Cardiovasc Toxicol* 2015) — Cardiac safety
- `PMID:25424852` / `PMC4337847` (DOI `10.1158/1078-0432.ccr-14-1380`, *Clin Cancer Res* 2015) — Rodon et al.
- `PMID:24868575` / `PMC4004400` (DOI `10.1111/bcp.12256`, *Br J Clin Pharmacol* 2014) — Therapeutic window
- `PMID:27990167` / `PMC5147053` (DOI `10.7573/dic.212303`, *Drugs Context* 2016) — Formulations / SD PK
- `PMID:21859884` (DOI `10.1177/0192623311416259`, *Toxicol Pathol* 2011) — Anderton et al. valve lesions
- `PMID:35279552` (DOI `10.1016/j.bioorg.2022.105715`, *Bioorg Chem* 2022) — J-1063 vs LY2157299
- `PMID:34480147` (*Cell Mol Immunol* 2021) — MINK1 priming of NLRP3
- `PMID:35114687` (PDB `7PZC`), `PMID:34687713` (PDB `7ALV`), `PMID:36669831`, `PMID:40374417`, `PMID:41983452`