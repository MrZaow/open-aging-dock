<!-- task_key=deep_red_team:15pgdh_CHEMBL14262:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `15pgdh_CHEMBL14262` (`CHEMBL14262`)

**Verdict:** `DOWNGRADE_RISK` *(prior round 1: `PROMISING_NOVEL`)*  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*, `CHEMBL1293255`, `UniProt:P15428`, `PDB:2GDZ`)  
**Compound:** 4-hydroxy-3-[(4-methylbenzyl)sulfanyl]-6-phenyl-2*H*-pyran-2-one (`CHEMBL14262`, Catalog, `max_phase: null`)  
**SMILES / InChIKey:** `Cc1ccc(CSc2c(O)cc(-c3ccccc3)oc2=O)cc1` / `PTTRVYOYJOLXDP-UHFFFAOYSA-N`  
**Docking / MD Prior:** Consensus `-10.531 kcal/mol`, `STABLE_BINDER` (RMSD `1.393 A`, interaction `-39.41 kcal/mol`, `max_tanimoto 0.2239`)  
**Data Verification Scope:** ChEMBL API (exact molecule, alerts, `>=50%`/`>=70%` similarity, `CHEMBL1293255`), EuropePMC, ClinicalTrials.gov v2, Google Patents/USPTO/WIPO, FDA Aptivus label. *PubChem returned `HTTP 429` in pre-fetch and on retry; no unverified PubChem CID/assay counts are cited.*

---

## 1. Executive Red-Team Thesis

Round 1 framed `CHEMBL14262` as a "PAINS-free MD `STABLE_BINDER` with only weak `4.58 uM` HIV-1 PR off-target." Multi-source verification reverses that conclusion on **five independent grounds**:

1. **Privileged HIV-1 Protease Core (Steep Off-Target Cliff):** `CHEMBL14262` is not an isolated weak binder; it originates directly from a 1996 Warner-Lambert/Parke-Davis HIV-1 protease inhibitor series (`CHEMBL1149949`, `DOI:10.1016/0960-894X(96)00185-0`) where `72–78%` Tanimoto analogs reach **`250–260 nM` (`18x` more potent)** and `51–57%` analogs hit **`17 nM` (`269x` more potent)**.
2. **Unanchored Docking & Zero Chemical Precedent on 15-PGDH:** None of the `723` `IC50`/`Ki`/`Kd` (`=`) records on `CHEMBL1293255` contain a pyrone, coumarin, or lactone core. Moreover, the docked pose omits canonical `PDB:2GDZ` catalytic H-bond anchors **`SER138_A`, `TYR151_A`, and `LYS155_A`**.
3. **Unflagged MedChem & DMPK Liabilities:** Zero ChEMBL structural alerts (`compound_structural_alerts = []`) masks a flat (`Fsp3 = 0.105`), lipophilic (`ALogP = 4.61`) acidic enol-lactone bearing a metabolically labile **benzylic thioether**, a bidentate `O,O`-**metal chelator**, and a `p`-methylbenzyl oxidation soft spot (whose carboxylic acid metabolite `CHEMBL280520` is synthesized in the same series).
4. **Class Safety & On-Target Aging Risk:** The clinical 4-hydroxy-5,6-dihydro-2-pyrone **tipranavir** (`CHEMBL222559`) carries **FDA Boxed Warnings** for fatal hepatotoxicity and intracranial hemorrhage (`>99.9%` PPB, CYP3A4-driven DDIs). Separately, 15-PGDH is a colon tumor suppressor (`PMID:15574495`), making chronic systemic aging use risky without pulsed dosing.
5. **Nuanced FTO (Open CoM, Crowded MoU):** No active **composition-of-matter (CoM)** patent block exists (`WO1995030670A1`/`US5840751` expired), so this is **not** a hard `PATENT_BLOCK` — but **method-of-use (MoU)** claims for 15-PGDH inhibition in muscle regeneration/aging are actively held (`EP3423067B1`, `US9789116B2`, `US10869871B2`).

---

## 2. Patent / Freedom-to-Operate (FTO) & Liability Matrix

