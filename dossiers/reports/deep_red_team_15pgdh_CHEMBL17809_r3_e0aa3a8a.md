<!-- task_key=deep_red_team:15pgdh_CHEMBL17809:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL17809` (`CHEMBL17809`)

## 1. Executive Verdict: **`DOWNGRADE_RISK`**

**Summary judgment:** Prior triage (`PROMISING_NOVEL`) substantially overstates novelty, selectivity, and translational readiness. Primary API cross-auditing (ChEMBL, PubChem, EuropePMC, ClinicalTrials.gov v2, UniProt, RCSB PDB) uncovers **five decisive risk findings** that require downgrading `CHEMBL17809` from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`** pending experimental gating:

1. **Hidden Phase 2 regioisomer missed by the `≥0.70` Morgan filter:** `CHEMBL17809` (`1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide`, PubChem `CID 14548131`) is **not** a de novo chemotype. It is the exact **quinolin-3-yl regioisomer** of the legacy Wyeth Phase 2 asthma drug **ritolukast (`Wy-48,252`, `CHEMBL17344`, `CID 60539`, CAS `111974-60-8`)** — shifting the quinoline nitrogen by a single ring atom (`C2→C3`). ChEMBL Morgan similarity is **`68.52%`** (just `1.48%` below the `0.70` cutoff), while PubChem 2D similarity ranks `CID 60539` **#1 (`≥85%`)**.
2. **Mischaracterized "inactive CysLT1 screen":** The sole ChEMBL record for `CHEMBL17809` (`CHEMBL685980` / PubChem `AID 76252`, `PMID:2498516`) is an ***in vivo* guinea pig intraduodenal bolus** (`25 mg/kg`) measuring inhibition of LTD4-induced bronchoconstriction (**`-3.0%`**), **not** an *in vitro* `CysLT1` binding/functional screen. Zero *in vitro* `CysLT1` `Ki`/`IC50` exists for `CHEMBL17809`.
3. **Direct on-pathway counter-mechanism risk (`COX`/`PGE2` synthesis & `5-LOX`):** Its regioisomer **ritolukast (`CHEMBL17344`)** inhibits **`5-LOX`** (`5-HETE IC50 = 2.0 µM`, `LTB4 IC50 = 4.6 µM`, `LTC4 IC50 = 4.4 µM`), **`COX`/TxB2** (`IC50 = 3.3 µM` endogenous, `9.1 µM` exogenous), and **prostaglandin E2 (`PGE2`) synthesis (`IC50 = 4.3 µM`)** (`PMID:2454830`; `CHEMBL1125472`). Because **15-PGDH inhibition works by elevating `PGE2`**, concomitant `COX`/`PGE2`-synthesis inhibition directly **antagonizes** the therapeutic mechanism. Crucially, even the non-2-aza naphthyl analog `Wy-48,090` retains potent `5-LOX` (`0.23 µM`) and `COX` (`11.9 µM`) inhibition (`PMID:2498516`).
4. **Zero experimental `15-PGDH` potency against a sub-nanomolar/clinical competitive bar:** `CHEMBL17809` has **0** `15-PGDH` (`CHEMBL1293255`) bioactivity records among `26,086` target entries, versus `SW033291` (`CHEMBL4061483`, `Ki = 0.1 nM`, `IC50 = 2.2 nM`), 2025 *ACS Med. Chem. Lett.* leads (`0.05–0.30 nM`, `PMID:40104792`), and Epirium Bio's oral **`MF-300`**, which **completed Phase 1** (`NCT07613684`, `PMC12762834`) and has a **Phase 2b sarcopenia trial** registered (`NCT07921420`).
5. **Uncharacterized acidic triflamide PK/PPB, PFAS, and genetic/safety risks:** The `N`-aryl triflamide (`-NHSO2CF3`) imparts strong NH-acidity (`PMID:36014447`), predicted high plasma protein binding (`PPB ≥99%`), potential `OATP`/`BSEP`/`MRP` liabilities, `PFAS` regulatory classification in PubChem, and **zero** AMES/hERG/DILI/QT/CYP/human PK data.

*(FTO transparency note: `search_web` returned HTTP `429` quota exhaustion during this run. Patent/prior-art verification therefore relied on PubChem `PatentID` cross-references, ChEMBL patent documents, and EuropePMC `SRC:PAT`. No active patent blocking `CHEMBL17809` itself was found — so **`PATENT_BLOCK` is not justified** — but formal counsel Markush claim review is required before synthesis.)*

