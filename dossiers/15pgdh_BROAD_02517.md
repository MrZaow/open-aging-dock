# OpenAgingLab Tier 1 Primary Audit: Lifirafenib (`BROAD_02517`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unfit for chronic daily or intermittent pulse geroscience dosing)
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)
**Candidate:** Lifirafenib (`BGB-283`, `CHEMBL4209157`, free base) / Lifirafenib sesquimaleate (`CHEMBL4298146`)
**Docking Summary:** Consensus `-10.025 kcal/mol` (`conf1`: `-10.178`, `conf2`: `-9.872`), `max_tanimoto = 0.1881`, `QED = 0.4175`, contacts = 9 (4 polar), MD status = **not run** (`md_verdict: null`)

---

## 1. Executive Decision Summary

Lifirafenib (`BGB-283`) is an investigational, **unapproved Phase 1/2 oral Type II pan-RAF/EGFR dual kinase inhibitor** (`PMID:26208524`, `PMID:32182156`; zero FDA drug labels on openFDA). Although PubMed/EuropePMC reveal **no established prior publication linking lifirafenib to enzymatic inhibition of 15-PGDH**, and its docked scaffold is chemically distinct from canonical inhibitors such as SW033291 (`CHEMBL4061483`, `max_tanimoto = 0.1881`), **lifirafenib fails clinical safety and translational druggability gates outright for aging indications**:

1. **Severe polypharmacology & dose-limiting human toxicity:** Phase I monotherapy (`NCT02610361`, `n = 131`, `PMID:32182156`/`PMC7325368`) established an MTD of 40 mg QD and RP2D of 30 mg QD, limited by **Grade 4 reversible thrombocytopenia** (5/31 DLT-evaluable patients) and **Grade 3 ALT elevation** (1/31). Grade ≥3 TEAEs occurred in **74.3%** (dose escalation) and **70.8%** (dose expansion), with **58.3% serious TEAEs**, **19.8% AE-driven discontinuations**, and prominent Grade ≥3 treatment-related **hypertension (8.3–11.4%)** and **fatigue (7.3–11.4%)**.
2. **Direct human cytotoxicity below clinical exposure:** Lifirafenib exhibits human **HepG2 cytotoxicity at relative `IC50 = 500 nM`** (`CHEMBL5303711`, `PubChem AID 1962016`, `DOI:10.6019/EOS300108`), which is **4.8–7.9× below** steady-state total human plasma `Cmax,ss` (`2,412–3,945 nM` at 15–20 mg QD in `NCT03905148`).
3. **Zero safe target-engagement window:** On-target B-RAF inhibition (`8.8–53 nM`) and off-target VEGFR2 (`108 nM`) plus 11 additional kinases within 10-fold of B-RAF^V600E (`PMID:32182156`) are engaged at estimated free clinical concentrations (`24–395 nM` across `fu = 0.01–0.10`). Even intermittent 5-on/2-off dosing yields extensive accumulation (`3.3–6.1× Cmax`, `3.6–7.6× AUC`) without providing a benign exposure window for unvalidated 15-PGDH engagement.
4. **No OTC/generic access & target-level oncology caveat:** Research-use-only investigational compound (not FDA/EMA-approved, not OTC, no generic). Additionally, chronic systemic 15-PGDH suppression carries context-dependent GI neoplasia risk (`PMID:36288851`).

---

## 2. Chemical Identity, Salt Forms & Physicochemical Properties

