<!-- task_key=deep_red_team:15pgdh_CHEMBL28364:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier (Tier 6, Round 2): `15pgdh_CHEMBL28364`

**Verdict:** `DOWNGRADE_RISK`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; `CHEMBL1293255`; UniProt `P15428`, 266 aa; PDBs `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`)  
**Candidate:** `CHEMBL28364` — 4-[([1,1'-biphenyl]-4-ylmethyl)amino]benzoic acid (CAS `61439-49-4`; InChIKey `ZOCLJCAVNUJTFZ-UHFFFAOYSA-N`; SMILES `O=C(O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1`)  
**Prior Round Correction:** Round 1 (`PROMISING_NOVEL`) erroneously inferred `"without toxicity"` and novelty from `chembl_total_nM_records: 0` and low fingerprint similarity (`max_tanimoto: 0.2542`) to known 15-PGDH inhibitors. Multi-source verification refutes both assumptions: `CHEMBL28364` is a **1983 cetaben analogue** with **7 non-nM ChEMBL in vivo/in vitro records**, **severe close-analog polypharmacology** (notably **hCA I/II `Ki = 56.7–123.2 nM`**), **zero experimental 15-PGDH data**, **untested AMES/hERG/DILI/PK**, **no composition-of-matter (CoM) novelty**, and **broad aging method-of-use (MoU) patent risk** (`WO2020252146A1`).

---

## 1. Chemical Identity, Historical Context & Target Gap

| Property | `CHEMBL28364` (Acid) | `CHEMBL31984` (Ethyl Ester) | `CHEMBL31907` (Cetaben) |
| :--- | :--- | :--- | :--- |
| Formula / MW (Da) | `C20H17NO2` / `303.36` | `C22H21NO2` / `331.42` | `C23H39NO2` / `361.57` |
| ALogP / TPSA (`Å²`) | `4.66` / `49.33` | `5.14` / `38.33` | `7.28` / `49.33` |
| HBD / HBA / RTB / Ro5 | `2 / 2 / 5` / `0` viol. | `1 / 3 / 6` / `1` viol. | Lipophilic C16 acid |
| Arom. rings / `Fsp³` | `3` / **`0.050` (1/20 C)** | `3` / `0.136` | `1` / `0.696` |
| QED / `max_phase` | `0.72` / `null` | `0.64` / `null` | `—` / **`2.0` (discontinued)** |

*Note:* PubChem PUG REST returned `HTTP 429` during both pre-fetch and follow-up; CAS `61439-49-4` was corroborated via web chemical registries, while all ChEMBL properties, activities, and InChIKey were retrieved directly from the ChEMBL API.

- **Missed ChEMBL history (`CHEMBL1122501`, `PMID:6604816`, DOI `10.1021/jm00364a009`):** `CHEMBL28364` is **compound `6`** in Albright et al. (*J Med Chem* 1983), an aralkylamino benzoic acid analogue of **cetaben** (`CHEMBL31907`). Lower `%` values denote lower serum lipids relative to control (verified by cetaben dose-response in the same paper: `0.10% / 0.03% / 0.01%` diet → `<54% / <71% / <72%` sterols; `<31% / <45% / <71%` triglycerides [TG]). `CHEMBL28364` produced:
  - Rat serum sterols (`CHEMBL376`): `90%` (`0.10%` diet), `98%` (`0.05%`), `98%` (`0.025%`) — **weak/inactive (≤10% lowering)**.
  - Rat serum TG (`CHEMBL376`): `42%` (`0.10%`), `70%` (`0.05%`), `61%` (`0.025%`) — **non-monotonic 30–58% TG lowering**.
  - In vitro ACAT (`CHEMBL285`): **`7%` inhibition** (ethyl ester `CHEMBL31984`: `19%`; cetaben: `<57%`).
- **Archetype toxicology warning:** Cetaben is a PPARα-independent peroxisome proliferator discontinued after preclinical development. In rats dosed orally for 2 weeks (`PMID:6606240`, Fort et al. *Toxicology* 1983), cetaben caused **1/6 mortality at `200 mg/kg/day`**, reduced body weight gain and food intake at **`≥50 mg/kg/day`**, **hepatomegaly**, hepatic **peroxisome proliferation**, and elevated **catalase**. In human **HepG2** cells (`PMID:11455451`, Kovacs et al. *Histochem Cell Biol* 2001), cetaben induced peroxisome heterogeneity, **Golgi disintegration**, and augmented mitochondrial matrix.
- **Zero 15-PGDH evidence:** `CHEMBL1293255` holds **`26,086` activities** (`785` `IC50`/`Ki`/`Kd` records); **neither `CHEMBL28364` nor any `≥60%` Tanimoto analogue** has demonstrated 15-PGDH activity. Top verified inhibitors (`0.05–1.6 nM`) are **neutral heteroaromatic scaffolds**: `CHEMBL6170291` (`IC50 = 0.05–0.22 nM`, `PMID:40104792`), `(+)-SW209415` / `CHEMBL4070789` (`Ki = 0.06 nM`, `PMID:28398755`, `PMID:29472361`), `SW033291` / `CHEMBL4061483` (`Ki = 0.1 nM`, `IC50 = 0.76–2.2 nM`, `PMID:26068857`), and quinoxalines (`PMID:36322935`). Although `CHEMBL28364` shows favorable docking/MD (`-10.168 kcal/mol`, `RMSD 1.581 Å`, `-34.45 kcal/mol` interaction energy), its contact list (`GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, THR246_A`) **omits UniProt `P15428`'s catalytic proton acceptor `TYR151` and `LYS155`**, raising uncertainty over true catalytic-triad engagement versus hydrophobic tunnel packing.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Search

1. **CoM Prior Art (Public Domain, No Novelty):** `CHEMBL28364` (CAS `61439-49-4`) is explicitly disclosed in *J Med Chem* 1983 (`PMID:6604816`). Foundational American Cyanamid patents covering cetaben and (alkyl/aralkylamino)benzoic acids (**`US3868416`**, **`US4205085`**, **`US4273785`**) are **long expired**. Thus, there is **no CoM patent block**, *but* **zero CoM patentability** — a major commercial investability liability requiring scaffold-hopping for proprietary IP.
2. **Active 15-PGDH CoM Patent Estate (Design-Around Required Only If Modifying Core):**
   - **CWRU / UTSW / Rodeo / Amgen:** `US-9790233-B2` (`CHEMBL5726509`), `US-9789116-B2` (`CHEMBL5726493`), `US-11345702-B1` (`CHEMBL5729136`), `WO2013158649A1`, `WO2020160151A1`, `WO2021236779A1`. Claimed Markush scaffolds center on **thienopyridines, benzothiophenes, quinoxalines, pyrazolopyridines, and bicyclic heteroaryl carboxamides/piperidines** — structurally distinct from `4-(biphenylmethyl)aminobenzoic acid` (benzoic acids appear primarily as synthetic intermediates or salt counterions).
   - **Nimbus / Epirium:** `WO2021151014A1` covers heteroaryl/bicyclic PGDH inhibitors (e.g., pyrazolo[3,4-b]pyridine derivatives/amides), outside `CHEMBL28364`'s simple PABA-biphenyl core.
3. **Broad Method-of-Use (MoU) Blocking Risk — Aging / Sarcopenia:**
   - **Stanford / Myoforte / Epirium Bio (`WO2020252146A1`; priority June 2019, e.g., granted `AU2020291533B2` and national-phase filings):** Broadly claims **methods of rejuvenating aged tissues** (skeletal muscle, sarcopenia, mitochondrial function) **by administering any 15-PGDH inhibitor**. Even an unpatented public-domain small molecule like `CHEMBL28364` faces **active MoU FTO risk** for geroprotective/sarcopenia indications, necessitating counsel-level claims analysis, licensing, or non-infringing indication selection.
   - *(Adjacent patent check)* `CHEMBL3932956` (`62.2%` similarity) appears in `US-9205085-B2` (`CHEMBL3886396`, tricyclic amino CXCR4 modulators), confirming patent crowding in nearby amino-benzoic scaffolds.

---

## 3. ChEMBL Close-Analog Selectivity (`≥0.70` Tanimoto + `0.62–0.69` Risk Cluster)

ChEMBL fingerprint similarity search identified **5 close analogues (`≥0.70`)** plus high-risk near-neighbors (`0.62–0.69`). Four of the five `≥0.70` analogues exhibit **active mammalian off-targets**:

| ChEMBL ID | Sim. (%) | Structural Delta vs `CHEMBL28364` | Verified Target & Potency | Citation / Doc |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL32051`** | **`80.6`** | Des-phenyl (benzyl-PABA) | **hCA I `Ki = 56.7 nM` (`pChEMBL 7.25`)**; **hCA II `Ki = 123.2 nM` (`6.91`)** | `PMID:24746465` (`CHEMBL3259683`) |
| **`CHEMBL381789`** | **`73.5`** | Benzoyl-benzoic acid core | **Human 5α-reductase 2: `60%` inhib. @ `10 µM`** | `PMID:16420060` (`CHEMBL1147727`) |
| **`CHEMBL1783630`** | `72.2` | Diphenylurea swap | HIF-1α HEK293 `IC50 > 100,000 nM` (inactive) | `PMID:19435661` (`CHEMBL1781967`) |
| **`CHEMBL233223`** | **`71.4`** | `+1 CH2` (phenylacetic homolog) | **GPR40/FFAR1 agonist `EC50 = 12.3 µM` (`69%` Emax)** | `PMID:17240142` (`CHEMBL1146379`) |
| **`CHEMBL3264962`** | **`70.6`** | 4-OH-benzyl-PABA | **hCA I `Ki = 116.4 nM` (`6.93`)**; **hCA II `Ki = 200.5 nM` (`6.70`)** | `PMID:24746465` (`CHEMBL3259683`) |
| `CHEMBL1372715` | `68.6` | 4-Br-benzyl-PABA | **11 PubChem hits:** firefly luciferase `26.9 µM`, ROR-γ `3.55 µM`, TDP-43 `3.55 µM`, Huntingtin `3.16 µM` | `CHEMBL1201862` |
| `CHEMBL234269` | `67.6` | `+2 CH2` (propionic homolog) | **GPR40/FFAR1 `EC50 = 251–417 nM`** (`92–111%` Emax) | `PMID:17240142`, `PMID:24900217` |
| `CHEMBL4068899` | `66.7` | Inverted amide isomer | **FXR `EC50 = 440 nM` (`24%` Emax)**; sEH `IC50 = 8.1 µM` | `PMID:28845983` (`CHEMBL4017509`) |
| **`CHEMBL5268823`** | `65.0` | **3-F meta-benzoic isomer** | **PPARα biaryl aniline series** (leads `<90 nM` cell luciferase) | `PMID:37312852` (`CHEMBL5247678`) |
| `CHEMBL3264961` | `63.2` | 4-*t*-Bu-benzyl-PABA | **hCA II `Ki = 184.5 nM`**, **hCA I `Ki = 266.0 nM`** | `PMID:24746465` (`CHEMBL3259683`) |
| `CHEMBL31782` | `63.2` | 4-OMe-benzyl-PABA | **23 records:** ROR-γ `631 nM`, miR-21 `6.56 µM` | `CHEMBL1201862` |
| `CHEMBL5619447` | `62.5` | 4-OH-3-COOH isomer | **Dual PPARα/STING series** (BH400: PPARα `1.2 µM`, STING `8.1 µM`) | `PMID:39140058` (`CHEMBL5614399`) |
| `CHEMBL3932956` | `62.2` | Diamine meta-acid | **CXCR4 `IC50 = 100.0 nM`** | `US-9205085-B2` (`CHEMBL3886396`) |

**Key Takeaway:** The exact `4-(benzylamino)benzoic acid` pharmacophore (`CHEMBL32051`, `80.6%` sim.) is a **potent non-sulfonamide cytosolic carbonic anhydrase inhibitor** (`hCA I/II Ki = 56.7–123.2 nM`). Because erythrocytes contain micromolar CA I/II, retention of even partial CA affinity causes **RBC sequestration, nonlinear PK, metabolic acidosis, electrolyte imbalance, paresthesias, and nephrolithiasis** — completely contradicting prior "selective hit" claims. Moreover, the broader **biaryl-aniline benzoic acid** cluster (`62.5–67.6%`) strongly enriches for **PPARα**, **GPR40/FFAR1**, **FXR**, **ROR-γ**, and **5α-R2** activity, demanding broad selectivity profiling.

---

## 4. Structural Alerts, Reactive Metabolites & Assay Interference

- **Automated alerts vs. med-chem review:** ChEMBL reports `0` automated `compound_structural_alerts` and PAINS `0`, yet manual medicinal-chemistry review flags **four concrete liabilities**:
  1. **Acyl glucuronide (AG) / DILI risk:** Benzoic acids undergo Phase II UGT conjugation to 1-β-*O*-acyl glucuronides. Resonance stabilization of *aromatic* AGs generally confers longer KPB half-lives (`≥7.2 h` safe-drug threshold in Sawamura et al. 2010, `PMID:20606003`, vs `≤1.7 h` for withdrawn drugs), mitigating *but not eliminating* idiosyncratic DILI/protein-haptenation risk (`PMID:23090860`, `PMID:24902585`, `PMID:38834188`), especially if high doses are needed (see Section 5).
  2. **Secondary aromatic amine (`N`-benzyl PABA):** Susceptible to CYP-mediated **benzylic oxidation / `N`-dealkylation** (releasing PABA + 4-biphenylcarboxaldehyde, an electrophilic aldehyde trap risk) and regulatory **NDSRI nitrosamine formation risk** (secondary arylamine precursor under ICH M7 / FDA/EMA guidance).
  3. **Unsubstituted lipophilic biphenyl + extreme flatness (`Fsp³ = 0.050`, `ALogP 4.66`):** Prone to CYP hydroxylation/epoxidation, high plasma protein binding, poor thermodynamic aqueous solubility, **colloidal aggregation** (false-positive biochemical enzyme inhibition unless `0.01% Triton X-100` / DLS counter-screened), and poor developability.
  4. **Assay interference evidence:** Analog `CHEMBL1372715` (`68.6%`) inhibits **firefly luciferase (`26.85 µM`)** and hits 10 other HTS assays; aromatic biphenyl conjugation warrants absorbance/fluorescence-quenching checks in coupled NADH/NAD+ (`340 nm`) 15-PGDH assays.

---

## 5. PK/PD, Unbound `Cmax,u / IC50` Math & Toxicity Audit

**Experimental Data Gap:** **No rodent or human PK (`Cmax`, `AUC`, `t1/2`, `F%`), plasma protein binding (`fu`), solubility, CYP, AMES, micronucleus, hERG, QT, or DILI data exist** for `CHEMBL28364`. ClinicalTrials.gov returns `0` trials for `CHEMBL28364` or cetaben. By contrast, clinical benchmark **MF-300** (`IC50 ≈ 1.6 nM`, Epirium Bio) completed Phase 1 **`NCT07613684`** (`n = 100`, completed 2025-10-09; SAD `75–800 mg`, food-effect `500 mg`, MAD `75–200 mg QD × 5 d`, public disclosures reporting `Tmax 1.17–2.58 h`, `t1/2 12.2–15.9 h`, mild/moderate AEs, no SAEs) and plans Phase 2 sarcopenia **`NCT07921420`** (24-week dosing, start 2027-01-01).

**Quantitative Free-Concentration Feasibility Matrix (`Cmax,u / IC50,target = 1×–3×`; `MW = 303.36`, `1 µM = 0.303 µg/mL`):**  
Lipophilic biphenyl carboxylic acids (`ALogP 4.66`) typically show **`98–99.9%` HSA binding (`fu = 0.001–0.02`; base case `fu = 0.005`)**. Required **total plasma `Cmax`** to cover hypothetical reversible 15-PGDH `IC50` values:

| Hypothetical `IC50` | Required `Cmax,u` (`1×–3×`) | `Cmax,total` (`fu = 0.02`) | `Cmax,total` (`fu = 0.005`, base) | `Cmax,total` (`fu = 0.001`) | Margin vs `hCA I` (`56.7 nM`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** *(aspirational)* | `10–30 nM` | `0.5–1.5 µM` (`0.15–0.46 µg/mL`) | `2–6 µM` (`0.61–1.82 µg/mL`) | `10–30 µM` (`3.0–9.1 µg/mL`) | `1.9–5.7×` **(marginal)** |
| **`100 nM`** *(optimistic hit)* | `100–300 nM` | `5–15 µM` (`1.5–4.6 µg/mL`) | **`20–60 µM` (`6.1–18.2 µg/mL`)** | `100–300 µM` (`30–91 µg/mL`) | **`0.19–0.57×` (EXCEEDED)** |
| **`1,000 nM`** *(typical dock hit)* | `1–3 µM` | `50–150 µM` (`15–46 µg/mL`) | **`200–600 µM` (`61–182 µg/mL`)** | `1–3 mM` (`303–910 µg/mL`) | **`0.02–0.06×` (FAIL)** |

- **Interpretation:** Even `SW033291` (`2.5 mg/kg IP`, rapid drop `<10 nM` total by 3 h) sustains PD *only* via tight-binding sub-nM affinity (`Ki = 0.1 nM`; `(+)-SW209415 Ki = 0.06 nM`). Unless `CHEMBL28364` achieves `<10 nM` `Ki` (unproven and unlikely without canonical `TYR151/LYS155` clamping), `Cmax,total` requirements (`6–182 µg/mL`) trigger **severe oral dose burden (>100–1,000 mg/day), idiosyncratic DILI/AG exposure risk, RBC CA I/II sink capture, and lipophilic-acid hERG/BSEP/albumin-displacement risk**.

---

## 6. Chronic vs Pulse Feasibility & On-Target Carcinogenesis Risk

`15-PGDH` (`HPGD`) is an **established in vivo colon tumor suppressor** (`PMID:16880406`, Myung et al. *PNAS* 2006): genetic knockout produced a **`7.6-fold` increase in colon tumors** in *Apc* Min mice and ablated resistance to AOM-induced adenomas/carcinomas. Systemic PGE2 elevation via EP2/EP4 promotes **immunosuppression, angiogenesis, and colorectal/epithelial tumor progression** (`PMID:42528719`, `PMID:41584512`). While *acute/short-term* regeneration (bone marrow transplant, acute injury, MASH `PMID:40643509`) or *time-limited* sarcopenia regimens (`PMID:33303683`, `PMID:43176735`, `NCT07921420` 24 weeks) may be clinically manageable, **indefinite chronic systemic inhibition for healthy aging carries an unacceptable on-target neoplastic liability**, requiring **intermittent pulse dosing** or tissue-restricted exposure and polyp/colorectal screening.

---

## 7. Master FTO & Liability Matrix

| Risk Domain | Status | Severity | Key Evidence / Quantitative Basis |
| :--- | :--- | :---: | :--- |
| **15-PGDH Target Validation** | Untested (`0` hits) | **High** | `26,086` `CHEMBL1293255` records; `0` ≥60% analogs active; omits `TYR151/LYS155` |
| **CoM Patent Block / Novelty** | Expired / Prior Art | **Med-High** | `PMID:6604816` (1983); `US3868416/4205085/4273785` expired → **0 CoM IP** |
| **MoU Aging FTO (`HPGD`)** | Active Patent Family | **High** | **`WO2020252146A1`** (`AU2020291533B2`, Stanford/Epirium) claims aging/muscle MoU |
| **Close-Analog Off-Targets** | `hCA I/II`, `PPARα`, `GPR40` | **High** | `CHEMBL32051` `Ki 56.7/123.2 nM`; `CHEMBL5268823` PPARα `<90 nM` series; FXR `440 nM` |
| **Assay Interference / Flatness** | Uncontrolled | **Med-High** | `ALogP 4.66`, `Fsp³=0.050`; `CHEMBL1372715` hits firefly luciferase (`26.9 µM`) |
| **Acyl Glucuronide / DILI** | Untested (Class Risk) | **Med-High** | Aromatic AG more stable (`≥7.2 h`, `PMID:20606003`), but cetaben hepatomegaly (`PMID:6606240`) |
| **Reactive Metabolite / NDSRI** | Manual Alert | **Medium** | Secondary arylamine (nitrosamine precursor + `N`-dealkylation to biphenyl aldehyde) |
| **AMES / hERG / QT / PK** | **Completely Missing** | **High** | No `fu`, `Cmax`, `t1/2`, AMES, hERG; `IC50 ≥100 nM` needs `20–600 µM` total `Cmax` |
| **Chronic On-Target Safety** | Tumor Suppressor Loss | **High** | `Hpgd-/-`: **`7.6×` colon tumors** (`PMID:16880406`); chronic dosing unsuitable |

---

## 8. Mandatory Gatekeeping Counter-Screens (Before Any Advancement)

1. **Biochemical 15-PGDH confirmation** (`±0.01% Triton X-100` detergent + orthogonal PGE2 LC-MS/MS readout, benchmarking vs `(+)-SW209415` `Ki = 0.06 nM`, plus DLS aggregation check and NAD+/NADH spectral artifact check). **Go-gate:** `Ki ≤ 50 nM` (ideally `<10 nM`) with intact Hill slope (`0.8–1.2`).
2. **Primary off-target panel:** `hCA I` & `hCA II` (stop-flow/esterase; require `>100×` selectivity over `56.7 nM` scaffold benchmark), **PPARα/γ/δ**, **GPR40 (FFAR1)**, **FXR**, **5α-reductase 2**, and **peroxisome/HepG2 Golgi cytotoxicity** (`PMID:11455451`).
3. **ADMET/Tox & Safety Pharmacology:** Thermodynamic solubility, `LogD7.4`, human/mouse `fu` (ED), HLM/hepatocyte clearance + MetID (biphenyl aldehyde / `N`-dealkylation), **KPB AG `t1/2`** (`PMID:20606003`), GSH/KCN trapping, **BSEP/OATP**, **Ames (±S9)**, **hERG patch-clamp** (free-margin `IC50 / Cmax,u ≥ 30×`), micronucleus, and **legal FTO clearance** on `WO2020252146A1` plus **scaffold-hop redesign** (replacing secondary arylamine/free acid to regain CoM IP).