---

## 2. Compound Identity, PhysChem & Structural Docking Audit

| Parameter | `CHEMBL17809` (Candidate) | `CHEMBL17344` / Ritolukast (`Wy-48,252`) | `CHEMBL4061483` / `SW033291` (Benchmark) |
| :--- | :--- | :--- | :--- |
| **PubChem CID / InChIKey** | `CID 14548131` / `QYDVDPFQULSOPV-UHFFFAOYSA-N` | `CID 60539` / `GOHUJGMYCZDYDF-UHFFFAOYSA-N` | `CID 3337839` / `LCYAYKSMOVLVRL-UHFFFAOYSA-N` |
| **CAS / Max Phase** | None in PubChem / Catalog (Preclinical) | `111974-60-8` / **Phase 2** (asthma, discontinued) | None retrieved / Preclinical tool |
| **IUPAC / Scaffold** | `1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide` | `1,1,1-trifluoro-N-[3-(quinolin-2-ylmethoxy)phenyl]methanesulfonamide` | `2-butylsulfinyl-4-phenyl-6-thiophen-2-ylthieno[2,3-b]pyridin-3-amine` |
| **Formula / MW (Da)** | `C17H13F3N2O3S` / `382.36` (PubChem `382.4`) | `C17H13F3N2O3S` / `382.4` | `C21H20N2OS3` / `412.61` |
| **ALogP / XLogP** | `4.08` / `3.8` | n/r / `3.9` | `6.18` / `5.7` |
| **TPSA (Å²) / HBD / HBA / RotB** | `68.29` (PubChem `76.7`) / `1` / `4` (`8` w/ F) / `5` | `76.7` / `1` / `8` (w/ F) / n/r | `61.97` (PubChem `132` incl. S=O) / `1` / `5` / `6` |
| **QED / Ro5 Viol. / Arom. Rings** | `0.72` / `0` / `3` (`26` heavy atoms) | Regioisomer (≈same) | `0.38` / `1` / `4` (`27` heavy atoms) |
| **`15-PGDH` Potency (`CHEMBL1293255`)** | **Unmeasured** (docking `-10.317 kcal/mol`; MD `-19.65 kcal/mol`, RMSD `2.593 Å`) | **Unmeasured** | **`Ki = 0.1 nM`**, **`IC50 = 2.2 nM`** (`PMID:28398755`) |

**Binding-site audit (UniProt `P15428`, `PGDH_HUMAN`, 266 aa):** All 10 reported docking contact residues (`ALA140`, `ASN95`, `GLN147`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `ILE210`, `LEU139`, `LEU191`) match `P15428` exactly and frame the hydrophobic substrate tunnel/loop adjacent to catalytic `SER138`, `TYR151` (proton acceptor), and `LYS155` (`NAD(+)` site). **Red-team caveats:** (i) The contact list lacks direct reported H-bond contacts to catalytic `TYR151` or `SER138`, and no ordered-water analysis is reported despite a 2026 `1.9 Å` co-crystal highlighting ordered water molecules as key potency determinants (`PMID:43097690`); (ii) public co-crystal/cryo-EM complexes (`PDB:2GDZ` `1.65 Å` NAD⁺; `8CVN` `2.4 Å` SW209415; `8CWL` `2.9 Å` SW222746; `8FD8` `3.3 Å` NADH; `9PFL` `1.65 Å` `A1CH2`; `9PFM` `1.88 Å` cmpd 8b) feature **neutral** heteroaromatic/amide/sulfoxide pharmacophores — not aryl triflamides; and (iii) recent prospective `15-PGDH` benchmarking warns that computational affinity predictors lose pose/rank accuracy in novel sub-pockets (`PMID:42894262`). Note `CHEMBL17809`'s mean MD RMSD (`2.593 Å`) is borderline for a rigid 5-RotB scaffold and warrants explicit pose-stability re-inspection against `9PFL`/`8CVN` (with explicit water and deprotonated triflamide anion state!).

---

## 3. ChEMBL Close-Analog SAR (`≥0.66` Morgan Tanimoto; `CHEMBL1124479`, `PMID:2498516`)

