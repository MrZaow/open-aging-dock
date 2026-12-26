<!-- task_key=deep_red_team:15pgdh_CHEMBL114823:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL114823` (Round 2)

- **Candidate:** `CHEMBL114823` — 5-[4-(4-benzylpiperidin-1-yl)but-1-yn-1-yl]indolin-2-one (`InChIKey: CZEXVXQIAFWROO-UHFFFAOYSA-N`)
- **SMILES:** `O=C1Cc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1` (`C24H26N2O`, MW `358.49`, ALogP `3.88`, TPSA `32.34 Å²`, HBD `1`, HBA `2`, RTB `4`, Ro5 violations `0`, QED `0.8415`)
- **Target:** Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)
- **Prior Status:** `PROMISING_NOVEL` (docking consensus `-11.168 kcal/mol`, `STABLE_BINDER`, `md_rmsd_mean_A = 1.574 Å`, `md_interaction_kcal = -51.17 kcal/mol`, `max_tanimoto = 0.1974` to known 15-PGDH inhibitors)
- **Verdict:** **`DOWNGRADE_RISK`** *(Downgraded from `PROMISING_NOVEL` to high-risk repurposing hit requiring immediate biochemical validation and de-risking before any chemical optimization; no active CoM patent block, so not `PATENT_BLOCK`.)*

---

## Executive Summary

`CHEMBL114823` is **not an uncharacterized catalog scaffold**—it is a publicly disclosed **CoCensys / Parke-Davis / Warner-Lambert (later Pfizer) GluN2B-selective NMDA receptor antagonist** from *J. Med. Chem.* **2000** (`PMID:10978188`, `DOI:10.1021/jm000023o`, `CHEMBL1133639`) with verified functional **`IC50 = 320 nM`** (`pChEMBL = 6.50`) at cloned NR1A/2B receptors. It has **zero experimental activity data** against `15-PGDH` (`CHEMBL1293255`, 0/786 ChEMBL records). Four converging liabilities force downgrade:
1. **No CoM exclusivity & active MoU patent thicket:** Public-domain disclosure (2000) bars a strong composition-of-matter (CoM) claim on `CHEMBL114823`, while academic/Epirium method-of-use (MoU) patents on 15-PGDH inhibition for sarcopenia/aging extend to **2033–2040** (`US9790233B2`, `WO2020252146A1`).
2. **Severe CNS & class off-target risk:** Sub-micromolar NMDA NR1A/2B antagonism combined with textbook BBB-penetrant CNS properties (`TPSA 32.34 Å²`, `ALogP 3.88`), plus unmeasured `4-benzylpiperidine` liabilities (**hERG**, **σ1**, **α1-adrenergic**, **D2**, **AChE**).
3. **Metabolic / DILI alert:** Dundee structural alert `alert_id: 160` (`C#C` triple bond) predicts **CYP3A4/5 mechanism-based inactivation (MBI)** via oxirene/ketene reactive metabolites.
4. **Incomplete catalytic-pocket engagement & chronic oncogenic risk:** Docked contacts omit catalytic triad **`TYR151`**, **`SER138`**, and **`LYS155`** (`P15428`), and chronic systemic `PGE2` elevation conflicts with 15-PGDH's tumor-suppressor role in colorectal mucosa.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