| Parameter | Free Base (`CHEMBL4209157`) | Clinical/Salt Form (`CHEMBL4298146`) | Reference 15-PGDH Inhibitor (`SW033291`, `CHEMBL4061483`) |
| :--- | :--- | :--- | :--- |
| **PubChem CID** | `89670174` | `135395339` (sesquimaleate, 2:3) | Not cross-queried |
| **CAS Registry No.** | `1446090-79-4` (primary); `1446090-77-2` listed as PubChem synonym (404 on direct name lookup) | `1854985-74-2` | N/A |
| **UNII** | `8762XZS5ZF` | `9VU33DC00T` | N/A |
| **Formula / MW** | `C25H17F3N4O3` / `478.43 Da` | `C62H46F6N8O18` / `1305.1 Da` | `C21H20N2OS3` / `412.61 Da` |
| **InChIKey** | `NGFFVZQXSRKHBM-FKBYEOEOSA-N` | `CETNPISTLYWCDC-SWWFIDOGSA-N` | N/A |
| **Lipophilicity** | `XLogP = 3.7` (PubChem); `ALogP = 5.30` (ChEMBL) | Salt | `ALogP = 6.18` (ChEMBL) |
| **TPSA / HBD / HBA** | `89.13 Å²` / `2` / `5` (ChEMBL) or `8` (PubChem incl. F) | Salt | `61.97 Å²` / `1` / `5` |
| **Rot. Bonds / QED** | `3` / `0.42` (task `0.4175`); `4` aromatic rings; `1` Ro5 violation (`ALogP > 5`) | Salt | `6` / `0.38`; `1` Ro5 violation |
| **Commercial / Regulatory** | Investigational (`max_phase = 2.0`), unapproved (US FDA/openFDA 404); research vendors only; **not OTC/generic** | Investigational (`max_phase = 1.0`), `BGB-283 sesqui-maleate` | Preclinical chemical probe |

*Structure note:* Task SMILES (`O=C1CCc2c(Oc3ccc4c(c3)[C@@H]3[C@H](O4)[C@H]3c3nc4ccc(C(F)(F)F)cc4[nH]3)ccnc2N1`) and `CHEMBL4209157` SMILES (`...cc(C(F)(F)F)ccc4[nH]3...`) are tautomeric representations of the same `(1R,1aS,6bR)` benzimidazole stereoisomer (`NGFFVZQXSRKHBM-FKBYEOEOSA-N`). Its `3,4-dihydro-1,8-naphthyridin-2(1H)-one` hinge-binding motif linked to a rigid `cyclopropa[b]benzofuran` and `CF3`-benzimidazole Type II back-pocket warhead (`PMID:30118796`) drives potent, broad kinase binding.

---

## 3. Target Novelty & Structural Docking Audit (`15-PGDH`)

- **PubMed / EuropePMC Novelty:**
  - PubMed query `(lifirafenib OR "BGB-283" OR "BGB283") AND ("15-PGDH" OR HPGD OR "15-hydroxyprostaglandin" OR prostaglandin OR PGE2)`: **0 hits**.
  - EuropePMC query: **1 hit** (`PMC5770438`, 2018 *76th Annual Meeting of the Japanese Cancer Association* abstract compendium); full-text verification timed out, so co-occurrence across separate conference abstracts cannot be ruled out and is **not** evidence of a functional 15-PGDH report.
  - **ChEMBL / PubChem BioAssay check:** Zero experimental 15-PGDH (`CHEMBL1293255`) bioactivities reported for `CHEMBL4209157` or `CID 89670174`.