| ChEMBL ID (CID) | Aryl-Methoxy Ring | Morgan Sim. | *In Vivo* LTD4 Bronchoconstr. (`25 mg/kg id`, guinea pig) | Ovalbumin (`25 mg/kg id/po`) | *In Vitro* `CysLT1` / `5-LOX` / `COX` / `PGE2` |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL17809`** (`14548131`) | **Quinolin-3-yl** | `100%` | **`-3.0%`** | n/t | **None measured** |
| `CHEMBL277748` (`14548138`) | Naphthalen-2-yl | `74.0%` | **`-63.0%`** | n/t | None measured |
| `CHEMBL17774` (`14548137`) | Quinoxalin-2-yl | `73.1%` | **`96.0%`** (`97.0%` po) | `78.0%` id / `23.0%` po | None measured |
| **`CHEMBL17344`** (`60539`, **Ritolukast / Wy-48,252**) | **Quinolin-2-yl** | **`68.5%`** *(PubChem ≥85%)* | **`99.0%`** (`100.0%` po; ig `ID50 = 0.1 mg/kg`) | `73.0%` id / `69.0%` po (ig `ID50 = 0.6 mg/kg`) | **`CysLT1 Ki = 35 nM`** (`pKB = 7.6–7.8`; `Kd = 24 nM`; `[3H]LTD4 IC50 = 6.0 µM`); **`5-LOX`: `5-HETE 2.0 µM`, `LTB4 4.6 µM`, `LTC4 4.4 µM`**; **`COX`/TxB2: `3.3 µM` (endo) / `9.1 µM` (exo)**; **`PGE2 synth.: 4.3 µM`** |
| `CHEMBL17868` | Benzothiazol-2-yl | `66.1%` | **`94.0%`** | `2.0%` | None measured |
| `Wy-48,090` *(paper abstract)* | 7-(Quinolin-2-ylmethoxy)-2-naphthyl | n/r | Active (`pKB = 7.04`) | Anti-inflamm. (`63%` at `50 mg/kg`) | **`5-LOX IC50 = 0.23 µM`**; **`COX IC50 = 11.9 µM`** (`PMID:2498516`) |

**SAR & Selectivity Interpretation:**
- The `2-aza` nitrogen adjacent to `-CH2O-` creates a sharp **CysLT1 SAR cliff** (`99%` → `96%` → `94%` vs `-3%` quinolin-3-yl and `-63%` naphthyl). That *supports* reduced CysLT1 potency for `CHEMBL17809`, **but does NOT prove it**, because `-3.0%` after intraduodenal dosing could equally reflect poor solubility/absorption or rapid first-pass biliary clearance.
- **Unresolved `COX`/`5-LOX` threat:** Removing the `2-aza` pharmacophore does **not** guarantee loss of **`COX` / `PGE2` synthesis** or **`5-LOX`** activity — as directly demonstrated by `Wy-48,090` (`0.23 µM` 5-LOX, `11.9 µM` COX). Counter-screening `CHEMBL17809` against **`CysLT1`, `COX-1`, `COX-2`, `mPGES-1`, `5-LOX`, and `CysLT2`** is non-negotiable.

---

## 4. Structured FTO, Patent Landscape & Liability Table

| Domain | Status / Risk | Verified Evidence & Patent IDs | Translational / Legal Action Required |
| :--- | :---: | :--- | :--- |
| **Exact CoM Patent (`CHEMBL17809`)** | **LOW–MODERATE** *(unverified full claims)* | `CID 14548131`: **`0`** PubChem `PatentID` xrefs; **`0`** EuropePMC `SRC:PAT` hits; **`0`** CAS RN in PubChem. Published 1989 (`PMID:2498516`, **prior art >37 yrs old** — blocks new broad CoM claims, enables FTO on exact structure). | Confirm no live genus/Markush claim sweeps `3-quinolinyl` inside `Wy-48,252` or newer quinoline patent families via counsel + WIPO/Google Patents full-text search. |
| **Regioisomer Patents (`Wy-48,252`)** | **LOW** *(CoM expired)* / **WATCH** *(uses)* | `CID 60539` (ritolukast): **`808`** PubChem `PatentID` xrefs. Legacy Wyeth filings expired (`US-4675405-A`, `EP-0232954-A2`, `US-5227378-A`, `EP-0469477-B1`, `US-5795909-A`). Recent filings reference structure (`WO-2021087359-A1`, `WO-2022034529-A1`, `WO-2023076281-A1`) — likely method/formulation laundry lists. | Counsel check on 2020s `WO` families before selecting a combination or pulmonary/systemic indication. |
| **`15-PGDH` Target / Use Patents** | **MODERATE–HIGH** *(method-of-use crowding)* | `SW033291` (`CID 3337839`): **`183`** PubChem `PatentID` xrefs (`WO-2013158649-A1`, `WO-2015065716-A1`, `WO-2016144958-A1`, `US-10301320-B2`, `EP-2838533-B1`, `WO-2025133700-A2`, `WO-2026124649-A1`). Distinct chemotypes (`CHEMBL5729136` / `US-11345702-B1`; cosmetic hair patents `EP1358868`, `WO2004073594`, `US2008206320`, `FR2881427`). | Novel aging/sarcopenia/OA method-of-use claims around `SW033291`/Epirium/Stanford/Case Western portfolios require FTO opinion before commercial positioning. |
| **On-Pathway Polypharmacology** | **HIGH** | Ritolukast inhibits **`COX` (`3.3–9.1 µM`), `PGE2` synthesis (`4.3 µM`), `5-LOX` (`2.0–4.6 µM`), `LTC4` (`4.4 µM`)** (`PMID:2454830`, `CHEMBL1125472`). Direct opposition to `15-PGDH` elevation of `PGE2`. | Gate #1: human `15-PGDH` biochemical `IC50` + `COX-1`/`COX-2`/`5-LOX`/`mPGES-1`/`CysLT1` counter-screen panel. |
| **PFAS / Regulatory** | **MODERATE** | PubChem classifies `CID 14548131` under **`PFAS and Fluorinated Organic Compounds`** due to the `-SO2CF3` triflamide motif (non-degradable `-CF3` moiety; increasing EU/US EPA chemical-lifecycle scrutiny). | Evaluate non-PFAS bioisosteres (acylsulfonamide, `-NHSO2CH3`, `-NHSO2CHF2`, tetrazole, carboxylic acid) during hit-to-lead. |
| **Metabolic / Reactive Alerts** | **MODERATE** | Prior pipeline notes PAINS-free (RDKit unavailable locally to independently re-run Brenk/NIH). **Manual alerts:** (i) benzyl-ether cleavage (`O`-dealkylation) → `3-aminophenyl triflamide` (primary **aniline-like alert**, potential bioactivation/Ames); (ii) quinoline `N`-oxidation / `C2–C3` aldehyde oxidase/epoxidation; (iii) strongly acidic triflamide (`PMID:36014447`) → acyl-glucuronide-like conjugation / biliary excretion / **BSEP/OATP** inhibition. | Hepatocyte metabolite ID (mouse/human), glutathione trapping, Ames II (TA98/TA100 ±S9; include metabolite/aniline precursor), CYP inhibition + TDI. |
| **Cardio / Hepatic / Clinical Safety** | **HIGH** *(data gap)* | **Zero** AMES, hERG, Nav1.5, Cav1.2, DILI, QT, CYP, or human PK records exist for `CHEMBL17809`. No published human Phase 2 safety/PK termination report retrieved for ritolukast in EuropePMC/PubMed (preclinical `F = 49–102%`, `t½ = 0.5–17.7 h` only, `CHEMBL1125472`). | Mandatory GLP-readiness panel: manual patch-clamp **hERG** (`≥30× Cmax,u`), **SafetyScreen44** (incl. `CysLT1`), **DILI** (`BSEP`/HepG2/PHH), **Ames + micronucleus**. |

---

## 5. Quantitative Free-Concentration (`Cmax,u`) & Safety-Margin Analysis

**Benchmark anchor (`SW033291`, `CHEMBL4061483`; `PMID:28398755`, `CHEMBL4049436`):**
- Mouse `10 mg/kg ip`: `Cmax = 1,500 nM`, `AUC = 1,383.33 ng·h/mL`, `Cp@3h = 0.26 µM`, aqueous solubility `0.3 µg/mL` (pH 7), liver S9 `t½ = 1.383 h`.
- Mouse plasma protein binding: **`PPB = 99.98%` (`fu = 0.0002`)**.
- **`Cmax,u = 1,500 nM × 0.0002 = 0.30 nM`**.
- Target-engagement ratios: **`Cmax,u / Ki = 0.30 / 0.1 = 3.0×`** (`Cmax,u / IC50 = 0.30 / 2.2 = 0.14×`), illustrating why `15-PGDH` inhibitors with high PPB **must achieve sub-nanomolar to low-nanomolar `Ki`** to cover the target in vivo!

**Sensitivity Matrix for `CHEMBL17809` (`MW = 382.36`; `1 µM = 382.4 ng/mL`)** — required **total plasma `Cmax`** to reach `Cmax,u = 1 × IC50`:

| Assumed `15-PGDH` `IC50` | `PPB = 99.0%` (`fu = 0.01`) | `PPB = 99.8%` (`fu = 0.002`) | `PPB = 99.98%` (`fu = 0.0002`) | Off-Target Overlap vs Ritolukast (`COX 3.3 µM` / `PGE2 4.3 µM` / `5-LOX 2.0–4.6 µM`) |
| :---: | :---: | :---: | :---: | :--- |
| **`10 nM`** (`0.01 µM`) | `1.00 µM` (`382 ng/mL`) | `5.00 µM` (`1.91 µg/mL`) | `50.0 µM` (`19.1 µg/mL`) | **Manageable only if `fu ≥ 0.01`**; risky if `fu ≤ 0.002` |
| **`100 nM`** (`0.1 µM`) | **`10.0 µM`** (`3.82 µg/mL`) | **`50.0 µM`** (`19.1 µg/mL`) | **`500 µM`** (`191 µg/mL`) | **Total `Cmax` exceeds `COX`/`5-LOX`/`PGE2` `IC50`s** (narrow cell-margin if unbuffered) |
| **`1,000 nM`** (`1.0 µM`) | `100 µM` (`38.2 µg/mL`) | `500 µM` (`191 µg/mL`) | `5,000 µM` (`1.91 mg/mL`) | **Intractable** — extreme dose/DILI/hERG liability |

- **hERG guidance:** Per the `30×` unbound margin rule, if therapeutic `Cmax,u = 100 nM`, `hERG IC50` must exceed **`3.0 µM`** (acidic lipophilic anions typically show lower hERG potency than basic amines, *but* `XLogP 3.8` / `ALogP 4.08` still requires empirical patch-clamp verification — especially for any metabolite or neutral fraction).
- **Assay-interference notes:** Aromatic triflamide anion + quinoline chromophore can cause **pH-dependent solubility shifts, colloidal aggregation** at `>10–30 µM`, and **UV/NADH fluorescence quenching** in standard `15-PGDH` `NADH` (`340 nm` / `340→460 nm`) coupled kinetic assays — requiring **orthogonal LC-MS `PGE2`→`15-keto-PGE2` readout** plus detergent (`0.01% Triton X-100`) sensitivity test.

---

## 6. Translational Aging Safety & Clinical Benchmark (`MF-300`)

- **Clinical proof-of-concept benchmark (`MF-300`, Epirium Bio):** Phase 1 SAD (`75–800 mg`, n=40) / MAD (`75, 125, 200 mg QD × 5 days`, n=30) in healthy adults **completed Oct 2025** (`NCT07613684`, `PMC12762834`): `Tmax = 1.17–2.58 h`, `t½ = 12.2–15.9 h`, urinary `PGE2`/metabolite PD engagement, no SAEs, all but one AE mild. Phase 2b sarcopenia trial **`NCT07921420`** (`75 mg` / `200 mg QD × 24 wks`, n=225 est., primary endpoint `5xCST`) is registered (`NOT_YET_RECRUITING`). Note an observational OA/AS study (`NCT07751263`).
- **On-target chronic vs pulse aging risks:** Preclinical `15-PGDH` inhibition restores aged muscle mass/strength (`PMID:33303683`, `PMID:43017731`, `PMID:42228536`), cartilage (`PMID:41308124`), hematopoiesis (`PMID:40608981`), heart failure (`PMID:39952309`), and BBB integrity (`PMID:40397680`). **However**, chronic systemic suppression carries **two major human on-target liabilities:**
  1. **Colorectal neoplasia risk:** `HPGD` is an established **colon tumor suppressor**; loss drives `PGE2` elevation and confers complete resistance to celecoxib adenoma chemoprevention in mice and humans (`PMID:19470469`, `PMID:23717544`, `PMID:28239316`).
  2. **Human genetic LOF phenotype (`PHO`):** Biallelic `HPGD` loss causes **primary hypertrophic osteoarthropathy / pachydermoperiostosis** (digital clubbing, periostosis, enteropathy, endocrine perturbations; `PMID:40140750`, `PMID:39878145`, `PMID:40251683`).
  - **Dosing implication:** **Pulse/intermittent** (or local/compartment-restricted, e.g., intra-articular OA) dosing strongly dominates continuous lifelong systemic exposure for elderly populations. Any follow-up analog needs short, tunable PD recovery and colon/GI safety monitoring.

---

## 7. Mandatory Experimental Gate (Go / No-Go Before Optimization)

1. **Direct `15-PGDH` potency (orthogonal):** Recombinant human `15-PGDH` LC-MS `PGE2`→`15-keto-PGE2` assay (±`0.01%` Triton X-100 to exclude aggregation); **Go gate: `IC50 ≤ 100 nM` (`Ki ≤ 30 nM`)** — otherwise abandon given `0.05–2.2 nM` benchmarks.
2. **Arachidonic-acid selectivity panel:** `CysLT1` (human radioligand/Ca²⁺), `CysLT2`, **`COX-1`, `COX-2`, `mPGES-1`, `5-LOX`**; **Go gate: `≥50×` selectivity over `COX`/`5-LOX`/`PGE2` synthesis** (critical failure mode inherited from ritolukast).
3. **ADME/PK reality check:** Thermodynamic solubility (pH 7.4), experimental **`pKa`**, mouse & human **`PPB`**, hepatocyte `CLint` + MetID (explicitly track **`3-aminophenyl triflamide`** release and quinoline *N*-oxidation), `BSEP`/`OATP1B1` inhibition.
4. **Safety de-risking:** **Ames** (±S9, TA98/TA100, plus aniline cleavage fragment), manual **hERG** (`IC50 ≥ 30× Cmax,u`), **SafetyScreen44**, HepG2/PHH cytotoxicity.
5. **Structure & FTO:** Soak/co-crystallize against `15-PGDH` (benchmark `PDB:9PFL`) with ordered waters; formal IP counsel claim review on `WO-2021087359-A1`/`WO-2022034529-A1`/`WO-2023076281-A1` and `15-PGDH` method-of-use portfolios (`WO-2013158649-A1`, `WO-2025133700-A2`, `WO-2026124649-A1`).

---

## 8. Key Verified Citations

- **Origin & Ritolukast SAR:** `PMID:2498516` (`DOI:10.1021/jm00126a006`, *J. Med. Chem.* 1989); `PMID:2454830` (*Eur. J. Pharmacol.* 1988); `PMID:2780767` (*Prostaglandins Leukot. Essent. Fatty Acids* 1989); `PMID:2104935` (*J. Med. Chem.* 1990); `PMID:2547071` (*J. Med. Chem.* 1989); `PMID:1635053` (*J. Med. Chem.* 1992).
- **`15-PGDH` Benchmarks & Structure:** `PMID:26068857` (*Science* 2015, `SW033291`); `PMID:28398755` (`DOI:10.1021/acs.jmedchem.7b00271`); `PMID:36322935` (*J. Med. Chem.* 2022); `PMID:40104792` (*ACS Med. Chem. Lett.* 2025); `PMID:43097690` (*J. Biomol. Struct. Dyn.* 2026); `PMID:42894262` (*ChemMedChem* 2026); `PDB:2GDZ, 8CVN, 8CWL, 8FD8, 9PFL, 9PFM`; `UniProt:P15428`.
- **Aging, Clinical & Safety:** `PMID:33303683` (*Science* 2021); `PMID:43017731` (*Philos. Trans. R. Soc. B* 2026); `PMID:43176735` (*Molecules* 2026); `PMID:41308124` (*Science* 2026); `PMID:42228536` (*PNAS* 2026); `PMID:40397680` (*PNAS* 2025); `PMID:40608981` (*Stem Cells* 2025); `PMID:39952309` (*Exp. Gerontol.* 2025); `PMC12762834` (`NCT07613684`, `MF-300` Ph1); `NCT07921420` (`MF-300` Ph2b); `PMID:19470469` (*PNAS* 2009); `PMID:23717544`; `PMID:28239316`; `PMID:40140750`; `PMID:39878145`; `PMID:40251683`; `PMID:36014447` (*Molecules* 2022, triflamides).