- **Exact Molecule / Series Prior Art (No Active CoM Block):** `CHEMBL114823` was published in September 2000 (`PMID:10978188`) as part of a `1-(heteroarylalkynyl)-4-benzylpiperidine` NMDA series (follow-up to `1-(arylalkynyl)-4-benzylpiperidines`, `PMID:10395488`, 1999). Contemporaneous CoCensys/Warner-Lambert piperidine-NMDA patents—**`US6124317A`** (priority Dec 22, 1995; filed Dec 20, 1996; *Expired*), **`WO1997023215`** (*Expired/Inactive*), and **`US6218404B1`** (granted Apr 2001; *Expired*)—have passed their 20-year statutory terms. Newer NR2B filings (e.g., Richter Gedeon **`WO2003010159A1`**) cover distinct amide scaffolds. **Implication:** Third parties cannot block practice of `CHEMBL114823` via expired CoM patents, **but OpenAgingLab likewise cannot obtain a novel CoM patent on `CHEMBL114823`**, destroying commercial investability without scaffold redesign.
- **Target / Indication MoU Patent Landscape (Moderate–High Licensing Burden):** Active claims cover **15-PGDH inhibition for aging/sarcopenia/tissue regeneration**:
  - **Case Western / Univ. of Kentucky:** **`WO2013158649A1` / `US9790233B2`** (issued Sep 12, 2017; earliest priority 2013; nominal expiry ~2033–2034) covering 15-PGDH inhibitor compositions (e.g., `SW033291`) and regenerative methods.
  - **Stanford Univ. (exclusively licensed to Epirium Bio):** **`WO2020252146A1`** (`PCT/US2020/037207`, priority Jun 11, 2019; filed Jun 11, 2020; nominal expiry **Jun 11, 2040**, though select national entries such as GB show withdrawn/ceased status) covering *methods of rejuvenating aged tissue by inhibiting 15-PGDH*.
  - **Epirium Bio & Competitors:** **`WO2020160151A1`**, **`WO2021151014A1`**, **`WO2025042785A1`**, **`WO2026112184A1`** (next-gen chemotypes, dosing regimens, formulations, CNS applications for oral **`MF-300`**, Phase 1 `NCT07613684` completed, Phase 2b sarcopenia `NCT07921420` starting Jan 2027), plus recent 5,6-/6,6-fused bicyclic claims (`CHEMBL6115043`, `PMID:40104792`, 2025).
  - **FTO Conclusion:** Practice of `CHEMBL114823` is **not `PATENT_BLOCK`ed on CoM**, but clinical commercialization for sarcopenia/aging faces active **method-of-use** claims requiring formal counsel clearance (national-phase claim mapping) and likely licensing; redesign into a distinct non-alkynyl, non-benzylpiperidine chemotype is essential to secure proprietary CoM.

---

## 2. Structural & Mechanistic Audit (`15-PGDH`, `P15428`)

- **Missing Catalytic Core Contacts:** UniProt `P15428` defines the SDR catalytic active site as proton-acceptor **`TYR151`** (mutagenesis → loss of activity), substrate/cofactor anchor **`SER138`**, **`GLN148`** (mutagenesis → reduced NAD⁺/PGE2 affinity), and **`LYS155`** (loss of activity), plus cofactor-binding loops (`12–20`, `36–37`, `63–65`, `91`, `186–188`). `CHEMBL114823`'s reported 10-residue footprint (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`) engages **`GLN148`** and **`NAD302`**, and sits adjacent to `GLY186–THR188` (`GLY184/PHE185`), but **does not list `SER138`, `TYR151`, or `LYS155`**. By contrast, tight-binding inhibitors such as `SW033291` anchor polarly into `Ser138/Tyr151/Gln148` (structural landscape: `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`). Lipophilic scoring into the hydrophobic channel (`LEU139`, `ILE190`, `LEU191`, `ILE194`, `PHE185`) risks yielding a **hydrophobic pose artifact** with weak biochemical potency.
- **Data Hygiene Flag:** `prior_reason` cites `0.920 Å` MD RMSD, whereas the task JSON reports `md_rmsd_mean_A = 1.574 Å`—reconcile run/mask provenance before citing rigidity as a differentiator.

---

## 3. ChEMBL Close-Analog SAR (`>= 0.70` Tanimoto) & Class Off-Targets

Exact ChEMBL similarity search identified **3 close analogs (`>= 0.70` Tanimoto)** and **41 analogs (`>= 0.50`)** (`sim50_safety_hits = 0` for hERG, σ1, AChE, CYP, or 15-PGDH—a total safety-data blind spot).

