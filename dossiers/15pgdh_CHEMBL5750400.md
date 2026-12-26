# Tier 1 Primary Audit: Ofirnoflast (`CHEMBL5750400` / HT-6184) vs. 15-PGDH (`CHEMBL1293255`)

**Task Key:** `primary_audit:15pgdh_CHEMBL5750400` | **Audit Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(conditional on experimental target validation and PK/safety disclosure)*

---

## 1. Executive Summary

Ofirnoflast (**HT-6184**, `CHEMBL5750400`, CAS `2731294-23-6`) is a proprietary, Phase 2, orally administered allosteric **NEK7/NLRP3 inflammasome** inhibitor developed by Halia Therapeutics (`PMID:40754685`). It is **completely novel** with respect to **15-hydroxyprostaglandin dehydrogenase [NAD+] (15-PGDH; `HPGD`, `CHEMBL1293255`, UniProt `P15428`)**: zero PubMed, EuropePMC, or ChEMBL records link ofirnoflast or HT-6184 to 15-PGDH. Structurally, 7 of 9 docked protein contacts (`ASN95_A`, `GLN148_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET213_A`) plus `NAD301_A` overlap directly with the orthosteric pocket occupied by co-crystallized inhibitor `SWL` in human 15-PGDH (`PDB:9PFM`, 1.88 Å).

However, **critical translational data are absent**: (i) zero experimental 15-PGDH biochemical/cellular assay data (`IC50`/`Ki`/`Kd`) and no MD simulation validation (`md_verdict: null`); (ii) **no publicly disclosed human PK parameters** (`Cmax`, `AUC`, `t1/2`, `%F`, `fu`, `CL/F`, `Vd/F`) despite completion of Phase 1 `NCT05447546` in July 2023; (iii) severe projected **unbound exposure shortfall** at the clinical **1–4 mg PO QD** dose range unless true 15-PGDH affinity is single-digit nanomolar (implausible from docking alone given `±2–3 kcal/mol` error and `max_tanimoto = 0.1574`); (iv) no public hERG, DILI, CYP/DDI, or carcinogenicity package; and (v) heavy patent protection with no OTC/generic access. Conversely, short-term Phase 2a human safety (`n = 23`, 2 mg PO QD 5d/2d up to 32 weeks) showed **0 SAEs and no myelosuppression** (`10.1182/blood-2025-5622`), ruling out a premature `REJECTED_CLINICAL_SAFETY` call.

---

## 2. Identity, Physicochemical Properties & Drug-Likeness

| Property | Value | Source / Audit Note |
| :--- | :--- | :--- |
| **INN / Codes** | Ofirnoflast / `HT-6184`, `HT6184` | ChEMBL `CHEMBL5750400`; PubChem lists `"OFIRNOLAST [USAN]"` (minor spelling variant) |
| **Registry IDs** | CAS `2731294-23-6` · CID `162365111` · UNII `54PY2PBN7S` · DrugBank `DB21679` · KEGG `D13076` · NCIt `C206955` · IUPHAR `13227` · BindingDB `522987` | InChIKey `MJUUWYZZPRAKCW-UHFFFAOYSA-N` |
| **Formula / MW** | `C23H19F4N7O2` / `501.44 Da` (exact `501.1536 Da`) | Slightly exceeds Ro5 MW 500 |
| **Lipophilicity** | PubChem `XLogP3 = 3.5` vs. ChEMBL `ALogP = 5.38` | Method divergence (`1.88` log units); diarylurea + CF3-cyclopropyl typically tracks higher apparent logP/logD and PPB |
| **TPSA / HBD / HBA** | `123.89 Å²` / `3` / `7` (ChEMBL) or `10` (PubChem incl. F) | Veber-compliant (`TPSA ≤ 140`, `RotB = 5`); borderline for passive BBB penetration |
| **QED / Ro5 / Charge** | `QED = 0.3156` (ChEMBL `0.32`) / `2` Ro5 violations (MW, ALogP) / Charge `0` | `36` heavy atoms, `4` aromatic rings, complexity `842`, NP-likeness `-1.14` |
| **ChEMBL Metadata Flag** | `oral: false`, `max_phase: 2.0`, `black_box_warning: 0`, `withdrawn_flag: false` | `oral: false` reflects unapproved/uncurated metadata; oral capsules/tablets are used clinically (`NCT05447546`, `NCT07738510`) |

