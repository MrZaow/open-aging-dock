<!-- task_key=deep_red_team:15pgdh_CHEMBL4435421:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL4435421`

**Candidate:** `CHEMBL4435421` (*N*-[3-(trifluoromethyl)phenyl]benzo[*d*]oxazol-2-amine) | **InChIKey:** `ZEAZYZJHBHLZMU-UHFFFAOYSA-N` | **Formula:** `C14H9F3N2O`
**SMILES:** `FC(F)(F)c1cccc(Nc2nc3ccccc3o2)c1` | **Target:** 15-PGDH / `HPGD` (`CHEMBL1293255`, UniProt `P15428`, OMIM `601688`)
**Prior Round:** `PROMISING_NOVEL` (docking `-9.95 kcal/mol`, MD `STABLE_BINDER`, RMSD `1.688 Å`, interaction `-26.29 kcal/mol`, `QED 0.7446`, `max_tanimoto 0.2353`)
**Tier 6 Verdict:** **`DOWNGRADE_RISK`** *(Retain strictly as an unvalidated computational hit; do not advance without biochemical confirmation, detergent/orthogonal counter-screens, and physicochemical redesign.)*

---

## Executive Summary

Round 1 overstated readiness based on `QED = 0.74`, `PAINS = 0`, and a `>120 µM` ChEMBL record. Live multi-source verification (ChEMBL, EuropePMC, ClinicalTrials.gov v2, RCSB PDB, Google Patents) identifies **five material red-team liabilities**:

1. **Zero target validation & illusory "inactive" profile:** The single ChEMBL record (`120,240 nM`) is a yeast α-glucosidase assay (`CHEMBL4430641`, `PMID:27614916`). There are **0** human 15-PGDH, ADME, PK, hERG, CYP, Ames, or DILI measurements for `CHEMBL4435421` (PubChem PUG REST returned HTTP 429; no clinical trials exist).
2. **Severe lipophilicity / planarity / solubility penalty:** Despite `MW = 278.23 Da`, `ALogP = 4.59`, `TPSA = 38.06 Å²`, `Ar = 3`, `Fsp3 = 0.071` (1/14 C), aromatic proportion `AP = 0.75` (15/20 HA), **`PFI = 7.59`** (`>7` GSK high-risk zone), and Delaney **`ESOL logS = -4.88` (`13.2 µM`, `3.67 µg/mL`)**. Even the more polar 6-ethylsulfonyl analog `CHEMBL1956844` (`ALogP 4.38`) has **measured kinetic solubility of `800 nM` (`0.8 µM`)** (`CHEMBL1960178`).
3. **Close-analog promiscuity & eicosanoid cross-reactivity:** No distinct ChEMBL analog reaches `≥0.70` Tanimoto (`sim70 = 1`, self only), so `≥0.50`–`0.69` analogs (`n = 42`) define the empirical scaffold risk. The des-CF₃ parent `CHEMBL1269508` (`63.16%`) hits **24 unique targets** including **ALOX5 (`IC50 = 8,910 nM`)** and multiple qHTS frequent-hitter readouts (`CHEMBL1201862`), while `CHEMBL1956844` (`62.75%`) hits **NPY5R (`IC50 = 144 nM`)** and `CHEMBL1373821` (`61.40%`) hits **ALOX15 (`1,258.9 nM`)**.
4. **Class-level DILI & on-target chronic safety risk:** The 2-aminobenzoxazole class includes **zoxazolamine** (`2-amino-5-chlorobenzoxazole`), withdrawn in 1961 for fatal hepatic necrosis (`PMID:13726185`, `PMID:13690995`), while the 2-aminobenzothiazole bioisostere **riluzole** requires serial ALT monitoring (`~12%` elevations, `96%` PPB, CYP1A2). On-target, chronic systemic 15-PGDH inhibition carries the **colon tumor-suppressor paradox** (~85% loss in colorectal cancer) and **PHOAR1** phenotype risk (OMIM `259100`).
5. **FTO & IP encumbrance:** `CHEMBL4435421` is **disclosed composition-of-matter (CoM) prior art** (`PMID:27614916`, 2016) — unpatentable as bare CoM — and any aging/sarcopenia/joint indication runs into **Stanford method-of-use (MoU) patents** (`WO2020252146A1`, `US20240100027A1`).

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

Exact-match queries on Google Patents (`"ZEAZYZJHBHLZMU"`, `"2-(3-(trifluoromethyl)phenylamino)benzoxazole"`, `"N-[3-(trifluoromethyl)phenyl]-2-benzoxazolamine"`, `"N-(3-trifluoromethylphenyl)benzo[d]oxazol-2-amine"`) returned **0** compound-specific patent hits, whereas peer-reviewed literature discloses the exact compound (accessible in 1 step from 2-chlorobenzoxazole, `CAS 615-18-9`, and 3-trifluoromethylaniline, `CAS 98-16-8`):

| Document / Patent | Assignee / Authors | Scope & Relevance to `CHEMBL4435421` | FTO / Exclusivity Impact |
| :--- | :--- | :--- | :--- |
| **`PMID:27614916`** (`CHEMBL4428106`, *Bioorg Med Chem* 2016; `DOI:10.1016/j.bmc.2016.08.061`) | Wang G et al. | Synthesizes exact compound (`CHEMBL4435421`) as α-glucosidase screen entry (`IC50 = 120.24 ± 0.51 µM`). | **CoM Prior Art:** Destroys bare-hit novelty; analog/prodrug scaffold required for IP. |
| **`WO2020252146A1`** (Stanford/Blau; cf. `PMID:33303683`) | Stanford Univ. | **Method-of-use** claims: rejuvenating aged muscle / treating sarcopenia via 15-PGDH inhibition. | **High MoU Risk** for aging/sarcopenia (applies regardless of chemotype); legal FTO/license review required. |
| **`US20240100027A1`** | Stanford Univ. | **MoU** claims: 15-PGDH inhibition for joint structure/function (osteoarthritis). | **Moderate–High MoU Risk** if pivoting to cartilage/OA. |
| **`US11345702B1`** (`CHEMBL5729136`, granted 2022-05-31) / **`WO2021151014A1`** | Myoforte Therapeutics (cf. Epirium) | Small-molecule 15-PGDH inhibitors (e.g., imidazopyridine `CHEMBL5901364`, `IC50 = 57.4 nM`, CF₃-substituted bicyclics). | **Low CoM overlap** (different core), but dense claim space in bicyclic/CF₃-PGDH inhibitors. |
| **`WO2013158649A1` / `US9790233B2`** | CWRU / UT Southwestern | SW033291-class 15-PGDH modulators (`Ki ~0.1 nM`, `PMID:26068857`); lists benzoxazole only generically in heteroaryl definitions. | **Low CoM overlap**, verify dependent Markush exclusions with IP counsel. |
| **`WO2020160151A1` / `WO2023078461A1` / `WO2023143432A1`** | Ono / Wuhan Raynovent / others | Broad bicyclic/heterocyclic 15-PGDH inhibitor filings (some with CF₃ substituents); recent 2025 highlight `PMID:40104792` (`CHEMBL6115043`, `IC50` to `0.05 nM`). | **Crowded target IP**; confirms potent bar (`<1–60 nM`) and need for distinct novel chemotype. |

*(Note: Patentability/FTO conclusions reflect public text screening, not a formal legal opinion or full Markush structure-index search in SciFinder/SureChEMBL.)*

---

## 2. ChEMBL Close-Analog Selectivity, Physicochemistry & Structural Binding Critique

### 2.1 ChEMBL Similarity Landscape (`ECFP`/Morgan similarity)
- **`≥0.70` Tanimoto:** **0** distinct analogs (`sim70` returned only `CHEMBL4435421` itself, `100%`).
- **`0.50–0.69` Tanimoto (`n = 42`, `Nc1nc2ccccc2o1` motif total in ChEMBL = `3,836`):** **0** benzoxazole hits were detected in the first `2,000` of `26,086` `CHEMBL1293255` activity records scanned, confirming scaffold novelty on 15-PGDH but **not** benign selectivity:

| ChEMBL ID (Sim %) | Relation to Hit | Verified Activity / ADMET Liability | Doc / PMID |
| :--- | :--- | :--- | :--- |
| **`CHEMBL4435421`** (`100%`) | Candidate (`ALogP 4.59`) | Yeast α-glucosidase `IC50 = 120,240 nM` *(only record; 0 hPGDH/tox data)* | `CHEMBL4428106` / `27614916` |
| **`CHEMBL5307790`** (`68.89%`) | Benzoxazinone carbonyl | Aminopeptidase `-22.76%` inh (1 record) | `CHEMBL5305021` |
| **`CHEMBL4567357`** (`64.29%`) | *m*-Me analog (`ALogP 3.88`) | Yeast α-glucosidase `IC50 > 200,000 nM` | `CHEMBL4428106` / `27614916` |
| **`CHEMBL1269508`** (`63.16%`) | Des-CF₃ parent (`ALogP 3.57`) | **34 records / 24 targets:** **ALOX5 `IC50 = 8,910 nM`** (`pChEMBL 5.05`); qHTS miR-21 `464.5 nM`, Rab-9A `2,511.9 nM`, SMN `7,079.5 nM`, **Luciferase `12,589.3 nM`**, PK `15,848.9 nM` | `CHEMBL1268907` / `20870413`; `CHEMBL1201862` |
| **`CHEMBL1956844`** (`62.75%`) | 6-SO₂Et analog (`ALogP 4.38`) | **NPY5R `IC50 = 144.0 nM`** (`pChEMBL 6.84`); **Kin. sol. `800 nM`** (pH 6.8, 1% DMSO); **RLM 30 min `63.0%`** | `CHEMBL1955773` / `22300657` |
| **`CHEMBL1373821`** (`61.40%`) | Pyrimidine-amide hybrid | **ALOX15 `1,258.9 nM`**, RORγ `1,995.3 nM`, Tau `2,818.4 nM`, p53 `15,848.9 nM` | `CHEMBL1201862` |
| **`CHEMBL528437`** (`60.98%`) | Bis-CF₃ benzimidazole | *P. falciparum* `XC50 = 137.16 nM`; **HepG2 `45%` inh**; MRC-5 `IC50 = 9,306 nM` | `CHEMBL1157539` / `20485427`; `CHEMBL2028040` |
| **`CHEMBL399166`** (`56.82%`) | 2-(3-CF₃-Ph)benzoxazole | **Transthyretin `87.0%` activity** (des-NH bioisostere) | `CHEMBL1140711` / `18095641` |
| **`CHEMBL1363390`** (`56.52%`) | *p*-OCF₃ analog | qHTS miR-21 `2,074.9 nM`, NPC1 `2,511.9 nM`, Rab-9A `3,981.1 nM`, HepG2 `35,481 nM` | `CHEMBL1201862` |
| **`CHEMBL563912`** (`54.17%`) | Quinazoline bioisostere | **K562 `IC50 = 10,000 nM`**, **HepG2 `IC50 = 20,000 nM`** | `CHEMBL1152965` |
| **`CHEMBL1778391`** (`51.61%`) | 6-O-pyridine-amide analog | **RAF1 `IC50 = 27.0 nM`**, **B-Raf `IC50 = 110.0 nM`** | `CHEMBL1777722` / `21543226` |

**Red-Team Signal:** (a) **Eicosanoid cross-reactivity** (`ALOX5` `8.9 µM`, `ALOX15` `1.26 µM`) in close analogs would confound PGE₂-pathway readouts; (b) **qHTS multi-target activity** including luciferase (`12.6 µM`) indicates high **optical/colloidal aggregation/assay-interference risk** at `>1 µM`, especially because `15-PGDH` HTS assays rely on NADH fluorescence/absorbance and planar lipophilic scaffolds (`Fsp3 = 0.071`, `ESOL 13.2 µM`) frequently precipitate or quench. *(Note: RDKit was unavailable locally; ChEMBL physicochemical values and manual PAINS/Brenk motifs were checked—no classic PAINS alert, though benzoxazol-2-amine/diarylamine metabolism requires experimental clearance.)*

### 2.2 Structural Binding-Mode & Efficiency Check
- Seven human `P15428` structures exist in PDB: **`2GDZ`** (`1.65 Å`, `NAD+`), **`8CVN`** (`2.4 Å`, SW209415), **`8CWL`** (`2.9 Å`, SW222746), **`8FD8`** (`3.3 Å`, NADH), **`9PFL`** (`1.65 Å`), **`9PFM`** (`1.88 Å`), and **`12YV`** (`1.9 Å`).
- Potent 15-PGDH ligands anchor near the catalytic tetrad (`Ser138`, `Tyr151`) and `Gln148` while engaging the `Phe185` lid hinge. `CHEMBL4435421`'s reported contact shell (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A`) shows **primarily apolar packing** against `NAD302_A`/lid residues with **no explicit catalytic `Tyr151`/`Ser138` H-bond**, consistent with hydrophobicity-driven docking affinity.
- **Efficiency scaling (`HA = 20`, `ALogP = 4.59`):**
  - `LE = 1.37 × pIC50 / 20`; `LipE (LLE) = pIC50 − ALogP`:
    - If `IC50 = 10 µM` (`pIC50 5.0`): `LE = 0.34`, **`LipE = 0.41`** (poor)
    - If `IC50 = 1 µM` (`pIC50 6.0`): `LE = 0.41`, **`LipE = 1.41`** (poor)
    - If `IC50 = 100 nM` (`pIC50 7.0`): `LE = 0.48`, **`LipE = 2.41`** (sub-optimal; target `≥5`)
    - If `IC50 = 10 nM` (`pIC50 8.0`): `LE = 0.55`, **`LipE = 3.41`** (still lipophilicity-driven)
    - Benchmark potency in literature is **0.05–57 nM** (`CHEMBL6151495` `0.05 nM`, `SW033291` `Ki ~0.1 nM`, `CHEMBL5901364` `57.4 nM`).