| Compound (Tanimoto) | Chemotype Modification | NR1A/2B `IC50` (nM)¹ | NR1A/2A `IC50` (nM) | NR1A/2C `IC50` (nM) | α1-Adr / D2 `IC50` (nM) | Notes / Oral Activity |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL114823` (1.00)** | **Butynyl oxindole** | **`320`** (`pChEMBL 6.50`) | `52,000` (163×) | `>100,000` (>313×) | *Not tested* | Hit; `C#C` alert; 0 PGDH data |
| `CHEMBL116224` (0.82) | Propynyl oxindole | **`110`** (`pChEMBL 6.96`) | `>100,000` | `>100,000` | *Not tested* | **2.9× more potent** GluN2B |
| `CHEMBL324940` (0.72) | Butynyl benzoxazin-3-one | `1,100` (`pChEMBL 5.96`) | `>100,000` | `>100,000` | *Not tested* | Flat GluN2B SAR persists |
| `CHEMBL113936` (0.70) | Butynyl isatin | `1,800` (`pChEMBL 5.75`) | `57,000` | `>100,000` | *Not tested* | Oxidized oxindole analog |
| `CHEMBL19957` (0.67) | Propynyl oxindole (*p*-F-Bn) | **`56`** (`[3H]ifenprodil`) | — | — | *Not tested* | Rat p.o. active (6-OHDA/pain) |
| `CHEMBL117260` (46b, <0.7) | Propynyl benzimidazolone | **`5.3`** | `35,000` | `>100,000` | **`500` / `2,600`** | Rat p.o. MED `10 mg/kg` |
| `CHEMBL19506` (<0.7) | Propynyl benzimidazolone (*p*-F) | **`8.2`** | `38,000` | `>100,000` | **`1,200` / `1,700`** | Rat p.o. MED `30 mg/kg` |

¹*ChEMBL curates `CHEMBL747072` assay text as `"NR1A/2AB"`—confirmed against `PMID:10978188` as a curation typo for **NR1A/2B**.*

**Key SAR Takeaway:** Every close analog retains nanomolar-to-low-micromolar **GluN2B antagonism** driven by the `4-benzylpiperidine` basic amine + linear alkynyl aryl H-bond donor. In `CHEMBL1133639`, tested congeners show **sub-micromolar α1-adrenergic (`500–1,200 nM`)** and **low-micromolar D2 (`1,700–3,900 nM`)** binding—predicting **orthostatic hypotension, fall risk, EPS, and hyperprolactinemia** in elderly sarcopenia populations. Benchmark `4-benzylpiperidine` drugs extend this promiscuity: **ifenprodil** (`CHEMBL305187`) binds **σ1 at `IC50 = 3.9 nM`** and **hERG at `IC50 = 100 nM`** (`PMID:21185626`; `AC50 = 670 nM`, `PMID:37468498`); **donepezil** (`CHEMBL502`) hits **AChE at `2.33–40 nM`** and **hERG at `640 nM`** (`PMID:34922191`, CHO patch clamp) to `1,995 nM` (`PMID:21185626`; `AC50 = 2,220 nM`, `PMID:37468498`; `8,718 nM`, `PMID:34530383`).

---

## 4. Safety, Toxicity, Structural Alerts & Assay Interference

- **hERG / QTc Prolongation (HIGH RISK, Unmeasured):** Lipophilic basic `4-benzylpiperidines` (`ALogP 3.88`, `TPSA 32.34 Å²`, tertiary piperidine `pKa ~8.5–9.5`) represent a canonical **hERG (`KCNH2`) pore-blocker pharmacophore**. In addition to ifenprodil (`100 nM`) and donepezil (`640 nM`), **traxoprodil / CP-101,606** (`CHEMBL17350`, NR2B `IC50 = 11–74 nM`) showed **hERG `IC20 = 150 nM`** (HEK293 EP; `[3H]bufuralol` `IC50 = 10,000 nM`, `PMID:17766106`) and clinical QTc prolongation (`NCT00073476` terminated; second-gen radiprodil `CHEMBL182066` required major redesign). Chronic geroprotection demands a Red-Fern margin **`hERG IC50 / Cmax,u ≥ 30×`** (ideally `≥ 100×`).
- **Dundee Alert `160` (`C#C` Internal Alkyne) — CYP MBI & DILI (HIGH RISK):** ChEMBL flags `C#C` (`Dundee`, priority 4). CYP450 oxidation of carbon–carbon triple bonds forms reactive **oxirenes and ketenes** that covalently acylate CYP active-site residues, inducing **NADPH-, time-, and concentration-dependent CYP3A4/5 MBI** (`PMID:31203694`, `PMID:34312304`). Consequences: autoinhibition, severe **DDIs** in polymedicated elderly patients, covalent protein haptenation, GSH depletion, and **idiosyncratic DILI**. The indolin-2-one C3-methylene can also oxidize toward isatin-like dicarbonyls (cf. `CHEMBL113936`).
- **AMES / Genotoxicity:** No AMES data exist; oxindole/alkyne metabolites warrant standard **Ames ±S9** plus **micronucleus/MNT** screening (and verification that the epoxidized alkyne/ketene pathway is not mutagenic).
- **Assay Interference Risks:** No classic PAINS core (phenol replaced by oxindole). However, two artifacts must be ruled out during hit confirmation: (a) **colloidal/micellar aggregation** (amphiphilic basic amine, `ALogP 3.88`)—require `0.01% Triton X-100` detergent shift; (b) **UV/fluorescence quenching** from the conjugated 5-alkynyl-indolin-2-one chromophore interfering with standard `340 nm` NADH readouts—require orthogonal **LC-MS/MS `PGE2` → `15-keto-PGE2`** turnover assay.
- **On-Target 15-PGDH Chronic Safety:** 15-PGDH is a tumor suppressor frequently lost in colorectal cancer. Sustained systemic `PGE2` elevation risks promoting occult GI adenomas in elderly cohorts (`PMID:43176735`), necessitating **intermittent/pulsed dosing** (not continuous chronic trough coverage) and baseline GI risk stratification.