| Patent / Identifier | Assignee / Source | Scope & Chemical Class | Legal Status (Est. Term) | FTO / Liability Impact on `CHEMBL14262` |
| :--- | :--- | :--- | :--- | :--- |
| `DOI:10.1016/0960-894X(96)00185-0` (`CHEMBL1149949`) | Vara Prasad et al., *BMCL* 1996, 6(10):1133–1138 | Exact prior-art series: 3-(*S*-benzyl)-4-hydroxy-6-phenyl-2*H*-pyran-2-ones | Public prior art (1996) | **No CoM patentability** for `CHEMBL14262` itself; novel analog design required for IP. |
| `WO1995030670A1` (`PCT/US1995/005219`) / `US5840751` / `US6077963` | Warner-Lambert Co. | Pyranone / 5,6-dihydropyrone HIV protease inhibitors | **Expired** (1994–1995 filings) | **CoM FTO open** with respect to legacy Parke-Davis pyranone claims. |
| `EP3423067B1` | Leland Stanford Junior Univ. | 15-PGDH inhibitors / PGE2 modulators for muscle regeneration | **Active (Granted)** | **HIGH MoU FTO risk (EU):** Claims target 15-PGDH inhibition for muscle regeneration/atrophy; formal claim chart mandatory. |
| `WO2020252146A1` / `US20240100027A1` | Leland Stanford Junior Univ. | Rejuvenating aged tissue / joint structure & function via 15-PGDH inhibition | WO: **Ceased**; US app: **Pending** | **Moderate–High MoU risk (US):** Continuation scope could cover aging/OA use. |
| `WO2013158649A1` / `US9789116B2` / `US10869871B2` | Case Western Reserve Univ. / UT System | Short-chain dehydrogenase / 15-PGDH inhibitors (e.g., SW033291 series) | WO: Ceased; US: **Active** (est. base exp. Oct 2034 / Oct 2037) | **CoM clear** (distinct thienopyrimidine/heteroaryl sulfoxide scaffold), **MoU caution** for tissue-repair claims. |
| `US8637558B2` / `US10787425B2` | Chosun University | Thiazolidinedione 15-PGDH inhibitors | `US8637558B2`: **Expired** (fee); `US10787425B2`: **Active** | **CoM clear** (distinct thiazolidinedione chemotype). |
| `WO2021151014A1` | Myoforte Therapeutics | Markush small-molecule 15-PGDH inhibitors | WO: Ceased (**active national phases**) | Verify national-phase Markush claims if pursuing heteroaryl-modified derivatives. |
| `CHEMBL14262` (`PTTRVYOYJOLXDP-UHFFFAOYSA-N`) | Open search (Google Patents / WIPO / USPTO) | Exact InChIKey / name search in 15-PGDH/aging patents | No exact hits found | No exact-match blocking patent identified; MoU clearance remains gating. |

---

## 3. ChEMBL Close-Analog Selectivity & Structural Comparison

### 3.1 `>= 70%` Tanimoto Analogs (10/10 Compounds, All `CHEMBL1149949` vs HIV-1 PR `CHEMBL243`)

| ChEMBL ID | Sim (%) | Key Modification vs `CHEMBL14262` | MW / ALogP | `CHEMBL243` `IC50` (nM) | `pChEMBL` | Ratio vs `CHEMBL14262` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **`CHEMBL14437`** | 72.3 | 6-(3,5-diMe-4-OH-Ph), *S*-benzyl | 354.43 / 4.63 | **250** | 6.60 | **18.3x tighter** |
| **`CHEMBL14751`** | 77.8 | 6-(3,5-diMe-Ph), *S*-benzyl | 338.43 / 4.92 | **260** | 6.58 | **17.6x tighter** |
| **`CHEMBL14792`** | 78.3 | 6-(3-Me-Ph), *S*-benzyl | 324.40 / 4.61 | **860** | 6.07 | **5.3x tighter** |
| `CHEMBL15246` | 70.8 | 6-(3-Et-Ph), *S*-benzyl | 338.43 / 4.87 | 2,040 | 5.69 | 2.2x tighter |
| **`CHEMBL14262`** | **100.0** | **6-Ph, *S*-(4-Me-benzyl) [Query]** | **324.40 / 4.61** | **4,580** | **5.34** | **1.0x** |
| `CHEMBL278942` | 70.2 | 6-Ph, *S*-(2-Me-benzyl) | 324.40 / 4.61 | 5,370 | 5.27 | 0.85x |
| `CHEMBL15001` | 78.3 | 6-Ph, *S*-(3-Me-benzyl) | 324.40 / 4.61 | 8,540 | 5.07 | 0.54x |
| `CHEMBL280520` | 76.1 | 6-Ph, *S*-(4-**COOH**-benzyl) *(metabolite)* | 354.38 / 4.00 | 10,210 | 4.99 | 0.45x |
| `CHEMBL14931` | 90.5 | 6-(4-Me-Ph), *S*-benzyl | 324.40 / 4.61 | 12,260 | 4.91 | 0.37x |
| `CHEMBL14482` | 72.0 | 6-Ph, *S*-(4-COOMe-benzyl) | 368.41 / 4.09 | >10,000 | — | <0.46x |