---

## 3. Clinical PK, Unbound `Cmax` Math & Safety / Toxicity Liabilities

### 3.1 Clinical Benchmark & Unbound Exposure Sensitivity (`Cmax,u` vs `IC50`)
No clinical or preclinical PK data exist for `CHEMBL4435421`. The active clinical benchmark is Epirium's **MF-300**: Phase 1 **`NCT07613684`** (completed `2025-10-09`, `n = 100`, SAD `75–800 mg`, MAD `75–200 mg` oral) and Phase 2 **`NCT07921420`** (`NOT_YET_RECRUITING`, `n = 225`, `75 mg` / `200 mg` oral tablets, primary endpoint `5xCST`).

Given `ALogP = 4.59` and structural proximity to **riluzole** (`2-amino-6-(trifluoromethoxy)benzothiazole`, **96% PPB, `f_u = 0.04`**, CYP1A2-cleared, fed `Cmax −45% to −55%`) and **tafamidis** (benzoxazole acid, **`>99%` PPB** to TTR), `CHEMBL4435421` is expected to have **`f_u ≈ 0.01–0.04`** (96–99% PPB). Using `Cmax,total [ng/mL] = (Cmax,u [µM] / f_u) × 278.23`:

| Hypothetical 15-PGDH `IC50` | `Cmax,u` Target (`10× IC50` / `IC90`) | Required `Cmax,total` (`f_u = 0.04`) | Required `Cmax,total` (`f_u = 0.01`) | Min `hERG IC50` (`30× Cmax,u` Redfern) | Ratio vs `CHEMBL1956844` Sol. (`0.8 µM`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`10 µM`** | `100 µM` | `2,500 µM` (`696 µg/mL`) | `10,000 µM` (`2.78 mg/mL`) | `3,000 µM` *(infeasible)* | **`3,125×` over sol.** |
| **`1 µM`** | `10 µM` | `250 µM` (`69.6 µg/mL`) | `1,000 µM` (`278 µg/mL`) | `300 µM` *(infeasible)* | **`313×` over sol.** |
| **`100 nM`** | `1 µM` | `25 µM` (`6,956 ng/mL`) | `100 µM` (`27.8 µg/mL`) | `30 µM` *(high risk)* | **`31×` over sol.** |
| **`10 nM`** | `0.1 µM` | `2.5 µM` (`696 ng/mL`) | `10 µM` (`2,782 ng/mL`) | `3 µM` *(achievable only w/ optimization)* | **`3.1×` over sol.** |

*Takeaway:* Unless potency reaches **≤10–50 nM** alongside **`≥20–50×` solubility gain** (`ALogP < 3.0`), achieving sustained unbound target coverage (`Cmax,u ≥ 10× IC50`) without hitting solubility ceilings or hERG/CYP/DILI limits is mathematically unviable.

### 3.2 Consolidated FTO & Liability Matrix

| Risk Domain | Rating | Evidence / Mechanistic Basis | Required De-Risking / Gate |
| :--- | :--- | :--- | :--- |
| **Patent / CoM Novelty** | **HIGH** | Exact CoM disclosed (`PMID:27614916`, 2016); non-novel bare hit. | Scaffold-hopping / novel C5–C7 polar substitution. |
| **Patent / Target MoU FTO** | **HIGH** | Stanford `WO2020252146A1` (aging/sarcopenia), `US20240100027A1` (joint); dense bicyclic filings (`US11345702B1`, `WO2023078461A1`). | Formal legal claim-construction / licensing plan before indication lock. |
| **Target Potency / Binding** | **HIGH** | Zero 15-PGDH data; apolar `NAD302_A` contact without `Tyr151`/`Ser138` anchor; benchmark `0.05–57 nM`. | Recombinant human 15-PGDH `IC50`/`Ki` (`±NAD+/PGE₂` competition) + `X-ray`/SPR orthogonality. |
| **Solubility / Aggregation / Optical** | **HIGH** | `ALogP 4.59`, `Fsp3 0.071`, `PFI 7.59`, `ESOL 13.2 µM`; analog `CHEMBL1956844` `800 nM`; parent hits luciferase `12.6 µM`. | Detergent titration (`±0.01%` Triton X-100), DLS, mass-spec PGE₂ readout (avoid NADH-only optics). |
| **DILI / Hepatotoxicity / Bioactivation** | **HIGH** | **Zoxazolamine** withdrawn 1961 for fatal hepatic necrosis (`PMID:13726185`, `PMID:13690995`); **riluzole** ALT monitoring; potential ring opening to *o*-aminophenol/quinone-imine; `ALogP > 3`. | HLM/RLM clearance, GSH/CN⁻ reactive-metabolite trapping, HepG2/PHH/BSEP cytotoxicity, CYP TDI (`1A2/2C9/2D6/3A4`). |
| **AMES / Genotoxicity** | **LOW–MOD** | Fragment `3-trifluoromethylaniline` (`CAS 98-16-8`) is Ames-negative; however, 2-aminobenzoxazole core is a heteroaromatic amine flagged for *N*-hydroxylation/ICH M7 review. | GLP-style Ames (`±S9`, TA98/100/1535/1537/WP2) + micronucleus before in vivo. |
| **hERG / QT Cardiotoxicity** | **MOD** | Lacks basic tertiary amine (favorable; cf. tafamidis hERG-clean to `30 µM`), but high `ALogP 4.59` elevates channel binding risk at `µM` exposure. | Automated/manual patch-clamp hERG `IC50` (gate: `≥30× Cmax,u`). |
| **Off-Target Selectivity** | **HIGH** | Close analogs hit **ALOX5** (`8.9 µM`), **ALOX15** (`1.26 µM`), **NPY5R** (`144 nM`), **TTR**, **RAF1** (`27 nM`). | Counter-screen SDRs (**`HSD11B1`**, **`CBR1`**, **`17β-HSD1/2/3`**), **`PTGR1`**, **`COX-1/2`**, **`ALOX5/15`**, plus SafetyScreen44. |
| **On-Target Chronic Safety** | **HIGH** | `HPGD` is a **colon tumor suppressor** (silenced in ~85% CRC); biallelic loss causes **PHOAR1** (OMIM `259100`: clubbing, periostosis, pachydermia). | Prefer **pulse/intermittent** or localized dosing vs chronic systemic exposure; GI/polyp & bone monitoring. |

---

## 4. Red-Team Go/No-Go Recommendation

**Verdict: `DOWNGRADE_RISK`.** Do **not** commit IND-enabling or chronic in vivo resources to `CHEMBL4435421`. Execute a lean **Tier 1 experimental kill-gate** (≤$5–10k equiv.):
1. LC-MS/MS **PGE₂ depletion assay** on recombinant human 15-PGDH (`±0.01%` Triton X-100) — **kill if `IC50 > 1 µM` or detergent-sensitive (`>3×` shift)**.
2. **Kinetic solubility** (pH 7.4) + **HLM/RLM + GSH trapping** + **CYP1A2/3A4** inhibition.
3. **SDR/eicosanoid counter-screen** (`HSD11B1`, `CBR1`, `ALOX5`, `PTGR1`, `COX-1/2`) + **hERG patch-clamp** + **Ames `±S9`**.
4. Only if a true sub-micromolar, non-aggregating ligand is confirmed, initiate **medicinal chemistry** to drop `ALogP < 3.0`, raise `Fsp3 > 0.25`, achieve `LipE ≥ 5`, build an `H`-bond to catalytic `Tyr151`/`Ser138`, eliminate *o*-aminophenol bioactivation liabilities, and restore patentable CoM novelty — alongside legal review of Stanford's `WO2020252146A1` MoU estate.