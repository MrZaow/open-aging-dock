# Tier 1 Primary Audit: CLODOXOPONE (`CHEMBL1188181`) vs 15-PGDH (`CHEMBL1293255`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(strictly conditional / gated behind preclinical triage — **NOT** cleared as a `CHRONIC_DAILY_CANDIDATE` and **NOT** approved for human use; high risk of escalating to `REJECTED_CLINICAL_SAFETY` upon experimental profiling)*
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, `UniProt:P15428`, `CHEMBL1293255`, 266 aa)
- **Candidate:** **Clodoxopone** (code name **`LR 19731`** / `LR-19,731`; `INN`: Clodoxopone; free base `CHEMBL1188181` / `CID:51445`; HCl salt `CHEMBL535583` / `CID:45262961`; di-HCl `CID:51444`; `CAS:71923-34-7`; `UNII:F94O7Q5JLM`; `DrugBank:DB20672`; `DTXSID40222209`; `Wikidata:Q27277835`)
- **Bottom Line:** Clodoxopone is a genuinely **novel scaffold** against 15-PGDH (`max_tanimoto = 0.194`; zero published target hits), and its ChEMBL `max_phase = 2.0` flag reflects a **discontinued 1980s hypolipidemic agent** rather than a modern marketed drug. Crucially, the automated pre-fetch missed **16 in vivo ChEMBL records stored under the HCl salt (`CHEMBL535583`)** from Cascio et al. 1985 (`PMID:4009605`, `CHEMBL1123019`), which uncover two non-trivial liabilities alongside potent rat lipid-lowering: (1) **mouse oral locomotor depression (`ED50 = 31.0 mg/kg`, 2.74× rat hypocholesterolemic `ED50`)**, and (2) **dose-dependent rat liver weight increase (`+13%` at 30 mg/kg; `+28%` at 100 mg/kg)**. Combined with **zero published human PK/clinical outcomes**, **zero biochemical 15-PGDH binding data**, a **potentially labile 1,3-dioxol-2-one (cyclic vinylene carbonate) ring**, and a **promiscuous `N-phenylpiperazine` pharmacophore**, clinical translation cannot be endorsed without first-pass biochemical, hydrolytic stability, hERG, and receptor-panel testing.

---

## 1. Chemical Identity, Physicochemistry & Access
- **IUPAC Name:** 4-(4-chlorophenyl)-5-[2-(4-phenylpiperazin-1-yl)ethyl]-1,3-dioxol-2-one
- **Canonical SMILES:** `O=c1oc(CCN2CCN(c3ccccc3)CC2)c(-c2ccc(Cl)cc2)o1`
- **InChIKey:** `QPIRWBYRKYGHDQ-UHFFFAOYSA-N`
- **Formula / MW:** `C21H21ClN2O3` — **384.86 g/mol** (free base); **421.3 g/mol** (mono-HCl, `CID:45262961`); **457.8 g/mol** (di-HCl, `CID:51444`).
- **Descriptors:** `XLogP = 4.5` (PubChem) / `ALogP = 3.92` (ChEMBL); `TPSA = 42 Å²` (PubChem) / `49.83 Å²` (ChEMBL); `HBD = 0`; `HBA = 5`; `RotB = 5`; `HeavyAtoms = 27`; `AromaticRings = 3`; `QED = 0.667` (`0.67`); `Ro5 violations = 0`; `np_likeness_score = -0.95`.
- **Lipophilicity / CNS Flag:** High lipophilicity (`ALogP 3.92` / `XLogP 4.5`), low `TPSA` (`42–50 Å²`), `HBD = 0`, and a basic tertiary piperazine nitrogen strongly predict **high blood-brain barrier (BBB) penetration** and high plasma protein binding (`PPB ~95–99%`).
- **Regulatory, Commercial & Patent Access:**
  - **Approval / OTC Status:** **NOT FDA/EMA-approved, NOT an OTC supplement, NOT a cheap generic.** `openFDA` returns `HTTP 404` (no US labels). ChEMBL flags: `first_approval: null`, `withdrawn_flag: false`, `black_box_warning: 0`, `oral/parenteral/topical: false` (incomplete legacy curation; rat studies were oral). Note: NCATS GSRS lists `UNII:F94O7Q5JLM` with `status: "approved"` (database substance-record curation, *not* marketing approval).
  - **Commercial Research Availability:** Listed by **22 PubChem Chemical Vendors** (20 distinct suppliers including Biosynth, LGC Standards, TargetMol, InvivoChem, CymitQuimica, Alfa Chemistry, BOC Sciences, Mcule, Biorbyt, Clinivex, CATO Research Chemicals), confirming accessible synthesis/research-tool sourcing under `CAS:71923-34-7`.
  - **ClinicalTrials.gov:** `0` registered trials for `clodoxopone`, `LR 19731`, `LR19731`, or `F94O7Q5JLM`. (For context, `12` trials match `"15-PGDH"`/`HPGD`, including biomarker/indirect studies with vitamin D3 `NCT01465113`, celecoxib+vitamin D `NCT01425476`/`NCT01769625`, fish oil `NCT01661764`, and pioglitazone `NCT00923949`, with no direct small-molecule 15-PGDH inhibitor trials indexed.)
  - **Patent Cross-References:** PubChem `CID:51445` links `45` patent identifiers, including early historical filings (`US-4235904-A`, `DE-2908148-A1`, `CA-1158242-A`, likely expired composition-of-matter) and newer co-occurrence documents (`WO-2006014484-A2`, `EP-4244341-A2`, `US-20250161243-A1`; individual patent claim texts were inaccessible due to Google Patents `HTTP 503`, so FTO claim scope requires separate audit before synthesis/IP filing).