*Note:* The full `CHEMBL1149949` series spans `n=37` HIV-1 PR records (`IC50 34–100,000 nM`, median `1,200 nM`). Expanding to **`>= 50%` Tanimoto** (`n=34` compounds, 42 records across 3 targets) confirms **0 hits on `CHEMBL1293255`** and reveals even sharper potency on `CHEMBL243`: **`CHEMBL126058`** (`56.6%` sim, `IC50 = 17 nM`, `PMID:9371244`), **`CHEMBL263995`** (`50.9%` sim, `IC50 = 17 nM`, `PMID:9371244` & `PMID:10386921`), and **`CHEMBL171551`** (`50.0%` sim, HIV-1 PR `IC50 = 260 nM`, H9 cell `IC50 = 28 uM` / `TC50 = 67 uM`, `PMID:7699705`), plus one antimalarial amide analog (`CHEMBL3087893`, *P. falciparum* `CHEMBL364` `IC50 = 1,420 nM`, `PMID:24211636`).

### 3.2 Benchmark Physicochemical & Efficiency Comparison

| Metric | `CHEMBL14262` | `SW033291` (`CHEMBL4061483`) | `Tipranavir` (`CHEMBL222559`) |
| :--- | :---: | :---: | :---: |
| Formula / MW (Da) | `C19H16O3S` / `324.40` | `C21H20N2OS3` / `412.61` | `C31H33F3N2O5S` / `602.68` |
| `ALogP` / `TPSA` (A²) | `4.61` / `50.44` | `6.18` / `61.97` | `7.33` / `105.59` |
| `HBD` / `HBA` / `RotB` / `HA` | `1 / 4 / 4 / 23` | `1 / 5 / 6 / 27` | `2 / 6 / 11 / 42` |
| `AromRings` / `Fsp3` | `3` / **`0.105` (2/19)** | `4` / — | `3` / — |
| `QED` / Ro5 Violations | `0.71` / `0` | `0.38` / `1` | `0.22` / `2` |
| Verified Target Potency | HIV-1 PR `4,580 nM` *(15-PGDH: NT)* | 15-PGDH `Ki = 0.1 nM` (`IC50 ~1.5 nM`) | HIV-1 PR (approved Phase 4) |
| `LE` (kcal/mol/HA) / `LLE` | `0.318` / **`0.73`** (HIV-1 PR) | **`0.507`** / `3.82` *(from `pKi` 10.0)* | — |

*Quantitative Efficiency Gate:* Because `ALogP = 4.61`, achieving drug-like `LLE >= 5.0` on 15-PGDH requires `pIC50 >= 9.61` (**`IC50 <= 0.25 nM`**). Achieving `100x` selectivity over `CHEMBL14262` HIV-1 PR requires `IC50 <= 45.8 nM`, and over `CHEMBL14437` (`250 nM`) requires **`IC50 <= 2.5 nM`**.

---

## 4. Structural Alerts, Binding-Mode Audit & Reactive Metabolites