**Chemical Motifs & Structural Alerts:** 4-amino-7-cyclopropylpyrrolo[2,3-*d*]pyrimidine (classic adenine-mimetic kinase hinge motif — implies off-target **kinome polypharmacology risk**), *ortho*-fluoro-diarylurea (high crystal lattice energy, poor expected aqueous solubility, elevated PPB; *o*-F mitigates reactive aniline bioactivation), and 5-[1-(trifluoromethyl)cyclopropyl]-isoxazole (lipophilic metabolic-stability group; triggers PubChem PFAS classification). No reactive electrophiles/Michael acceptors or classical PAINS warheads.

---

## 3. Target Novelty, Structural Audit & Known Pharmacology

### 3.1 Novelty vs. 15-PGDH (`CHEMBL1293255`, UniProt `P15428`)
- **Literature novelty:** Zero hits in PubMed or EuropePMC connecting `ofirnoflast` or `HT-6184` to `15-PGDH` or `HPGD`. Two PubMed records exist for ofirnoflast overall (`PMID:40754685`, primary NEK7 paper; `PMID:42632547`, Alzheimer's innate immune memory review).
- **ChEMBL novelty:** Of 783 `IC50` records on `CHEMBL1293255` (534 unique molecules checked in the first 1,000 records), `CHEMBL5750400` is absent. Nearest structural similarity to known 15-PGDH inhibitors is **`max_tanimoto = 0.1574`**.
- **Aging relevance of 15-PGDH:** Upregulated in aged muscle, cartilage, and marrow; inhibition elevates endogenous PGE2 and promotes tissue regeneration (`PMID:26068857`), aged muscle mass/strength (`PMID:33303683`), neuromuscular junction regeneration (`PMID:37820010`), reduced cardiac fibrosis (`PMID:36475698`), hematopoietic regeneration (`PMID:40608981`), and articular cartilage regeneration in OA (`PMID:41308124`; reviewed `PMID:43176735`). Note that 15-PGDH also inactivates anti-inflammatory pro-resolving mediators (**lipoxin A4, resolvins E1/D1/D2**; `PMID:22844113`, `PMID:25586183`) — creating an intriguing *theoretical* dual anti-inflammatory/pro-regenerative hypothesis if NEK7/NLRP3 + 15-PGDH dual inhibition were ever experimentally confirmed.

### 3.2 Docking Pose vs. Co-Crystal Structure (`PDB:9PFM`)
Consensus score: **`-10.021 kcal/mol`** (`conf1 = -9.471`, `conf2 = -10.572`), 16 contacts, 5 polar interactions.

| Pocket Comparison (`4.5 Å` cutoff) | Residues |
| :--- | :--- |
| **`PDB:9PFM` `SWL_302_A`** (`1.88 Å`, Shaik & Brennan 2025) | `ALA140_A`, **`ASN95_A`**, **`GLN148_A`**, `GLY184_A`, **`ILE190_A`**, **`ILE194_A`**, **`LEU139_A`**, **`LEU191_A`**, `MET143_A`, **`MET213_A`**, `PHE185_A`, `PRO144_A`, `PRO183_A`, `SER138_A`, `SER193_A`, `SER248_A`, `THR246_A`, `TYR151_A`, `TYR217_A`, `VAL145_A` + `NAD_301_A` |
| **Ofirnoflast Docked Contacts** | **`ASN95_A`**, `GLN147_A`, **`GLN148_A`**, **`ILE190_A`**, **`ILE194_A`**, `ILE210_A`, **`LEU139_A`**, **`LEU191_A`**, **`MET213_A`**, `NAD301_A` |
| **Interpretation** | **7/9 protein contacts + `NAD301_A` match the orthosteric substrate pocket.** `GLN148` is catalytically required to position PGE2's 15-OH (`Q148A` abolishes activity; `PMID:16828555`). **Caveat:** no reported direct contact with catalytic triad `SER138_A`/`TYR151_A`/`LYS155_A` (UniProt `P15428`), and `PDB:9PFM` uses a compact `SWL` scaffold (`C19H23N5OS3`) vs. elongated type-2 diarylurea ofirnoflast (`MW 501.44`). |

### 3.3 Full Pharmacology: Primary Target (`NEK7`, `CHEMBL4849`) & 15-PGDH Benchmarks

| Compound / Assay | Target | Metric & Value | Notes / Source |
| :--- | :--- | :--- | :--- |
| **Ofirnoflast** (`[33P]-ATP` casein assay) | `NEK7` (`CHEMBL4849`, `Q8TDX7`) | `IC50 = 225.0 nM` (`pChEMBL 6.65`, `LE 0.25`, `LLE 1.27`) | **Binned patent midpoint** (`US-11161852-B1` / `CHEMBL5728784` / AID `1806034` & `US-11713321-B2` / AID `1919612`); 8 compounds share `225.0 nM` (`400 nM`×10, `1000 nM`×9, `>1500 nM`×17) |
| **Ofirnoflast** (THP-1, heme + LPS) | NLRP3 / IL-1β | `IC50 = 123 nM` (89.9% max at 1 µM) | Serum-free medium (`10.1182/blood-2025-1151`) |
| **Ofirnoflast** (THP-1-ASC-GFP) | ASC specks | Active at `200 nM` (dose-dependent) | `10.1182/blood-2023-182060` |
| **Ofirnoflast** (ex-vivo human whole blood) | LPS+ATP cytokines | **Active at `4.1 nM`** (TNF-α −38%, IL-6 −58%, IL-1β −44%, IL-18 −53%; `p<0.0001`) | Whole-blood assay accounts for PPB; implies high allosteric/kinetic potency (`10.1182/blood-2023-182231`) |
| **Ofirnoflast** (CRISPR NEK7 KO) | Myeloid leukemia | Activity abolished (`p<0.0001`) | Confirms NEK7 dependency (`10.1182/blood-2025-323`); also blocks myddosome NF-κB signaling (`10.1182/blood-2026-3847`) |
| **Ofirnoflast** | **15-PGDH (`CHEMBL1293255`)** | **Not measured** | Predicted `ΔG = -10.021 kcal/mol` (`Kd` ~17–112 nM ideal; ±2–3 kcal/mol docking error) |
| **SW033291** (`CHEMBL4072253`) | 15-PGDH (`CHEMBL1293255`) | `IC50 = 0.97–1.0 nM` (`pChEMBL ~9.0`) | Benchmark inhibitor; `MW 336.51`, `QED 0.70`, `Ro5 = 0`, sol. `3.6 µg/mL` (`CHEMBL4049436`, `PMID:26068857`) |
| **CHEMBL6151495 / CHEMBL6170291** | 15-PGDH (`CHEMBL1293255`) | `IC50 = 0.05–0.30 nM` (`pChEMBL 9.5–10.3`) | Next-gen fused bicyclic leads (`CHEMBL6115043`, `PMID:40104792`) |

---

## 4. Clinical Development, Human PK & Free-Concentration Exposure Math

### 4.1 Registered Clinical Trials (ClinicalTrials.gov, `n = 5`)

| NCT ID | Phase / Status | `N` | Indication & Regimen | Results Status |
| :--- | :--- | :--- | :--- | :--- |
| `NCT05447546` | Ph1 / COMPLETED (2023-07) | 64 | Healthy adults; **1, 2, 3, 4 mg PO QD** capsule (SAD Day 1; MAD Days 1–5, 8–12) | `hasResults: false`; no public PK values; reduced IL-1β/TNF-α/IL-6/IL-18 (`p<0.001`; `10.1182/blood-2025-323`) |
| `NCT06241742` | Ph2 / COMPLETED (2024-04) | 81 | Third molar extraction acute inflammation (CRP) & pain; single oral dose | `hasResults: false`; no public readout found |
| `NCT07052006` | Ph2a / COMPLETED (2026-01) | 37 | LR-MDS + anemia; **2 mg PO QD capsule (5d on / 2d off)** × 16–32 wk | Stage 1 (`n=18` eval.): **72% ≥16-wk HI-E**, 9/13 kept at 32 wk (`10.1182/blood-2025-5622`); updated 55.6% 8-wk TI, 63.3% HI-E (`10.1182/blood-2026-3834`) |
| `NCT07172867` | Ph2 / WITHDRAWN (2026-01) | 0 | Obese T2DM; **2 mg PO QD** + semaglutide 1 mg QW × 12 wk | Business decision + low enrollment (**not safety**) |
| `NCT07738510` | Ph2b / NOT YET RECRUITING | ~65–70 | RBC-TD LR-MDS; **1, 1.5, 2, 2.5, 3 mg PO QD tablet** (BOIN + dose opt., 24 wk + 24 wk ext.) | Starts 2026-11 (`10.1182/blood-2026-3847`) |

### 4.2 Quantitative Oral PK & Free-Concentration Scenarios (`MW = 501.44 Da`)
Public FDA/EMA labels do not exist. Human `%F`, gut/liver first-pass metabolism (CYP/UGT/SULT), `fu`, `Cmax`, `AUC`, `t1/2`, `CL/F`, and `Kpuu,brain` are **not publicly disclosed** (only qualitatively described as *"orally bioavailable"* with systemic exposures above NEK7 cellular thresholds in rodents; `PMID:40754685`). Using first-principles bounding (`Cmax,total ≈ Dose_nmol / (Vd/F)`; `Cmax,u = Cmax,total × fu`; `2 mg = 3,988.5 nmol`, `4 mg = 7,977.0 nmol`):

| PK Scenario *(illustrative bounds — human PK undisclosed)* | Dose (PO) | Est. `Cmax,total` | Est. `Cmax,u` | `Cmax,u / IC50` (if `IC50=100 nM`) | `Cmax,u / IC50` (if `Kd=44 nM`*) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| High Vd/F (`500 L`), very high PPB (`fu=0.005`) | 2 mg / 4 mg | 8 / 16 nM | **0.04 / 0.08 nM** | 0.0004 / 0.0008× | 0.0009 / 0.0018× |
| Lipophilic diarylurea (`Vd/F=200 L`, `fu=0.01`) | 2 mg / 4 mg | 20 / 40 nM | **0.20 / 0.40 nM** | 0.002 / 0.004× | 0.005 / 0.009× |
| Moderate diarylurea (`Vd/F=100 L`, `fu=0.02`) | 2 mg / 4 mg | 40 / 80 nM | **0.80 / 1.60 nM** | 0.008 / 0.016× | 0.018 / 0.036× |
| Optimistic (`Vd/F=35 L`, `fu=0.05`) | 2 mg / 4 mg | 114 / 228 nM | **5.70 / 11.4 nM** | 0.057 / 0.114× | 0.13 / 0.26× |
| Theoretical upper bound (`Vd/F=20 L`, `fu=0.10`) | 2 mg / 4 mg | 199 / 399 nM | **19.9 / 39.9 nM** | 0.20 / 0.40× | 0.45 / 0.91× |

*\*Ideal `ΔG = RT ln(Kd)` at 298 K converts `-10.021 kcal/mol` to `~44 nM` (range `17–112 nM`), ignoring `±2–3 kcal/mol` docking error.*

**Key Pharmacologic Insight:** At Halia's clinical doses (`1–4 mg/day`), realistic unbound plasma `Cmax,u` (`~0.2–5.7 nM`) is sufficient for **allosteric NEK7/NLRP3 modulation** (whole-blood PD at `4.1 nM`; `10.1182/blood-2023-182231`), **but falls ~8× to >5,000× short** of inhibiting 15-PGDH unless true `IC50` is **<1–5 nM** (or slow-off-rate covalent/tight-binding occurs). Escalating oral dose `10–250×` (`20–500 mg/day`) to reach 15-PGDH `IC50 ≥ 100 nM` would exit the tested human safety envelope and risk off-target kinase/mitotic inhibition.

---

## 5. Comprehensive PK, Safety & Regimen Matrix

| Domain | Status / Evidence | Risk Level & Regimen Impact |
| :--- | :--- | :--- |
| **Phase 2a Clinical Safety** (`NCT07052006`, `n=23`, 2 mg 5d/2d, ≤32 wk) | 6/23 (26%) had 18 TRAEs; **0 SAEs**, **0 myelosuppression**, 0 discontinuations/dose reductions. TRAEs ≥2 pts: constipation (`n=2`), leukocytosis (`n=2`), hyperkalemia (`n=2`). All resolved (`10.1182/blood-2025-5622`). | **LOW (short-term)** — no rejection trigger |
| **Phase 1 Safety / ECG** (`NCT05447546`, `n=64`, 1–4 mg) | Tolerability claimed; ECG/labs measured, **no numerical QTc or lab data published**. | **UNKNOWN** — data gap |
| **hERG / QTc · DILI · CYP / DDI** | No public hERG `IC50`, Ames/genotox, hepatotoxicity, or CYP3A4/2D6/2C9 inhibition/induction data. No ChEMBL/FDA drug warnings. | **UNKNOWN** — blocks chronic daily use |
| **NEK7 On-Target Biology** (`Q8TDX7`) | Essential for centrosome microtubule nucleation, mitotic spindle, cytokinesis (`PMID:19941817`, `PMID:26522158`). Authors report sparing of mitotic functions (`10.1182/blood-2025-323`), but >32-wk human data lacking. | **MODERATE (theoretical)** — favors pulsing |
| **15-PGDH On-Target Liability** (`P15428`) | `HPGD` is a **TGF-β–induced GI tumor suppressor**; loss promotes colorectal/gastric/liver carcinogenesis via sustained PGE2 (`PMID:15574495`, `PMID:25503930`, `PMID:32814764`). Also modulates ox-mtDNA/NLRP3 cross-talk & immune balance (`10.1182/blood-2026-3834`: NLR 3.4→1.9, ALC 0.8→1.4×10⁹/L). | **MODERATE–HIGH for chronic daily** — **favors `INTERMITTENT_PULSE_ONLY`** |
| **Oral PK / First-Pass / BBB** | Orally active capsule/tablet; `%F`, UGT/SULT/CYP clearance, `fu`, `t1/2`, and CNS/BBB `Kpuu` undisclosed (`TPSA 124 Å²` suggests limited passive CNS uptake, though reviewed for AD microglial priming `PMID:42632547`). | **UNKNOWN** — disclosure required |
| **Label / Cytotoxicity / Repro / Onc** | Pre-approval Phase 2; no black-box warning; **no chronic tox, reproductive, or carcinogenicity data disclosed**. | **UNKNOWN** |

**Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** *(conditional)* — mirrors both Halia's clinical `5 days on / 2 days off` schedule (`NCT07052006`) and the regenerative biology of 15-PGDH inhibition (intermittent PGE2 pulses avoid chronic pro-tumorigenic tone). **Not** eligible as `CHRONIC_DAILY_CANDIDATE`.

---

## 6. Intellectual Property, CAS & Commercial Availability

- **CAS / Identifiers Confirmed:** `2731294-23-6` (FDA UNII `54PY2PBN7S`; PubChem CID `162365111`; `NCIt:C206955`).
- **Patent Estate (FTO Barrier):** **19** PubChem-linked patent records, including Halia Therapeutics' **`US-11161852-B1`** (Compound 10), **`US-11713321-B2`**, **`US-12091413-B2`**, **`WO-2021242505-A1`** (Example 10), **`WO-2024249257-A1`**, and **`EP-4146348-B1`**. Strictly proprietary; no repurposing FTO without licensing.
- **OTC / Generic / Research Access:** **NOT approved, NOT OTC, NOT a cheap generic.** Available **solely as a research chemical** across 28 PubChem SIDs: verified depositors include **Selleck Chemicals (`E6565`)**, **Excenen Pharmatech (`EX-A10121`)**, and **MolPort (`Molport-052-044-116`)**, plus catalog cross-references `HY-159520`, `T201705`, `A55079`, and `H84339`.

---

## 7. Prioritized Next Validation Steps

1. **Biochemical 15-PGDH enzymatic assay** (recombinant human `P15428` + NAD+, PGE2/fluorometric readout; include `SW033291` positive control, full 10-point curve `0.1 nM–30 µM` to measure true `IC50`/`Ki`, reversibility, and `NAD+`-competition; kill criterion: `IC50 > 1 µM`).
2. **All-atom MD simulation** (`≥100 ns` in `PDB:9PFM` with `NAD301_A`) to test stability of `GLN148_A` / `ASN95_A` contacts vs. solvent displacement of the `CF3`-cyclopropyl isoxazole tail, plus parallel **kinome selectivity panel** (assessing pyrrolopyrimidine hinge liabilities).
3. **Human PK & safety data audit** (monitor `NCT05447546`/`NCT07738510` publications for `Cmax`, `fu`, `t1/2`, `%F`, `QTc`, and `ALT/AST`; obtain `PPB`/`CYP`/`hERG`/microsomal `CLint` experimentally if biochemical 15-PGDH `IC50 < 100 nM`).
4. **Dual-mechanism translational check:** If potent (`<50 nM`), evaluate aged skeletal muscle/chondrocyte PGE2 + IL-1β/ASC speck dual readouts under **intermittent pulse dosing** alongside colon epithelial proliferation risk controls.