---

## 2. Target Biology, Literature Novelty & Structural Assessment

### 2.1 PubMed / EuropePMC / ChEMBL Novelty
- **Direct 15-PGDH Literature:** `0` PubMed hits, `0` EuropePMC hits, and `0` ChEMBL records linking clodoxopone, `LR 19731`, `71923-34-7`, or any close 1,3-dioxol-2-one phenylpiperazine analog to `15-PGDH`/`HPGD` (`CHEMBL1293255` contains `26,086` activity records total; `0` approved-drug mechanism records).
- **Primary Clodoxopone Publications (only 2 PubMed records exist across all fields):**
  1. Fregnan GB, Frigerio L, Porta R (*Pharmacology* 1981; `PMID:7255538`, `DOI:10.1159/000137506`): Characterized `LR 19731` as a potent hypolipemic in rats (5 oral doses over 4 days: MED `3 mg/kg`, `ED50 = 11.3 mg/kg`, near-complete cholesterol suppression at `100 mg/kg`), thyroid-independent, no desmosterol accumulation, >10× more potent than clofibrate. Reported minimal CNS/CV/anti-inflammatory effects up to `~100 mg/kg` (note discrepancy with 1985 mouse data below).
  2. Cascio G, Manghisi E, Porta R, Fregnan G (*J. Med. Chem.* 1985, 28(6):815–818; `PMID:4009605`, `DOI:10.1021/jm00383a021`, `CHEMBL1123019`): Synthesized `22` compounds (`104` ChEMBL activity records) and stated compound 8 (`LR-19,731`) "has been selected for clinical trials." Notably, the **same authors** later pivoted `5-piperazinylalkyl-2(3H)-oxazolone` analogs into **neuroleptic agents** (`PMID:2571727`, *J. Med. Chem.* 1989).

### 2.2 Benchmark 15-PGDH Inhibitors & Aging Relevance
15-PGDH inhibition elevates endogenous `PGE2` and rejuvenates aged skeletal muscle (`PMID:33303683`, *Science* 2021, `DOI:10.1126/science.abc8059`), promotes articular cartilage regeneration in osteoarthritis (`PMID:41308124`, *Science* 2026, `DOI:10.1126/science.adx6649`), ameliorates age-related heart failure (`PMID:39952309`), blocks BBB deterioration in AD/TBI (`PMID:40397680`), and protects dopaminergic neurons in Parkinson's disease (`PMID:42398271`). Topical nanomicellar `SW033291` (`SW@NM`) also rescues ischemic optic neuropathy (`PMID:42748895`).