- **Docking Contact Analysis vs. Experimental 15-PGDH Structures:**
  - Verified 15-PGDH experimental structures (RCSB PDB): `2GDZ` (1.65 Å, NAD+), `8CVN` (2.4 Å, SW209415), `8CWL` (2.9 Å, SW222746), `8FD8` (3.3 Å, NADH), `9PFL` (1.65 Å, compound 1), `9PFM` (1.88 Å, compound 8b). Key aging biology established via `SW033291` (`PMID:26068857`, `PMID:33303683`, `PMID:40397680`, `PMID:34641449`/`PMC8512612`).
  - Reference potency on `CHEMBL1293255`: `SW033291` (`CHEMBL4061483`) achieves **`IC50 = 0.76–2.53 nM`** (`CHEMBL5726509`, `CHEMBL4049436`, `CHEMBL5726493`) and **`Ki = 0.1 nM`** (`CHEMBL4049436`, `CHEMBL5214995`).
  - Lifirafenib docked contacts (`ASN95_A`, `GLN148_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `SER138_A`) overlap UniProt `P15428` binding-site residues **`Ser138` and `Gln148`** and the cofactor **`NAD302_A`**, flanked by hydrophobic channel residues (`LEU139`, `MET143`, `PHE185`, `ILE190/194`, `LEU191`). However, direct contact with the annotated **catalytic proton acceptor `Tyr151`** (`P15428`) is absent, and **no MD simulation** has tested stability (`md_verdict: null`). Rigid lipophilic polyaromatics (`4` aromatic rings, `ALogP 5.30`, `3` rotatable bonds) commonly produce artificially favorable static docking scores (`-10.025 kcal/mol`) via π-stacking onto `NAD+` and desolvation rather than genuine enzymatic inhibition.

---

## 4. Known Pharmacology, Off-Target Kinome & Cytotoxicity

| Target / Assay | Organism / System | Potency / Outcome | Source (Verified ID) |
| :--- | :--- | :--- | :--- |
| **B-RAF (WT / V600E)** | Human, biochemical TR-FRET | `IC50 = 23.0 nM` (`pChEMBL 7.64`); `53.0 nM` (`pChEMBL 7.28`); `8.8 nM` (`pChEMBL 8.06`, unchecked target row) | `CHEMBL4184146` (`PMID:28505447`), `CHEMBL5726780` (`US-9895376-B2`), `CHEMBL5727546` (`US-10576087-B2`) |
| **A-RAF, C-RAF, EGFR** | Human | Active potent dual RAF/EGFR inhibitor (Type II, DFG-out) | `PubChem AID 1345502`, `AID 1345628`, `AID 1345687`; `PMID:26208524`, `PMID:30118796` |
| **VEGFR2 (KDR)** | Human | **`IC50 = 108 nM`** (linked to clinical hypertension) | `PMID:32182156` (`PMC7325368`, citing `PMID:26208524`) |
| **Broad Kinase Panel** | Human | `DDR1, DDR2, EPHA3, FLT3, ABL1, RET, EPHA7, EPHB2, MNK2, ZAK` within **10-fold of B-RAF^V600E `IC50`** | `PMID:32182156` (`PMC7325368`, citing `PMID:26208524`) |
| **HepG2 Cytotoxicity** | Human hepatoma (CellTiter-Glo) | **Relative `IC50 = 500 nM` (`0.5 µM`)** | `CHEMBL5303711` (`DOI:10.6019/EOS300108`), `PubChem AID 1962016` |
| **SARS-CoV-2 3CL-Pro / Vero-6** | Viral / cell screen | `13.63%` inhib. at 20 µM / `-0.27%` antiviral (inactive) | `CHEMBL4495564`, `CHEMBL4495565` |
| **15-PGDH (`HPGD`)** | Human | **Not measured** (docking prediction only) | N/A |

---

## 5. Human Pharmacokinetics, ADME Gaps & Free-Concentration Math

| PK / ADME Parameter | Human Value / Finding | Source |
| :--- | :--- | :--- |
| **Clinical Regimens** | Monotherapy: `5–60 mg QD` cont. (MTD `40 mg`, RP2D `30 mg QD`); Combo (`+mirdametinib`): `15–20 mg QD` cont. or 5-on/2-off (RDFE `15 mg QD` 5-on/2-off w/ 10 mg lead-in) | `NCT02610361` (`PMID:32182156`), `NCT03905148` |
| **Oral Bioavailability (`%F`) & Food Effect** | **Not publicly disclosed** (food-effect cohort included in `NCT03641586`, `n = 42`, no posted results). Validated HPLC-MS/MS plasma (`10–10,000 ng/mL`) & urine (`1–200 ng/mL`) assay exists (`PMID:30599278`, corrigendum `PMID:31255416`). | `NCT03641586`, `PMC7325368`, `PMID:30599278` |
| **Absorption (`Tmax`)** | Rapid: median **`2.0–3.0 h`** (mono `3 h`; combo ss `1.25–2.1 h`) | `PMID:32182156`, `NCT03905148` |
| **Steady-State `Cmax,ss` (Total, GeoMean)** | `15 mg QD` cont. (DL1): **`1,381.2 ng/mL` (`2,887 nM`)**<br>`20 mg QD` cont. (DL2): **`1,825.2 ng/mL` (`3,815 nM`)**<br>`20 mg QD` 5-on/2-off (DL3b): **`1,887.3 ng/mL` (`3,945 nM`)**<br>`15 mg QD` 5-on/2-off (DL4c/RDFE): **`1,154.2 ng/mL` (`2,412 nM`)** | `NCT03905148` Results (MW `478.43`) |
| **Single-Dose `Cmax` (Day 1)** | `10 mg` lead-in (OG007): **`173.0 ng/mL` (`362 nM`)** | `NCT03905148` Results |
| **Steady-State `AUClast,ss` (GeoMean)** | `15 mg QD` cont. (DL1): `9,397.5 h·ng/mL`; `20 mg QD` cont. (DL2): `10,329.6 h·ng/mL`; `15 mg QD` 5-on/2-off (DL4c): `7,043.0 h·ng/mL` | `NCT03905148` Results |
| **Accumulation & `t1/2`** | **`Cmax` accumulation: `3.3–6.1×`**; **`AUC` accumulation: `3.6–7.6×`** (C2D1/C1D1, `10–50 mg`). Apparent `t1/2 = 15–59 h` (`n = 3`, caution: sampling ≤72 h). | `PMID:32182156` (`PMC7325368`) |
| **Plasma Protein Binding (`fu`)** | **Not publicly disclosed** (0 mentions in `PMC7325368`/ChEMBL/PubChem). High lipophilicity (`ALogP 5.30`) suggests low `fu` (~`0.01–0.10`). | Data gap flagged |
| **Metabolism (CYP/UGT/SULT), hERG, QTc, CNS/BBB** | **Not publicly disclosed** in open primary sources (0 mentions in `PMC7325368`). Urinary assay implies some renal sampling (`PMID:30599278`). Brain metastases were excluded (`PMC7325368`); BBB penetration unknown. | Data gap flagged |

### Free-Concentration Sensitivity Math (`Cmax,u` vs. Potencies, MW = `478.43 Da`)

Because human `fu` is unpublished, `Cmax,u` is evaluated across plausible sensitivity bounds (`fu = 0.01–0.10`):

| Dose / Schedule (`NCT03905148`) | Total `Cmax,ss` | `Cmax,u` (`fu=0.01`) | `Cmax,u` (`fu=0.05`) | `Cmax,u` (`fu=0.10`) | vs. HepG2 `IC50` (`500 nM`, total) | vs. B-RAF (`8.8–53 nM`) / VEGFR2 (`108 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `10 mg` single dose (Day 1) | `362 nM` | `3.6 nM` | `18.1 nM` | `36.2 nM` | `0.72×` | Approaches/exceeds B-RAF `IC50` at `fu≥0.05` |
| `15 mg QD` 5-on/2-off (RDFE) | `2,412 nM` | `24.1 nM` | `120.6 nM` | `241.2 nM` | **`4.8×`** | Exceeds B-RAF at all `fu`; VEGFR2 at `fu≥0.05` |
| `15 mg QD` continuous (DL1) | `2,887 nM` | `28.9 nM` | `144.4 nM` | `288.7 nM` | **`5.8×`** | Exceeds B-RAF at all `fu`; VEGFR2 at `fu≥0.05` |
| `20 mg QD` continuous (DL2) | `3,815 nM` | `38.2 nM` | `190.8 nM` | `381.5 nM` | **`7.6×`** | Exceeds B-RAF at all `fu`; VEGFR2 at `fu≥0.05` |

*Key insight:* No clinical or sub-clinical dose provides selective exposure to an unvalidated 15-PGDH target while sparing pan-RAF (`8.8–53 nM`), EGFR, VEGFR2 (`108 nM`), DDR1/2, FLT3, and hepatocyte viability (`500 nM`). Note: clinical monotherapy RP2D (`30 mg QD`) would yield even higher total exposure (~`5–6 µM` scaling roughly linearly per `PMID:32182156`).

---

## 6. Clinical Safety, Trials & Risk-Benefit Assessment

| Trial / Dataset | Design / Status | Key Safety & Efficacy Findings |
| :--- | :--- | :--- |
| **`NCT02610361`** (`PMID:32182156`, `PMC7325368`, BeiGene) | Phase 1 mono, `n = 131` (35 esc, 96 exp), **COMPLETED** | **DLTs (6/31):** Gr 4 thrombocytopenia (`n=5`, peripheral/bone-marrow-sparing; 1 transfusion, 4 prednisolone), Gr 3 ALT↑ (`n=1`). **Esc (n=35):** Gr≥3 TEAEs `74.3%`; Gr≥3 TRAEs thrombocytopenia `14.3%`, HTN `11.4%`, fatigue `11.4%`; D/C `14.3%`. **Exp (n=96, 30 mg/d):** Gr≥3 TEAEs `70.8%`, SAEs `58.3%`, D/C `19.8%` (fatigue `n=5`, thrombocytopenia `n=2`), dose mod `52%`; Gr≥3 TRAEs HTN `8.3%`, fatigue `7.3%`. All-grade fatigue `49–68.6%`, acneiform dermatitis `42.9%` (esc), decreased appetite `36.5%` (exp). **No cutaneous SCC/keratoacanthoma.** Deaths: 4 (6 unrelated TEAEs). |
| **`NCT03641586`** (BeiGene) | Phase 1 mono + food effect, China, `n = 42`, **COMPLETED** | No posted ClinicalTrials.gov results. |
| **`NCT03905148`** (BeiGene, + mirdametinib) | Phase 1 combo, `n = 90`, **TERMINATED** (futility; sponsor cited no safety trigger) | Max exposure `5.23 yr` (Part A). Aggregate combo AEs (`n=90`): **SAEs ≥1: `49/90 (54.4%)`**; deaths `5/90` (attribution not isolated here); serious pyrexia `6.7%`, small intestinal obstruction `5.6%`, thrombocytopenia `4.4%`, febrile neutropenia `2.2%`, AFib `2.2%`, AKI `2.2%`. Other AEs: fatigue `48.9%`, dermatitis acneiform `48.9%`, diarrhea `44.4%`, nausea `37.8%`, rash `22.2%`, alopecia `22.2%`, **ALT↑ `22.2%`, AST↑ `20.0%`, HTN `20.0%`**. Part B NRAS-mutant ORR: `20.0%`. |

- **Non-oncology / Geroscience Safety Verdict:** **Categorically unacceptable (`REJECTED_CLINICAL_SAFETY`)**. Severe hematologic (Gr 4 thrombocytopenia), vascular (Gr≥3 HTN, VEGFR2-linked), hepatic (Gr 3 ALT DLT; HepG2 `500 nM` cytotoxicity), dermatologic (EGFR-driven acneiform rash), and constitutional (Gr≥3 fatigue) toxicities, combined with long accumulation (`t1/2` up to `59 h`), uncharacterized CYP/hERG/DDI/reproductive liabilities, and tumor-suppressor concerns for chronic 15-PGDH inhibition (`PMID:36288851`), prohibit both chronic daily and intermittent pulse repurposing.
- **Note for Medicinal Chemistry (Non-Repurposing Only):** If recombinant 15-PGDH screening ever confirmed direct inhibition by this scaffold, complete redesign away from the `3,4-dihydro-1,8-naphthyridin-2(1H)-one` kinase-hinge motif and Type II `CF3`-benzimidazole would be mandatory to abolish pan-RAF/EGFR/VEGFR2 activity.