- **ChEMBL Alerts (`0`) ≠ Clean:** Automated PAINS/alert absence misses four class-specific liabilities:
  1. **Benzylic Thioether Soft Spot (`–S–CH2–Tol`):** Susceptible to CYP/FMO *S*-oxidation (forming chiral **sulfoxide**/sulfone — notably `SW033291` itself requires a sulfoxide to engage 15-PGDH!) and *S*-dealkylation to a reactive 3-mercapto-4-hydroxy-2-pyrone thiol (disulfide/adduct risk). Parallel *p*-methyl oxidation yields carboxylic acid **`CHEMBL280520`**, likely accelerating clearance and altering target/off-target binding.
  2. **4-Hydroxy-2-pyrone Enol-Lactone:** Weakly acidic cyclic vinylogous acid (`pKa ~5.0–6.9`, literature range for 4-hydroxy-2-pyrones). At pH `7.4`, partial-to-major deprotonation to the enolate alters active-site electrostatics near `NAD302_A` — **protonation-state sensitivity must be re-docked** as the anion. The `O,O`-bidentate motif also **chelates `Fe3+`/`Cu2+`/`Zn2+`**, risking metal-driven assay artifacts, and the lactone ring can hydrolyze under basic/esterase conditions.
  3. **Colloidal Aggregation & Flatness:** `Fsp3 = 0.105` (2 sp3 / 19 C), `3` aromatic rings, `ALogP = 4.61`, and `TPSA = 50.44 A²` predispose to aqueous self-association/aggregation in detergent-free enzyme assays.
  4. **Binding-Mode Red Flag (`PDB:2GDZ`):** Reported contacts (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`) occupy the hydrophobic wall flanking `SW033291`'s pocket (`PMID:28398755`), yet **miss `SER138_A`, `TYR151_A`, and `LYS155_A`** (catalytic triad anchors). High docking score (`-10.531 kcal/mol`) may reflect hydrophobic packing rather than productive inhibition.

---

## 5. PK / Unbound `Cmax` Math, Safety & Clinical Translation

### 5.1 Hypothetical Exposure / Free-Concentration (`Cmax,u`) Feasibility Matrix

`CHEMBL14262` has **0 human/animal PK records and 0 ClinicalTrials.gov entries**; `Cmax,u` is **unmeasured**. Modeling total plasma `Cmax` (`MW = 324.40`) needed to reach `Cmax,u = 1x` or `10x` hypothetical 15-PGDH `IC50` across realistic PPB (`fu = 0.001–0.05`, reflecting acidic lipophilic class behavior; compare **tipranavir `fu ≈ 0.00015–0.00019`**, `>99.9%` bound):

| Hypoth. 15-PGDH `IC50` | Assumed `fu` | Total `Cmax` for `1x` `IC50` | Total `Cmax` for `10x` `IC50` | Translational Feasibility / HIV-1 PR Margin |
| :---: | :---: | :---: | :---: | :--- |
| `10 nM` | `0.050` | `200 nM` (`0.06 ug/mL`) | `2.0 uM` (`0.65 ug/mL`) | Feasible **only** if potent; `458x` vs self HIV-1 PR (`25x` vs `CHEMBL14437`) |
| `10 nM` | `0.010` | `1.0 uM` (`0.32 ug/mL`) | `10 uM` (`3.24 ug/mL`) | Borderline total exposure; tight `25x` analog protease window |
| `10 nM` | `0.001` | `10 uM` (`3.24 ug/mL`) | `100 uM` (`32.4 ug/mL`) | High total burden; DILI/CYP/hERG risk escalates |
| `100 nM` | `0.010` | `10 uM` (`3.24 ug/mL`) | `100 uM` (`32.4 ug/mL`) | Poor; `46x` self margin, only `2.5x` vs `CHEMBL14437` |
| `500 nM` | `0.010` | `50 uM` (`16.2 ug/mL`) | `500 uM` (`162 ug/mL`) | **Unfeasible**; total exposure near `H9` `TC50` (`67 uM`, `CHEMBL171551`) |
| `1,000 nM` | `0.010` | `100 uM` (`32.4 ug/mL`) | `1.0 mM` (`324 ug/mL`) | **Dead-on-arrival** (sub-therapeutic or toxic) |

### 5.2 Toxicity, Class Warnings & Clinical Benchmark (`MF-300`)

- **AMES / hERG / QT / DILI Data Gap:** Zero compound-specific experimental Ames, hERG, QT, CYP, or DILI data exist. No definitive mutagenicity alert (no nitro/primary arylamine), but **hERG/QT** risk is elevated by high lipophilicity (`ALogP 4.61`, 3 aryl rings) pending patch-clamp testing (though anionization at pH 7.4 may partially attenuate hERG). **Class DILI/CYP/bleeding hazard:** FDA-labeled 5,6-dihydro-4-hydroxy-2-pyrone **tipranavir** (`CHEMBL222559`) carries **Boxed Warnings** for **fatal hepatitis** and **intracranial hemorrhage**, with dominant **CYP3A4** clearance and CYP2D6/transporter DDI complexity. Direct extrapolation is tempered by `CHEMBL14262`'s lower MW (`324` vs `603`) and lack of sulfonamide, but upfront hepatotoxicity/TDI profiling is non-negotiable.
- **On-Target Aging Liability (Chronic vs Pulse):** `15-PGDH` (`HPGD`) is a **tumor suppressor** silenced in ~85% of colon cancers (`PMID:15574495`). While `SW033291` (`PMID:26068857`) and aged-muscle rejuvenation (`PMID:33303683`) demonstrate powerful regenerative efficacy — and `Epirium Bio`'s oral **MF-300** completed Phase 1 (`NCT07613684`, `n=100`, SAD `75–800 mg` / MAD `75–200 mg`, completed Oct 2025; Phase 2 sarcopenia `NCT07921420`, `n=225`, est. start Jan 2027) with no reported SAEs — **chronic continuous systemic suppression** poses long-term neoplastic/GI/vascular risk. **Pulse/intermittent** (taking advantage of slow-off kinetics as in `SW033291`) or **local/topical** dosing is strongly preferred over lifelong daily exposure.

---

## 6. Mandatory Gating Experimental & Counter-Screen Plan

Before advancing `15pgdh_CHEMBL14262` past virtual triage:
1. **Biochemical 15-PGDH assay (`UniProt:P15428`)** ± `0.01% Triton X-100` (rule out aggregation), with `SW033291` positive control (`Ki = 0.1 nM`, `PMID:28398755`) and orthogonal jump-dilution/SPR/CETSA confirmation.
2. **Primary counter-screens:** Human aspartyl proteases (**HIV-1 PR**, BACE1, cathepsin D, renin), **COX-1/COX-2/5-LOX**, and closely related SDRs (`17β-HSD`, `CRYZ`, `CBR1`).
3. **DMPK & Reactive Metabolites:** Experimental `pKa`, `LogD7.4`, kinetic solubility, human/mouse **PPB (`fu`)**, hepatocyte/MLM stability (`S`-oxidation vs *p*-Me→`COOH` metabolite `CHEMBL280520` ID), **GSH/CN⁻ trapping**, and **CYP3A4/2D6/2C9 TDI**.
4. **Safety Pharmacology:** Manual **hERG/Nav1.5/Cav1.2** patch clamp, **Ames ± S9**, **HepG2/PHH cytotoxicity + BSEP**, and metal-chelation shift (`± EDTA` / `Fe3+`).
5. **IP / Design Pivot:** If active (`IC50 < 100 nM`), immediately scaffold-hop off the 1996 thioether pyranone (replace `–S–CH2–Tol` with metabolically stable polar bioisostere to drop `ALogP < 3.0`, raise `Fsp3 > 0.3`, engage `SER138`/`TYR151`) and obtain EU/US patent counsel review on **`EP3423067B1` / `US9789116B2` / `US10869871B2`**.

---

## 7. Verified Citations
- `CHEMBL14262`, `CHEMBL1149949`, `CHEMBL1293255`, `CHEMBL4061483`, `CHEMBL222559`, `CHEMBL14437`, `CHEMBL14751`, `CHEMBL14792`, `CHEMBL280520`, `CHEMBL126058`, `CHEMBL263995`, `CHEMBL171551`, `CHEMBL3087893` (ChEMBL REST API).
- `DOI:10.1016/0960-894X(96)00185-0` (Vara Prasad et al., *Bioorg Med Chem Lett* 1996); `PMID:7699705` (Prasad et al., *J Med Chem* 1995); `PMID:9371244` (*J Med Chem* 1997); `PMID:10386921` (*BMCL* 1999); `PMID:24211636` (*Eur J Med Chem* 2013).
- `PMID:26068857` (Zhang et al., *Science* 2015); `PMID:28398755` (Antczak et al., *J Med Chem* 2017); `PMID:33303683` (Palla et al., *Science* 2021); `PMID:36322935` (Hu et al., *J Med Chem* 2022); `PMID:24360556` (Duveau et al., *BMCL* 2014); `PMID:40104792` (Rong & Liang, *ACS Med Chem Lett* 2025); `PMID:15574495` (Yan et al., *PNAS* 2004).
- `NCT07613684`, `NCT07921420` (Epirium Bio `MF-300`, ClinicalTrials.gov v2); `NCT07751263`.
- `WO1995030670A1`, `US5840751`, `US6077963`, `WO2013158649A1`, `US9789116B2`, `US10869871B2`, `US8637558B2`, `US10787425B2`, `WO2020252146A1`, `EP3423067B1`, `US20240100027A1`, `WO2021151014A1`.