| Reference Inhibitor / Structure | ChEMBL / PDB | Experimental Potency (`CHEMBL1293255`) | Citation |
| :--- | :--- | :--- | :--- |
| **`SW033291`** | `CHEMBL4061483` | `Ki = 0.1 nM` (`CHEMBL4049436`/`5214995`); `IC50 = 0.76–2.53 nM` (1 outlier `56.6 nM` in `CHEMBL5726509`) | `PMID:26068857`, `PMID:34641449` |
| **Patent Lead `CHEMBL6170291`** | `CHEMBL6170291` | `IC50 = 0.22 nM` (recombinant); `0.05 nM` (A549 PGE2 HTRF) | `CHEMBL6115043` |
| **Patent Lead `CHEMBL4072253`** | `CHEMBL4072253` | `IC50 = 0.97 nM` (recombinant / `[³H]-PGE2`) | `CHEMBL5726493`/`5727011` |
| **`SW209415` (`SWL`) / `RLD`** | `PDB:8CVN` (2.4 Å) / `8CWL` (2.9 Å) | Cryo-EM induced-fit lid closure (`Phe185`, `Tyr217`) | `PMID:36774348` |
| **`A1CH2` (SBDD series)** | `PDB:9PFL` (1.65 Å) / `9PFM` (1.88 Å) | High-resolution X-ray cocrystals w/ `NAD+` | `PMID:40864846` |
| **Apo / `NAD+` Template** | `PDB:2GDZ` (1.65 Å) | Reference SDR catalytic pocket | `PMID:21072165` |

### 2.3 Structural Binding-Mode Skepticism
- **Docking Output:** `consensus_kcal = -9.927` (`conf1 = -10.327`, `conf2 = -9.526`); `18` contacts, only **`1` polar contact**; interacting residues: `LEU139`, `ALA140`, `MET143`, `GLN148`, `GLY184`, `ILE190`, `LEU191`, `ILE194`, `MET213`, `NAD302`.
- **Structural Reality Check:** While `GLN148` is a validated catalytic-substrate anchoring residue (`UniProt:P15428`, `PMID:16828555`), modern SDR/15-PGDH inhibitors (`SW033291`, `SW209415`, `RLD`, `A1CH2`) rely on **high-precision polar networks** near the catalytic triad (`Ser138`, `Tyr151`, `Lys155`) plus **hinge-capturing induced-fit lid closure via `Phe185` and `Tyr217`** (`PMID:36774348`). Clodoxopone has **`HBD = 0`**, only **1 polar contact**, and high hydrophobic surface area (`3` aromatic rings, `XLogP = 4.5`) — classic **hydrophobic docking-score inflation**.
- **Theoretical `ΔG → Kd` Conversion (uncalibrated):** `consensus -9.927 kcal/mol` corresponds to `Kd ≈ 52.9 nM` at 298.15 K (`conf1: 26.9 nM`; `conf2: 104.1 nM`) and **`101.2 nM` at 310.15 K**. Empirical binding routinely deviates by 1–3 orders of magnitude (weak µM or inactive).

---

## 3. Pharmacology, Close-Analog SAR & Off-Target Liability

### 3.1 Intact Series In Vivo SAR (`CHEMBL1123019`, `PMID:4009605`)
All 104 ChEMBL records for this series are **in vivo rodent endpoints** — **zero molecular target mechanism (`PPARα`, `HMGCR`, `ACAT`, `15-PGDH`, etc.) is established** for the hypolipidemic action.