---

## 5. Clinical PK, Unbound `Cmax,u` Math & Target-Coverage Scenarios

**Verified 15-PGDH Benchmarks (no PK exists for `CHEMBL114823`):**
- **`SW033291` (`CHEMBL4061483`, `PMID:26068857`, `PMID:28398755`):** `Ki = 0.10 nM`, `IC50 = 2.2 nM` (ChEMBL). Mouse `10 mg/kg i.p.`: `Cmax = 1,500 nM`, `PPB = 99.98%` (`fu = 0.0002`) → **`Cmax,u = 0.30 nM`** (`Cmax,u / Ki = 3.0×`, `Cmax,u / IC50 = 0.14×`).
- **`CHEMBL4070789` (`PMID:28398755`):** `Ki = 0.06 nM`, `IC50 = 1.3 nM`, human S9 `T1/2 > 4.0 hr`, mouse S9 `0.58 hr`. Mouse `10 mg/kg i.p.`: `Cmax = 3,100 nM`, `PPB = 78%` (`fu = 0.22`) → **`Cmax,u = 682 nM`** (`Cmax,u / Ki = 11,367×`, `Cmax,u / IC50 = 525×`).
- **2025 Lead Bar (`CHEMBL6170291`, `PMID:40104792`):** **`IC50 = 0.22 nM`** (biochem), **`0.05 nM`** (A549 cellular).
- **Clinical Benchmark (`MF-300`, Epirium Bio):** Oral QD, Phase 1 completed (`NCT07613684`), Phase 2b sarcopenia starting 2027 (`NCT07921420`); human `Cmax,u` undisclosed.

**Modeled Free-Concentration Scenarios for `CHEMBL114823`** *(assuming target coverage requires `Cmax,u ≈ 3× IC50_15PGDH`, plasma `fu = 0.01–0.10`, and `Kp,uu ≈ 1` given `TPSA 32.34 Å²` / `ALogP 3.88`)*:

| Hypothetical `15-PGDH IC50` | Required `Cmax,u` (`3× IC50`) | Est. Total `Cmax` (`fu = 0.10 → 0.01`) | NMDA NR1A/2B Margin (`320 nM / Cmax,u`) & Occ.¹ | hERG Margin (`100 nM` / `640 nM` ÷ `Cmax,u`) | Viability |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **`10 nM`** *(best-case)* | `30 nM` | `300–3,000 nM` (`108–1,075 ng/mL`) | **`10.7×`** (`8.6%` block) | **`3.3×` / `21.3×`** *(FAIL Red-Fern <30×)* | **Marginal/Fail** |
| **`100 nM`** *(typical VS hit)* | `300 nM` | `3.0–30 µM` (`1.1–10.8 µg/mL`) | **`1.07×`** (`48.4%` block!) | **`0.33×` / `2.1×`** *(TdP risk!)* | **NO-GO** |
| **`1,000 nM`** *(weak hit)* | `3,000 nM` | `30–300 µM` | **`0.11×`** (`90.4%` block!) | **`0.03×` / `0.21×`** | **NO-GO** |

¹*Single-site fractional occupancy `Occ = Cmax,u / (Cmax,u + 320 nM)`; `Cmax` mass conversion at `MW = 358.49 g/mol`.*

