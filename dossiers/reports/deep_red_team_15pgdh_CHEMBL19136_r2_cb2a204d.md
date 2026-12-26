<!-- task_key=deep_red_team:15pgdh_CHEMBL19136:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL19136`

**Verdict:** `DOWNGRADE_RISK` (reversing prior Round 1 `PROMISING_NOVEL` characterization)
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, `CHEMBL1293255`, UniProt `P15428`, ref. crystal `PDB:2GDZ`)
**Candidate:** `CHEMBL19136` — 2-[[4-(1H-tetrazol-5-ylmethyl)phenoxy]methyl]quinoline (`5-[4-(2-quinolylmethyloxy)benzyl]tetrazole`)
**SMILES:** `c1ccc2nc(COc3ccc(Cc4nnn[nH]4)cc3)ccc2c1` | **InChIKey:** `XFZHNLAPVOHWLM-UHFFFAOYSA-N`
**Physicochemical & Docking Profile:** `C18H15N5O`, `MW 317.35 Da`, `ALogP 2.92`, `TPSA 76.58 Å²`, `HBD 1`, `HBA 5`, `RTB 5`, `HA 24`, `4` aromatic rings, `Fsp3 = 0.111` (2/18 C), `QED 0.61`, `0` Ro5 violations; consensus docking `-10.362 kcal/mol` (`LE_dock = 0.432 kcal/mol/HA`), MD `STABLE_BINDER` (`RMSD 1.493 Å`, interaction `-28.0 kcal/mol`), `max_tanimoto = 0.2424` vs known 15-PGDH actives. *(PubChem API returned HTTP 429; no PubChem CID or CAS asserted for `CHEMBL19136`.)*

---

## Executive Rationale

The Round 1 label (*"clean quinoline-tetrazole acid isostere... benign 275 nM CysLT1 activity"*) does **not** survive Tier 6 red-teaming. Although **composition-of-matter IP has expired** (`US4839369A`, ~2006) — ruling out `PATENT_BLOCK` — `CHEMBL19136` warrants `DOWNGRADE_RISK` due to four converging liabilities:
1. **Unvalidated primary potency vs proven off-target pharmacology:** Zero experimental 15-PGDH activity exists in ChEMBL/PubMed, yet `CHEMBL19136` is an established **in vitro and orally in vivo active CysLT1/LTD4 antagonist** (`Ki = 275 nM`, `90%` oral bronchoconstriction inhibition at `25 mg/kg`). All 10 ChEMBL analogs at `≥0.70` Tanimoto are potent CysLT1 antagonists (`Ki = 7.3–160 nM`), and meta-regioisomer `Wy-49,451` (`CHEMBL81199`, `0.7755`) inhibits **5-LOX (`3.9–6.2 µM`) and COX (`13.4 µM`)** — COX inhibition directly opposes 15-PGDH's PGE2-elevating mechanism.
2. **Translational PK/metabolism warnings from closest clinically profiled scaffold cousin (`RG-12525`, `CHEMBL18518`):** `PPB > 99.9%` (`f_u < 0.001`), potent in vitro **CYP3A4 inhibition** (`Ki = 0.5 µM`), extensive **UGT1A1/UGT1A3 tetrazole N2-glucuronidation** (predominant human plasma metabolite + jejunal first-pass clearance), and 6-month rodent **hepatocellular hypertrophy / BAT proliferation / estrous arrest / male mouse nephrotoxicity**.
3. **Flat aromatic risk & class safety:** `Fsp3 = 0.111` (4 aromatic rings), quinoline AMES/AO/phototoxicity alerts, **montelukast FDA 2020 Boxed Warning** (neuropsychiatric), **zafirlukast hepatotoxicity**, and `NaN3` azide scale-up hazard.
4. **HPGD chronic-dosing oncology risk & competitive potency bar:** Clinical benchmarks are already sub-nanomolar (`SW033291` `Ki = 0.1 nM`; 2025 bicyclics `IC50 = 0.05 nM`), and `MF-300` has completed Phase 1 (`NCT07613684`) entering Phase 2b sarcopenia (`NCT07921420`).

---

## 1. Patent, Prior-Art & Freedom-to-Operate (FTO) Landscape

| Patent / Pub | Assignee | Filing / Grant (Status) | Scope & Relevance to `CHEMBL19136` / 15-PGDH | FTO Risk |
| :--- | :--- | :--- | :--- | :--- |
| **`US4839369A`** | Rorer Pharmaceutical Corp. (Youssefyeh et al.) | Filed `1985-04-16`; granted `1989-06-13` (**Expired ~`2006-06-13`**) | *"Aryl and heteroaryl ethers as agents for the treatment of hypersensitive ailments."* Explicitly exemplifies `5-[4-(2-quinolylmethyloxy)benzyl]tetrazole` synthesis (`NaN3`/`NH4Cl`, DMF, `140 °C`, 20 h; m.p. `173–175 °C`). Pre-URAA 17-yr term expired; no FDA approval/PTE. | **Low (CoM public domain); destroys CoM novelty** |
| **`WO2013158649A1`** | Case Western / U. Kentucky / UT System | Published 2013 (active family) | Foundational *"Compositions and Methods of Modulating 15-PGDH Activity"* (SW033291 lineage; tissue regeneration, GI, BMT). Broad aryl/heteroaryl Markush & method-of-use claims. | **Moderate–High (method-of-use / Markush check required)** |
| **`WO2020160151A1`** | Kyorin Pharmaceutical | Published 2020 (pending/active) | *"15-PGDH Inhibitors"* — explicitly cites quinoline/heterocyclic derivatives. Needs claim-chart verification. | **Moderate (scaffold & use review)** |
| **`WO2021151014A1` / `US11345702B1`** | Myoforte Therapeutics (Epirium-linked) | Published 2021 / Granted 2022 (`CHEMBL5729136`) | *"PGDH Inhibitors and Methods of Making and Using."* ChEMBL-exemplified actives (`CHEMBL5915247`, `IC50 = 0.5 nM`) are bicyclic/indole carboxamides — structurally distinct from `CHEMBL19136`, but method-of-use claims cover aging/muscle indications. | **Moderate (use-claim encroachment possible)** |
| **`US8735445B2` / `US11312714B2`** | L'Oréal / UC Regents | Granted 2014 / 2022 | Skin/hair pigmentation (broadly mentions tetrazole/quinoline 15-PGDH inhibitor classes) and hair-growth modulation. Non-sarcopenia indications, narrow commercial overlap. | **Low–Moderate (indication-specific)** |
| **2025 Patent Highlight (`PMID:40104792`)** | Various (`CHEMBL6115043`) | `ACS Med Chem Lett` 2025, 16:366–367 | 5,6- and 6,6-fused bicyclic 15-PGDH modulators (`CHEMBL6151495`, `IC50 = 0.05–0.3 nM`) for GI/bowel disorders; distinct chemotype, sets extreme potency bar. | **Low (CoM) / High (competitive bar)** |

**IP Strategic Conclusion:** No `PATENT_BLOCK` on `CHEMBL19136` composition of matter, **but zero ownable CoM exclusivity** because `CHEMBL19136` is exact 1985/1990 prior art (`US4839369A`, `PMID:2157009`, `PMID:2104935`). Commercialization would require either narrow method-of-use claims (vulnerable to prior-art/enablement challenges) or **novel scaffold-hopping analogs** engineered away from both `US4839369A` and `WO2013158649A1`/`WO2020160151A1` Markush definitions.

---

## 2. ChEMBL Close-Analog Selectivity & SAR Matrix (`≥0.70` Tanimoto + Key Comparators)

ChEMBL similarity search returns **11 compounds at `≥0.70` Tanimoto** (`43` at `≥0.55`, `316` at `≥0.40`). **Every single `≥0.70` analog is a documented CysLT1/LTD4 antagonist** — there is zero selectivity cliff favoring 15-PGDH.

| ChEMBL ID (Name) | Sim. (%) | MW / ALogP | Primary Target Activity | In Vivo / Secondary Activity | Ref. |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **`CHEMBL19136`** | 100.0 | 317.35 / 2.92 | CysLT1 `Ki = 275 nM` (`pChEMBL 6.56`, GP lung); `IC50 = 1000 nM` (`CHEMBL2094254`)* | **Oral GP:** `90%` inh. LTD4 & `76%` OVA bronchoconstriction (`25 mg/kg` i.g.); `88%` i.d. (`-15%/4%` at `3 mg/kg`) | `PMID:2157009`, `PMID:2104935` |
| `CHEMBL18816` (para-RG) | 95.45 | 423.48 / 4.50 | CysLT1 `Ki = 8.5 nM` (`pChEMBL 8.07`) | LTC4 lung strip `IC50 = 12 nM`; oral anaphylaxis `ED50 = 30 mg/kg` | `PMID:2157010` |
| `CHEMBL18405` | 81.63 | 423.48 / 4.50 | CysLT1 `Ki = 7.3 nM` (`pChEMBL 8.14`) | LTC4 `IC50 = 20 nM`; oral wheal `ED50 = 6.8 mg/kg` | `PMID:2157010` |
| `CHEMBL18597` | 81.63 | 423.48 / 4.50 | CysLT1 `Ki = 8.0 nM` (`pChEMBL 8.10`) | LTC4 `IC50 = 34 nM`; oral wheal `ED50 = 3.0 mg/kg` | `PMID:2157010` |
| `CHEMBL18177` | 80.85 | 331.38 / 3.11 | CysLT1 `Ki = 160 nM` (`pChEMBL 6.80`) | LTD4 spasmogenic `IC50 = 280 nM` | `PMID:2157009` |
| `CHEMBL97541` | 77.55 | 359.43 / 3.89 | CysLT1 `Ki = 18 nM` (`pChEMBL 7.75`) | `IC50 = 36–45 nM`; oral anaphylaxis `100%` inh. | `PMID:2157009`, `PMID:2170649` |
| **`CHEMBL81199` (`Wy-49,451`)** | 77.55 | 317.35 / 2.92 | meta-isomer; GP trachea `pKB = 6.70`; oral `ED50 = 3.0 mg/kg` (LTD4) | **5-LOX `IC50 = 3.9–6.2 µM` (`CHEMBL312`); COX `IC50 = 13.4 µM` (`CHEMBL2095157`)**; rat paw edema `30%` inh. | `PMID:2104935`, `PMID:1635053` |
| `CHEMBL131266` | 75.00 | 450.50 / 4.10 | CysLT1 `Ki = 108 nM` (`pChEMBL 6.97`) | CoMFA/pharmacophore series | `PMID:10669566` |
| `CHEMBL328815` | 73.58 | 399.50 / 4.53 | CysLT `Ki = 15 nM` (`pChEMBL 7.82`) | `IC50 = 20 nM`; oral wheal/anaphylaxis `ED50 = 10/12 mg/kg` | `PMID:2170649` |
| `CHEMBL97287` | 73.47 | 361.41 / 3.34 | CysLT1 `Ki = 69 nM` (`pChEMBL 7.16`) | `IC50 = 250 nM`; ADMET **`t1/2 ~ 4.0 hr`** (`CHEMBL612558`); wheal `ED50 = 7 mg/kg` | `PMID:2157009`, `PMID:2170649` |
| `CHEMBL18671` | 73.08 | 423.48 / 4.50 | CysLT1 `Ki = 10 nM` (`pChEMBL 8.00`) | LTC4 `IC50 = 12 nM`; oral wheal/anaphylaxis `ED50 = 1.8/10 mg/kg` | `PMID:2157010` |
| `CHEMBL418551` (`RG-7152`) | 62.96 | 361.41 / 3.34 | CysLT1 `Ki = 38 ± 6 nM` (no 5-LOX inh.) | Oral GP bronchoconstriction `ED50 = 1.1 mg/kg` | `PMID:2157009` |
| **`CHEMBL18518` (`RG-12525`)** | 53.57† | 423.48 / 4.50 | CysLT1 `Ki = 3.0 nM` (`pChEMBL 8.52`); `Kd = 3.98 nM` | Human `800 mg` PO: `7.5×` LTD4 PC20FEV1 shift (`PMID:1958449`); PPAR-γ agonist; **CYP3A4 `Ki = 0.5 µM`** (`PMID:11269571`) | `PMID:2157010`, `PMID:11269571` |

*\*ChEMBL curation artifact: `CHEMBL685586` (`IC50 = 1000 nM`) is linked to `Homo sapiens` `CHEMBL2094254`, but the assay description specifies **guinea pig parenchymal strips**. Human CysLT1 affinity for `CHEMBL19136` has **never been measured** directly.*
*†ChEMBL Morgan circular fingerprint lowers `RG-12525` (`ortho` isomer) to `53.57%` vs `95.45%` for its `para` isomer `CHEMBL18816`.*

**Benchmark 15-PGDH Potency & Drug-Likeness:** `SW033291` (`CHEMBL4061483`) exhibits `Ki = 0.1 nM` (`PMID:26068857`), `MW 412.61`, `ALogP 6.18`, `QED 0.38`, `1 Ro5`; recent 2025 bicyclics (`CHEMBL6151495`, `PMID:40104792`) achieve `IC50 = 0.05–0.3 nM`. `CHEMBL19136`'s **sole genuine advantage** is smaller, cleaner physicochemistry (`MW 317.35`, `ALogP 2.92`, `QED 0.61`, `0 Ro5`, `LipE = 5.08` *if* `pKi = 8.0` vs `3.64` measured at CysLT1).

---

## 3. Clinical PK, Unbound Exposure Math (`Cmax,u`) & Metabolic Liability

No human PK or ClinicalTrials.gov records exist for `CHEMBL19136` (`0` trials). Clinical precedent derives from **`RG-12525` (`CHEMBL18518`)**:
- **Clinical dosing:** `25–200 mg` single oral dose in mild asthma (`PMID:8154635`; `200 mg` significantly improved FEV1, peak `4–5 h`, no acute lab abnormalities), `800 mg` oral (`PMID:1958449`, `7.5×` shift in LTD4 PC20FEV1), and `100 mg` / `600 mg` qd × 4 days in healthy men (`PMID:11269571`).
- **Protein binding & DDI paradox (`PMID:11269571`):** `RG-12525` exhibits **`PPB > 99.9%` (`f_u < 0.001`)**. Although it potently inhibited **CYP3A4 in vitro (`Ki = 0.5 µM`)**, `100` and `600 mg` qd did **not** shift oral midazolam AUC (`110.6` [98.7–124.1] and `98.4` [84.4–114.7]) because `f_u < 0.001` depressed `Cmax,u` well below `Ki`.
- **Tetrazole N2-glucuronidation (`PMID:11181497`):** The tetrazole **`N2`-glucuronide** is the **predominant human plasma metabolite** (`UGT1A1`: `0.109 nmol/min/mg`; `UGT1A3`: `0.125 nmol/min/mg`; HLM `Km = 16.6–21.1 µM`, `2.5–15.4 nmol/min/mg` [6-fold donor variability across 21 HLMs], also active in human jejunum microsomes → presystemic clearance barrier; monkey > rat). Because `CHEMBL19136` retains the exact `(1H-tetrazol-5-ylmethyl)phenyl` motif, **`UGT1A1/1A3` clearance and Gilbert-syndrome bilirubin competition** are acute predicted liabilities.

### Free-Concentration (`Cmax,u`) Target Coverage & Selectivity Sensitivity Matrix (`MW = 317.35 Da`)

| Hypothetical 15-PGDH `Ki` | `Cmax,u` / CysLT1 `Ki` (`275 nM`) at `1×` / `10×` `Ki` | `Cmax,tot` (µM / µg·mL⁻¹) for `1× Ki` at `f_u = 0.001` | `f_u = 0.005` | `f_u = 0.010` | `f_u = 0.050` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** *(required bar)* | `0.04×` / `0.36×` *(safe)* | `10.0 µM` (`3.17`) | `2.0 µM` (`0.63`) | `1.0 µM` (`0.32`) | `0.2 µM` (`0.06`) |
| **`50 nM`** | `0.18×` / `1.82×` *(borderline)* | `50.0 µM` (`15.9`) | `10.0 µM` (`3.17`) | `5.0 µM` (`1.59`) | `1.0 µM` (`0.32`) |
| **`275 nM`** *(equip. CysLT1)* | **`1.00×` / `10.0×` *(engaged)*** | `275 µM` (`87.3`) | `55.0 µM` (`17.5`) | `27.5 µM` (`8.73`) | `5.5 µM` (`1.75`) |
| **`1000 nM`** *(weak hit)* | **`3.64×` / `36.4×` *(dominant)*** | `1000 µM` (`317`) | `200 µM` (`63.5`) | `100 µM` (`31.7`) | `20.0 µM` (`6.35`) |

**Key Quantitative Insight:** Lowering `ALogP` from `4.50` (`RG-12525`) to `2.92` (`CHEMBL19136`) likely raises `f_u` into the `0.005–0.05` range, alleviating the extreme `Cmax,tot` burden — **but simultaneously unmasks CysLT1, CYP3A4, PPAR-γ, and COX/5-LOX off-target engagement** unless experimental `15-PGDH Ki ≤ 3–10 nM` (`≥30–100×` selectivity window over CysLT1 `275 nM`).

---

## 4. Toxicology, Structural Alerts, Assay Interference & HPGD Oncology Risk

- **Subchronic toxicity (`RG-12525`, 6-mo PO, `PMID:8566477`):** Dose-limiting species-dependent effects: increased liver weight (mice/rats/monkeys) with rodent diffuse hepatocellular hypertrophy and mild CYP/peroxisomal induction; rodent brown adipose tissue proliferation (interscapular/mediastinal/bone marrow, classic PPAR-γ signal); reversible female rat estrous-cycle arrest (failure to progress to luteal phase); and **nephrotoxicity in mice (males > females)**.
- **LTRA class regulatory warnings:** **Montelukast** (quinoline-core CysLT1 antagonist) carries a **March 2020 FDA Boxed Warning** for serious **neuropsychiatric events** (suicidality, depression, nightmares); **zafirlukast** carries **hepatotoxicity / fulminant liver failure** warnings tied to **CYP2C9/CYP3A4** mechanism-based inactivation and reactive iminium metabolites.
- **Structural & CMC alerts (no PAINS flags, but non-benign core):**
  - **Quinoline heterocycle (unblocked C-3/C-4/C-6/C-7):** **AMES mutagenicity** alert (CYP epoxidation/enamine-epoxide pathway; ICH M7 scrutiny), **aldehyde oxidase (AO)** cytosolic first-pass clearance liability, phototoxicity potential, and DILI risk.
  - **High planarity (`Fsp3 = 0.111`, 4 aromatic rings):** Poor crystalline aqueous solubility/colloidal aggregation risk (note `RG-12525` required polymorph engineering, `PMID:8742935`), π-stacking promiscuity (hERG/CYP).
  - **Process safety:** `US4839369A` uses stoichiometric `NaN3`/`NH4Cl` in DMF at `140 °C` (`HN3` explosion hazard at scale).
- **Assay interference:** Coupled NAD⁺/NADH (`340 nm`/diaphorase/resazurin) 15-PGDH assays are vulnerable to **quinoline UV absorbance/fluorescence quenching** and **flat-scaffold colloidal aggregation** (`pKa ~ 4.5–5` tetrazole). Orthogonal non-optical readout is mandatory.
- **On-target chronic vs pulse aging liability (`HPGD`):** While `15-PGDH` overexpression drives aged sarcopenia (`PMID:33303683`; `MF-300` Phase 1 `NCT07613684`, Phase 2b `NCT07921420`), `15-PGDH` is an established **tumor suppressor** (especially colorectal neoplasia, where PGE2 promotes proliferation/EMT; contrast chemoprevention context `NCT01465113`, `NCT01661764`). **Chronic continuous systemic inhibition** carries unacceptable long-term oncogenic/GI-polyp uncertainty for a healthy-aging cohort; only **intermittent/pulsed dosing** or **frailty/sarcopenia-stratified** short courses with colonoscopy/polyp exclusion are translationally defensible.

---

## 5. Docking/MD Critique & Mandatory Gatekeeping Counter-Screens

- **Pose warning:** Contacts list `ALA140_A, GLN148_A, GLY184_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A` (canonical `PDB:2GDZ` hydrophobic tunnel + `NAD+`), yet omit catalytic triad **`SER138` and `TYR151`**. Planar `Fsp3 = 0.111` ligands routinely achieve artificially favorable docking (`-10.36 kcal/mol`) by π-stacking onto `NAD302` nicotinamide and `PHE185` without true productive inhibition.
- **Go / No-Go Tier 7 Assay Cascade (abort if any fails):**
  1. **Orthogonal 15-PGDH enzyme assay:** Recombinant human `P15428` **LC-MS/MS `PGE2 → 15-keto-PGE2`** + `0.01% Triton X-100` detergent control (detoxifies aggregation & UV quenching) + **SPR/ITC**; **Go threshold:** `IC50 ≤ 30 nM` (`Ki ≤ 10 nM`), Hill slope `0.8–1.2`, reversible.
  2. **Eicosanoid & GPCR selectivity panel:** **Human CysLT1 / CysLT2** (`≥100×` margin required over `Ki`), **COX-1 / COX-2** (`IC50 > 10 µM` — must NOT block PGE2 synthesis!), **5-LOX / FLAP**, **PPAR-γ** (`> 10 µM`).
  3. **ADME / Safety battery:** `f_u` (human/mouse plasma equilibrium dialysis), **HLM/hepatocyte `UGT1A1/1A3` N2-glucuronidation & AO** (cytosol ± hydralazine), **CYP3A4/2C9/2C8** direct + TDI, **hERG patch-clamp** (`IC50 > 30 µM`, `≥30× Cmax,u`), **AMES ± S9** (TA98/TA100/TA1535/TA1537/WP2), **HepG2/PHH DILI + GSH trapping**, and **phototoxicity** (3T3 NRU).

---

## 6. Consolidated FTO & Liability Summary Table

| Dimension | Finding & Quantitative Evidence | Severity | Mitigation / Gate |
| :--- | :--- | :---: | :--- |
| **CoM Patent / FTO** | `US4839369A` (`1985/1989`) explicitly exemplifies `CHEMBL19136` — **expired ~2006** | **Low (FTO)** / **High (No CoM)** | Novel scaffold hop required for proprietary IP |
| **15-PGDH Use-IP** | `WO2013158649A1`, `WO2020160151A1`, `WO2021151014A1`, `US11345702B1` | **Moderate** | Freedom-to-operate claim-chart by counsel |
| **Primary Target Evidence** | `0` wet-lab 15-PGDH records; `SER138`/`TYR151` absent from pose contacts | **Critical** | LC-MS `15-keto-PGE2` + SPR + detergent control |
| **CysLT1 / COX / 5-LOX** | `Ki = 275 nM` (self); `10/10` analogs `7.3–160 nM`; `Wy-49,451` COX `13.4 µM` | **High** | Human CysLT1/2, COX-1/2, 5-LOX, PPAR-γ panel |
| **PPB / CYP3A4 / UGT** | `RG-12525`: `f_u < 0.001`, CYP3A4 `Ki = 0.5 µM`, `UGT1A1/1A3` N2-gluc. | **High** | Measure `f_u`, UGT1A1/1A3, AO, CYP3A4/2C9 TDI |
| **AMES / hERG / DILI / QT** | Unblocked quinoline + `Fsp3 = 0.111`; mouse nephrotox & rodent liver wt (`RG-12525`); montelukast/zafirlukast warnings | **High** | AMES ±S9, hERG, PHH/GSH, 3T3 phototoxicity |
| **Chronic HPGD Safety** | `15-PGDH` tumor suppressor (CRC/PGE2 axis); clinical comps target sarcopenia | **Moderate–High** | Pulsed dosing, GI polyp exclusion, short trials |
| **CMC / Process** | `US4839369A`: `NaN3`/`NH4Cl`, DMF, `140 °C` (`HN3` hazard) | **Low–Mod** | Alternate azide-free/flow synthesis at scale |

**References (Verified):** `PMID:2157009` (`DOI:10.1021/jm00166a016`); `PMID:2157010` (`DOI:10.1021/jm00166a017`); `PMID:2104935` (`DOI:10.1021/jm00163a039`); `PMID:2170649` (`DOI:10.1021/jm00172a024`); `PMID:1635053` (`DOI:10.1021/jm00092a001`); `PMID:10669566` (`DOI:10.1021/jm990387k`); `PMID:11181497` (*Drug Metab Dispos* 2001, 29:289–295); `PMID:11269571` (`DOI:10.1177/00912700122010122`); `PMID:8566477` (`DOI:10.1006/faat.1995.1154`); `PMID:8154635` (*Ann Allergy* 1994, 72:348–352); `PMID:1958449` (`DOI:10.1111/j.1365-2125.1991.tb03941.x`); `PMID:26068857` (`DOI:10.1126/science.aaa2340`); `PMID:33303683` (`DOI:10.1126/science.abc8059`); `PMID:40104792` (`DOI:10.1021/acsmedchemlett.5c00010`); `NCT07613684`, `NCT07921420`, `NCT01465113`, `NCT01661764`; `US4839369A`, `WO2013158649A1`, `WO2020160151A1`, `WO2021151014A1`, `US11345702B1`, `US8735445B2`, `US11312714B2`; `CHEMBL1293255` (`P15428`, `PDB:2GDZ`).