| ChEMBL Salt ID (Parent / Name) | Key Modification vs Clodoxopone | Rat PO Chol `ED50` (mg/kg) | Mouse PO Locomotor `ED50` (mg/kg) | Mouse IP `LD50` (mg/kg) |
| :--- | :--- | :---: | :---: | :---: |
| **`CHEMBL535583`** (**Clodoxopone HCl**, `LR 19731`) | 4-Cl / H (`-`) | **11.3** | **31.0** | **865.0** |
| `CHEMBL536707` (`CHEMBL1188530`, **Fludoxopone**, `CAS:71923-29-0`, `max_phase 2.0`) | 4-F / H | 18.6 | 100.0 | 936.0 |
| `CHEMBL557163` (`CHEMBL1196478`) | 4-Cl / 4'-Cl | 8.0 | *(max 40 mg/kg; ND/0)* | >1,000 |
| `CHEMBL537392` (`CHEMBL1188784`) | 4-F / 3',5'-diCl | 5.0 | **16.0** | >1,000 |
| `CHEMBL556381` (`CHEMBL1196289`) | 4-SMe / H | 15.0 | 200.0 | >1,000 |
| `CHEMBL558173` (`CHEMBL1196768`) | 4-OMe / H | 25.0 | 75.0 | >1,000 |
| `CHEMBL539322` (`CHEMBL1189723`) | H / H | 50.0 | 50.0 | 500.0 |

*Dose-response for Clodoxopone HCl (`CHEMBL535583`) in rats:* **Total cholesterol:** `-16%` (3 mg/kg), `-48%` (10 mg/kg), `-72%` (30 mg/kg), `-100%` (100 mg/kg). **Triglycerides:** `-15%` (10 mg/kg), `-22%` (30 mg/kg), `-63%` (100 mg/kg). **Phospholipids:** `-14%` (10 mg/kg), `-58%` (30 mg/kg), `-83%` (100 mg/kg). **Liver weight:** **`+3%` (10 mg/kg), `+13%` (30 mg/kg), `+28%` (100 mg/kg)**.