**Required Redesign Bar:** To satisfy **`Cmax,u ≤ 3.3 nM`** (`≥30×` over ifenprodil-like hERG `100 nM`) and **`≥30×` over NMDA NR1A/2B (`320 nM`)**, `CHEMBL114823` would need **`15-PGDH IC50 ≤ 1.1 nM`** *at the outset* (`SW033291`-class potency)—virtually unattainable without scaffold evolution that simultaneously eliminates the `4-benzylpiperidine` and alkyne.

---

## 6. Consolidated FTO & Liability Matrix

| Risk Domain | Severity | Evidence / Verified Identifiers | Impact on Translational Path |
| :--- | :---: | :--- | :--- |
| **CoM Patent Block** | **LOW** | `PMID:10978188` (2000); `US6124317A`, `US6218404B1`, `WO1997023215` expired | Freedom to practice CoM, **zero** new CoM exclusivity on exact molecule |
| **MoU Patent FTO (Aging)** | **HIGH** | `US9790233B2` (~2033–34), `WO2020252146A1` (~2040), Epirium `WO2021151014A1` / `WO2025042785A1` | Requires FTO opinion & likely license for sarcopenia/aging |
| **Target Potency / Pose** | **CRITICAL** | 0/786 ChEMBL PGDH hits; `max_tanimoto 0.1974`; `TYR151/SER138/LYS155` absent | High false-positive probability; must confirm experimentally |
| **NMDA NR1A/2B (CNS)** | **CRITICAL** | `IC50 = 320 nM` (`CHEMBL747072`, `PMID:10978188`); analogs `5.3–1,800 nM` | At `Cmax,u = 30–300 nM`: `9–48%` GluN2B block; fall/cognitive hazard |
| **hERG / QTc Liability** | **CRITICAL** | 0 hERG tests in 41 analogs; ifenprodil `100 nM`, traxoprodil `IC20 150 nM`, donepezil `640 nM` | Blocks chronic dosing unless `hERG IC50 ≥ 10 µM` or `Cmax,u ≤ 3.3 nM` |
| **α1 / D2 / σ1 / AChE** | **HIGH** | Analogs α1 `500–1,200 nM`, D2 `1,700–3,900 nM`; ifenprodil σ1 `3.9 nM`; donepezil AChE `2.3 nM` | Hypotension, EPS, bradycardia/GI toxicity in older adults |
| **CYP3A4 MBI / DILI** | **HIGH** | Dundee alert `160` (`C#C`); ketene/oxirene bioactivation (`PMID:31203694`, `PMID:34312304`) | DDIs, nonlinear PK, covalent adducts, idiosyncratic DILI |
| **AMES / Genotoxicity** | **MEDIUM** | Untested; reactive oxirene/oxindole-oxidation metabolites | Standard Ames ±S9 & MNT required before *in vivo* tox |
| **On-Target GI Tumor Risk** | **MEDIUM** | 15-PGDH tumor suppressor; chronic `PGE2` risk (`PMID:43176735`) | Favors pulsed/intermittent dosing & GI exclusion criteria |

### Quantitative Go / No-Go Gate (Recommended Sequence)
1. **Tier-0 Kill Assay (<$2k):** Recombinant human `15-PGDH` (`P15428`) **orthogonal LC-MS/MS `PGE2` turnover** (`±0.01% Triton X-100`, `SW033291` positive control). **NO-GO / KILL** if `IC50 > 100 nM` (given `1.07×` NMDA margin).
2. **Tier-1 Counter-Screen Panel (only if `IC50 ≤ 100 nM`):** Manual/automated patch-clamp **hERG** (`≥30× Cmax,u`), **GluN1/2B**, **σ1**, **α1A**, **D2**, **AChE**, plus **A549 cellular `PGE2` EC50**.
3. **Tier-2 ADMET / MBI Gate:** **CYP3A4/2D6/2C9 TDI shift (`KI`/`kinact`)**, HLM/MLM stability + GSH trapping (detect alkyne/oxindole adducts), **Ames ±S9**, mouse `fu` & `Kp,uu`.
4. **Medicinal Chemistry Pivot (Preferred Path):** If active (`≤100 nM`), **replace both the internal alkyne (`C#C` → saturated/amide/heteroaryl bioisostere)** and the **basic `4-benzylpiperidine`**, increase **`TPSA > 70 Å²`** to exclude CNS entry, and engineer direct **`SER138/TYR151/GLN148` polar engagement** to achieve both **`<1 nM` 15-PGDH potency** and **patentable CoM IP**.