### 3.2 `N-Phenylpiperazine` Fragment Off-Target Profile (`CHEMBL9434`, 22 records)
Clodoxopone incorporates an unsubstituted **`N-phenylpiperazine`** motif, a classic privileged CNS/monoaminergic pharmacophore (consistent with mouse sedation at `31 mg/kg PO` and Cascio et al.'s 1989 neuroleptic series, `PMID:2571727`). Known affinities for the *fragment alone* (intact-molecule binding unmeasured, requires profiling):
- **`5-HT1B`** (rat, `CHEMBL3459`): `Ki = 63.3 nM`
- **`5-HT1` / `5-HT1A`** (rat, `CHEMBL2095159`/`273`): `Ki = 135–1,514 nM`
- **`5-HT2`** (rat, `CHEMBL2093870`): `Ki = 668–2,100 nM`
- **`α1-Adrenergic`** (rat, `CHEMBL1907610`): `Ki = 794 nM` *(orthostatic hypotension liability)*
- **`β1-Adrenergic`** (human, `CHEMBL213`): `Ki = 1,349 nM` (`IC50 = 19 µM`)
- **`5-HT3`** (human, `CHEMBL2094132`): `Ki = 3,000 nM`
- **`D2` dopamine** (rat, `CHEMBL339`): `Ki = 6,800 nM` (`>1,000 nM` in earlier assay)
- **`Sigma-1`** (human, `CHEMBL287`): `Ki = 11,440 nM`

---

## 4. Quantitative PK, Delivery & Free-Concentration Analysis

### 4.1 Oral Absorption, First-Pass & `1,3-Dioxol-2-one` Stability Risk
- **Human PK Status:** **COMPLETELY ABSENT.** Zero published human `%F`, `Cmax`, `AUC`, `t1/2`, `CL`, `Vd`, `fu`, CYP/UGT pathways, or metabolite IDs exist. Rat oral efficacy (`ED50 = 11.3 mg/kg` = `29.4 µmol/kg` free base / `26.8 µmol/kg` mono-HCl; FDA allometric HED `÷ 6.2 ≈ 1.82 mg/kg ≈ 109 mg` in a 60 kg adult) demonstrates *some* oral bioavailability in rodents (either as intact parent **or** an active ring-opened metabolite!).
- **CRITICAL Chemical-Metabolic Alert — `1,3-Dioxol-2-one` (Cyclic Vinylene Carbonate) Ring:** Unlike inert heterocycles, the 2-oxo-1,3-dioxole ring is structurally related to the **medoxomil** prodrug promoiety (e.g., olmesartan/azilsartan medoxomil), which undergoes **rapid GI/hepatic/cytosolic enzymatic hydrolysis** primarily via **CMBL** (carboxymethylenebutenolidase) and other hydrolases (`PMID:23946449`, `DOI:10.1124/dmd.113.053595`; `PMID:41012545`; `PMID:42342236`). While clodoxopone's 4-aryl-5-alkyl *core* cyclic vinylene carbonate is electronically distinct from a 5-methyl-4-ylmethyl *ester*, hydrolytic/esterase ring-opening to CO₂ + an α-hydroxyketone (acyloin: `O=C(CCN1CCN(c2ccccc2)CC1)C(O)c1ccc(Cl)cc1`) is **plausible and uncharacterized**. If rapid first-pass ring-opening occurs, systemic exposure to the docked intact parent could be **<1–5%**, demanding prodrug/formulation protection (e.g., lipid-coated systems as in `PMID:41138888`) or bioisosteric replacement (e.g., oxazolone/thiazole/isoxazole) — and raising the question of whether the acyloin itself drives lipid lowering.
- **Note on CYP/UGT:** Unmeasured; tertiary arylpiperazines frequently undergo CYP3A4/CYP2D6 *N*-dealkylation and aromatic *para*-hydroxylation, creating DDI risk and potential `1-phenylpiperazine` liberation.

### 4.2 Hypothetical Unbound `Cmax,u` vs Target Potency (`MW = 384.86 g/mol`)
Because human `Cmax` and `fu` are unpublished, the table below bounds **hypothetical steady/peak concentrations** assuming typical lipophilic-amine PPB (`fu = 0.01–0.05`, consistent with `XLogP = 4.5` / `ALogP = 3.92`):

| Hypothetical Exposure Scenario | `Cmax,total` (ng/mL) | `Cmax,total` (nM) | `Cmax,u` at `fu=0.01` (nM) | `Cmax,u` at `fu=0.05` (nM) | Covers `Kd=101 nM` (dock, 310 K)? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Low oral exposure | 10 | 26.0 | 0.26 | 1.30 | **No** (0.3–1.3% occ.) |
| Moderate oral exposure | 100 | 259.8 | 2.60 | 12.99 | **No** (2.5–11% occ.) |
| Rat-like high exposure (`~11.3 mg/kg` PO est.) | 300 | 779.5 | 7.80 | 38.98 | **No** (7–28% occ.) |
| Very high oral exposure | 1,000 | 2,598.3 | 25.98 | 129.92 | Borderline only if `fu ≥ 0.05` |

*Exact Requirement:* Achieving **50% occupancy** at a physiological docking-equivalent `Kd = 101.2 nM` requires **`Cmax,u = 101 nM`**, i.e., **`Cmax,total ≈ 779 ng/mL` (`fu = 0.05`) to `3,895 ng/mL` (`fu = 0.01`)**. If actual 15-PGDH `IC50` is a typical unoptimized screening hit (`1 µM`), required `Cmax,total` jumps to **`7.7–38.5 µg/mL`** — practically unattainable without CNS sedation or hepatotoxicity.

---

## 5. Structured PK & Clinical Safety Matrix

| Dimension | Finding / Quantitative Data | Evidence / Source | Risk Tier |
| :--- | :--- | :--- | :---: |
| **15-PGDH Direct Potency** | **Not measured** (`0` records; docking `-9.927 kcal/mol` → est. `52.9–101.2 nM`) | `CHEMBL1293255` | **High (Gap)** |
| **Human Oral PK (`%F`, `Cmax`, `t1/2`, `fu`)** | **Not published**; discontinued post-1985 Phase 2 tag; no `openFDA` / CT.gov entries | `CHEMBL1188181`, CT.gov | **High (Gap)** |
| **Metabolic Ring Stability** | `1,3-dioxol-2-one` cyclic vinylene carbonate; medoxomil analogy suggests CMBL/esterase risk | `PMID:23946449`, `41012545` | **High** |
| **Acute Rodent Lethality** | Mouse IP `LD50 = 865.0 mg/kg` (`76.5×` rat oral chol `ED50 = 11.3 mg/kg`) | `CHEMBL535583`, `PMID:4009605` | Low–Moderate |
| **CNS / Locomotor Toxicity** | Mouse PO locomotor `ED50 = 31.0 mg/kg` (**only `2.74×` rat chol `ED50`**); BBB-penetrant (`TPSA 42–50`, `HBD 0`) | `CHEMBL535583`, `PMID:4009605` | **High** |
| **Hepatomegaly / DILI Risk** | Rat liver weight **`+3%` (10 mg/kg), `+13%` (30 mg/kg), `+28%` (100 mg/kg)**; no ALT/AST/histology | `CHEMBL535583`, `PMID:7255538` | **Moderate–High** |
| **hERG / QT / Cardiotoxicity** | **Not measured**; lipophilic basic `N-phenylpiperazine` (`XLogP 4.5`) = **hERG liability alert** | Structural class | **High (Gap)** |
| **Monoamine Off-Targets** | Fragment `CHEMBL9434`: `5-HT1B Ki 63 nM`, `5-HT1A 149 nM`, `5-HT2 668 nM`, `α1 794 nM` | `CHEMBL9434` | **Moderate–High** |
| **CYP / DDI / Mutagenicity** | **Not measured**; potential CYP2D6/3A4 inhibition & *N*-dealkylation to `1-phenylpiperazine` | Structural class | **Moderate (Gap)** |
| **On-Target Oncology Risk (`HPGD`)** | `15-PGDH` is a validated **tumor suppressor** (colon, lung, breast, bladder); `HPGD` LOF causes PHO + giant tumors | `PMID:28239316`, `31063976` | **High (Class)** |
| **Black-Box / Withdrawn** | None recorded (`withdrawn_flag: false`, `black_box_warning: 0`), *because never approved* | `CHEMBL1188181` | Unknown |

---

## 6. Regimen Rationale & Go/No-Go Experimental Gate
- **Why NOT `CHRONIC_DAILY_CANDIDATE`:** Uncharacterized discontinued drug, zero human PK/safety, dose-dependent rat hepatomegaly (`+13–28%` at 2.7–8.8× ED50), mouse CNS depression (`2.74×` margin), likely high BBB exposure, unmeasured hERG, and **on-target `15-PGDH` tumor-suppressor suppression** during sustained systemic PGE2 elevation.
- **Why `INTERMITTENT_PULSE_ONLY` (conditional) instead of immediate `REJECTED_CLINICAL_SAFETY`:** No confirmed human toxicity, black-box warning, cytotoxicity, DILI necrosis, or hERG IC50 exists, and acute mouse IP `LD50` (`865 mg/kg`) is benign — therefore **`UNCERTAIN_NEEDS_DATA`** is the scientifically calibrated verdict, with intermittent/pulsed or *localized* tissue delivery (e.g., intra-articular/topical analog, mirroring `PMID:41308124`/`42748895`) as the only theoretically acceptable future clinical paradigm *if* target potency validates.
- **Decisive Go/No-Go Triage Cascade (estimated lab spend: minimal, using `CAS:71923-34-7`):**
  1. **Recombinant human 15-PGDH (`P15428`) `IC50` ± `NAD+`** vs `SW033291` positive control *(kill if `IC50 > 500 nM`)* + confirm **acyloin hydrolysis product** activity separately.
  2. **Chemical/Metabolic Stability:** SGF/SIF pH 1.2/6.8, human/rat plasma, and liver S9/hepatocytes (`t1/2` of intact 1,3-dioxol-2-one ring; screen for `1-phenylpiperazine` release).
  3. **Safety Pharmacology:** Patch-clamp **hERG `IC50`**, Eurofins mini-panel (`5-HT1A/1B/2A/2B`, `D2`, `α1A`, `PPARα`), `CYP2D6/3A4`, Ames/MNT, and `HepG2`/primary hepatocyte viability (`IC50`).