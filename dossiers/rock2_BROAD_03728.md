# Tier-1 Primary Audit Dossier: Revaprazan (`BROAD_03728`) vs. Human ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Audit Verdict

| Field | Value |
| :--- | :--- |
| **Audit Task / ID** | `primary_audit:rock2_BROAD_03728` |
| **Verdict** | **`UNCERTAIN_NEEDS_DATA`** |
| **Regimen Classification** | **`INTERMITTENT_PULSE_ONLY`** *(conditional — NOT recommended as `CHRONIC_DAILY_CANDIDATE` for aging/ROCK2 without experimental de-risking and mitigation of on-target acid suppression)* |
| **Candidate / Class** | Revaprazan (`YH-1885`, `SB-641257`, `Revanex®`) — 1st-generation potassium-competitive acid blocker (P-CAB) |
| **Target** | Human Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`) |
| **Docking Summary** | Consensus **`-9.852 kcal/mol`** (`conf1`: `-9.956`, `conf2`: `-9.749`); `max_tanimoto` **`0.1868`**; QED `0.7037`; 7 contacts (**1 polar**); **MD not yet run** |
| **Regulatory Reality** | MFDS-approved Rx (South Korea, 2005) & India; **NOT FDA/EMA-approved** (GSK discontinued `SB-641257` after Phase II; ChEMBL lists `max_phase: 2.0`, `first_approval: null`) |

**Bottom Line:** Revaprazan is a **structurally novel** (`max_tanimoto = 0.1868`), kinase-mimetic 2-aminopyrimidine with **zero published direct ROCK2 evidence** in ChEMBL, PubMed, or EuropePMC. However, it cannot be promoted to `PROMISING_NOVEL` prior to wet-lab validation because: (1) **human unbound plasma fraction (`fu`) is unquantified** in accessible primary literature ("extensive" HSA binding only), making realistic `Cmax,u` (`~1.1–55.5 nM` at 200 mg PO for `fu = 0.001–0.05`) likely sub-potency; (2) **short half-life (`t1/2 = 2.2–2.4 h`)** yields poor 24 h ROCK2 target coverage; (3) docking exhibits **lipophilic inflation risk** (`ALogP = 5.10`, only 1 polar contact, `LLE_pred = 1.84–2.12`) and uses a **single enantiomer (`[C@H]2C`)** whereas clinical Revanex is **racemic**; and (4) potent **on-target H+/K+-ATPase inhibition** (hypergastrinemia at 200 mg QD), a **major warfarin INR-lowering DDI** (`PMID:21799301`), and **early P-CAB class hepatic caution** preclude unmonitored chronic daily repurposing.

---

## 2. Chemical Identity, Stereochemistry & Commercial Access

| Property / Identifier | Revaprazan Free Base | Revaprazan HCl Salt | Source |
| :--- | :--- | :--- | :--- |
| **CAS Registry Number** | **`199463-33-7`** | **`178307-42-1`** | PubChem / DrugCentral / Vendors |
| **ChEMBL / PubChem / DC ID** | `CHEMBL1618279` / CID `204104` / DC `3525` | `CHEMBL1257753` | ChEMBL API / DrugCentral |
| **Formula / MW (g/mol)** | `C22H23FN4` / `362.45` | `C22H24ClFN4` / `398.91` | ChEMBL API |
| **InChIKey** | `LECZXZOBEZITCL-UHFFFAOYSA-N` | `MALPZYQJEDBIAK-UHFFFAOYSA-N` | ChEMBL API |
| **Physicochemical Profile** | ALogP `5.10` · TPSA `41.05 Å²` · HBD `1` · HBA `4` · RB `3` · QED `0.70` · Ro5 viol. `1` | Same parent descriptors; BCS **Class II** (low solubility `<0.2 mg/mL`, pH 1–12); basic `pKa ≈ 7.26` | ChEMBL API / Literature |
| **Stereochemistry** | Clinical **racemate** (C1-methyl tetrahydroisoquinoline); **task SMILES specifies single enantiomer** `[C@H]2C` | Clinical racemate (`SB-641257A` / `YH-1885`) | Task JSON vs. literature |
| **Lab Vendor Access** | Available as HCl salt (`Selleckchem` ~\$97/25 mg; `MedChemExpress`, `Sigma-Aldrich`/AstaTech, `Cayman`) — research-use only | Readily stocked | Vendor listings |
| **Clinical / OTC / Generic** | **NOT OTC**; Rx only in South Korea (`Revanex 200 mg`, historic ~1,032 KRW/tab, declining share) & India (₹615–750/10 tabs; export ~\$29.54/strip) | No US/EU retail generic | Regional pharmacy data |

---

## 3. Target Novelty, ChEMBL Pharmacology & Structural/SAR Critique

- **Direct ROCK2 Novelty (Confirmed):** ChEMBL returns **0 bioactivity records** for `CHEMBL1618279` or `CHEMBL1257753` against human ROCK2 (`CHEMBL2973`, UniProt `O75116`). EuropePMC queries across revaprazan/YH-1885 **and** peer P-CABs (vonoprazan, tegoprazan, fexuprazan, linaprazan/AZD0865, SCH28080) return **0 direct ROCK2/ROCK1 binding or inhibition studies**. *(False-positive disambiguation: `PMID:41058098` reports gastric acid suppressants lowering belumosudil exposure via pH-dependent absorption, NOT P-CAB ROCK2 binding.)*
- **Primary & Off-Target ChEMBL Activity Profile:**

| Target (ChEMBL ID) | Assay / Metric | Potency / Result | Source / Reference |
| :--- | :--- | :--- | :--- |
| Gastric `H+/K+-ATPase` (pig, `CHEMBL612545`) | Vesicle inhibition (free base) | **`IC50 = 950 nM`** (`pChEMBL 6.02`) | `CHEMBL3792289` (`PMID:27013393`) |
| Gastric `H+/K+-ATPase` (pig, `CHEMBL612545`) | Recombinant WT / mutants | **`IC50 = 1,100–2,300 nM`** (WT); `2,800–11,000 nM` (mutants) | `CHEMBL5154922` (`PMID:35604136`) |
| Gastric `H+/K+-ATPase` (pig, `CHEMBL612545`) | HCl salt inhibition | **`IC50 = 350 nM`** (`pChEMBL 6.46`) | `CHEMBL1255572` (`PMID:20810280`) |
| Human `hERG` potassium channel | Profiling dataset | **`pIC50 = 5.122`** (**`IC50 ≈ 7.55 µM`**) | DrugCentral ID `3525` |
| `HEK293` (`CHEMBL614818`) / RBC (`CHEMBL4296518`) | Cytotoxicity / Hemolysis | `CC50 > 20,000 nM` / `HC10 > 20 µM` | `CHEMBL4513161` (CO-ADD) |
| `Vero C1008` / Vero-E6 (`CHEMBL4303840`) | 48 h cytotoxicity | **`CC50 = 11,500 nM`** (`pCC50 4.94`) | `CHEMBL4651402` |
| `SARS-CoV-2` (`CHEMBL4303835`) / 3CL-Pro | Vero-E6 / Caco-2 / FRET | `IC50 = 10.5 µM` (SI ≈ 1.1; cyto artifact) & `>100 µM`; 3CL-Pro `18.6%` @ 20 µM | `CHEMBL4651402`, `CHEMBL4495564` |
| `HDAC6` (`CHEMBL1865`) | Peptide substrate screen | `-65.33%` (comm.) / `5.02%` (custom) — inactive/artifact | `CHEMBL4808148` |
| Fungal/bacterial panel (7 strains) | CO-ADD MIC | All **`>20,000 nM`**; *Aspergillus* POS synergy via MFS efflux | `CHEMBL4513161`; `PMID:41194018` |

- **Indirect Pathway / Aging-Adjacent Literature:** In AGS gastric cells, revaprazan attenuated *H. pylori*-induced COX-2 via Akt inactivation and IκBα stabilization (`PMID:22962522` — cell-based pathway effect, **no direct kinase binding shown**). Animal studies report reduced ER stress markers (CHOP, XBP1, BiP; `PMID:21722181`) and HSP27 dephosphorylation (`PMID:21401892`). In a small 8-week RCT in elderly patients (n=26, `PMID:25473078`), revaprazan spared bone-turnover markers (serum Ca, urine DPD) compared with irreversible PPIs, likely reflecting selectivity vs. osteoclast V-ATPase.
- **Structural & Docking Sanity Check:** Revaprazan's **2-(4-fluoroanilino)-5,6-dimethylpyrimidine** forms a classic kinase-hinge-like core, whereas the bulky hydrophobic 1-methyl-tetrahydroisoquinoline drives non-polar packing across **`ILE98_A, ARG100_A, VAL106_A, ALA119_A, ASP218_A, LEU221_A, PHE384_A`** (7 contacts, **only 1 polar**). Thermodynamically, `-9.852 kcal/mol` corresponds to naive `Kd_pred = 60.0 nM` (`298 K`) / **`114.2 nM` (`310 K`)** (`conf1`: `50.4/96.5 nM`; `conf2`: `71.4/135.0 nM`). While Ligand Efficiency appears respectable (`LE = 0.365 kcal/mol/HA`), **predicted Lipophilic Ligand Efficiency is poor (`LLE_pred = 2.12` at 298 K; `1.84` at 310 K)** — a textbook signature of hydrophobicity-driven docking over-scoring (`ALogP = 5.10`). Furthermore, **MD validation is absent**, and the **enantiomer-specific pose (`[C@H]2C`)** leaves the opposite enantiomer in racemic Revanex untested. Note reference human ROCK2 potencies in ChEMBL: **belumosudil** (`CHEMBL2005186`, `IC50/Ki = 60–105 nM`), **fasudil** (`CHEMBL541388`, `508.8 nM`), **ripasudil** (`CHEMBL3426621`, `3.8–197 nM`), **netarsudil** (`CHEMBL4594250`, `IC50 11.2 nM`, `Ki 1–4.2 nM`).

---

## 4. Quantitative Human Pharmacokinetics & Free-Concentration Math

| PK Parameter | Revaprazan (200 mg PO QD) | Comparator: Belumosudil (`CHEMBL2005186`, 200 mg PO QD fed) | Source |
| :--- | :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **Human exact `%F` not reported**; Rat **`~40%`** (50–100 mg/kg; ~30% hepatic 1st-pass loss; poor solubility limits absorption at 200 mg/kg) | **`63.7 ± 17.3%`** (2× food effect) | `PMID:9840211`; FDA/EMA labels |
| **`Cmax,total`** | **`361.4 ± 124.1 ng/mL`** (`997 nM`) to **`402.2 ng/mL`** (`1,110 nM`, Day 1 obs.) | **`2,390 ng/mL`** (`5,282 nM`, steady-state) | `PMID:20880169`, `PMC10904617` (`PMID:38434709`) |
| **`AUC0-t / AUC0-∞`** | **`1,343.1 ± 365.9`** to **`1,452.3 ng·h/mL`** (Day 1 obs.; `1,910` range on Day 7 noted in AI-PBPK ref) | **`22,700 ng·h/mL`** (steady-state) | `PMID:20880169`, `PMC10904617` |
| **`Tmax` / `t1/2`** | **`1.3–2.5 h`** (obs. `1.7 h`) / **`2.2–2.4 h`** (linear PK 60–300 mg; minimal accumulation) | Distribution `t1/2 ≈ 1.8 h` | `PMID:14681344`, `PMC10904617` |
| **Protein Binding / `fu`** | **"Extensive" HSA binding** (*exact numerical % unverified in primary retrieved literature*) | **`99.9%` HSA** (`fu ≈ 0.001`), `98.6%` AGP (`fu ≈ 0.014`) | `PMID:14681344` context; EMA/UK SmPC |
| **Metabolism & Excretion** | Extensive hepatic Phase I/II (CYP3A/oxidative + conjugation); **parent undetectable in urine**; predominantly biliary/fecal | Hepatic CYP3A4 / UGT | `PMID:14681344`, `PMID:9840211` |
| **CNS / BBB (`Kp,uu`)** | **No experimental `Kp,uu` / CSF data**; TPSA `41 Å²` & `ALogP 5.10` favor passive permeability, but high PPB/clearance limit free brain exposure | Peripherally directed | Structural/literature audit |
| **Formulation Barriers** | **BCS Class II (`<0.2 mg/mL`)**; requires nanosuspension (`PMID:21295124`), SSuM (`PMC7901570`), gelatin microspheres (`PMID:30136606`), SLNs (`PMID:37832620`), or cochleate (`PMID:37158827`) for major exposure gains | Tablet taken with food | Peer-reviewed formulation papers |

**Explicit Free-Concentration Math (Revaprazan 200 mg PO, `Cmax,total = 402.2 ng/mL = 1,109.7 nM`):**

| Assumed `fu` (% PPB) | **`Cmax,u` (nM)** | `Cmax,u / 60 nM` *(298 K Kd_pred)* | `Cmax,u / 100 nM` *(belumosudil IC50)* | `Cmax,u / 1,000 nM` *(typical hit)* | `hERG IC50 (7.55 µM) / Cmax,u` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `0.050` (95.0%) | **`55.5 nM`** | `0.92×` | `0.55×` | `0.055×` | **`136×`** |
| `0.020` (98.0%) | **`22.2 nM`** | `0.37×` | `0.22×` | `0.022×` | **`340×`** |
| `0.010` (99.0%) | **`11.1 nM`** | `0.18×` | `0.11×` | `0.011×` | **`680×`** |
| `0.005` (99.5%) | **`5.55 nM`** | `0.09×` | `0.06×` | `0.006×` | `1,360×` |
| `0.001` (99.9%) | **`1.11 nM`** | `0.02×` | `0.01×` | `0.001×` | `6,800×` |

*(For reference, benchmark `belumosudil` reaches `Cmax,u ≈ 5.3 nM` (HSA) to `73.9 nM` (AGP) against verified `ROCK2 IC50 = 60–105 nM`, sustained via `~17×` higher `AUC`. Even with optimistic `fu = 0.02–0.05`, revaprazan covers `Kd_pred` for only a brief `Cmax` spike given `t1/2 = 2.2–2.4 h`.)*

---

## 5. Clinical Safety, Toxicology & DDI Assessment

| Safety Domain | Evidence & Quantitative Finding | Risk Rating |
| :--- | :--- | :--- |
| **Acute / Genotox / Carc.** | Rat oral `LD50 > 10,000 mg/kg`; Ames negative; not listed as carcinogen (NTP/ACGIH). No black-box warning (`black_box_warning = 0`, ChEMBL; non-FDA). | **Low** *(long-term >8 wk human data limited)* |
| **Cytotoxicity** | HEK293 `CC50 > 20 µM`, RBC `HC10 > 20 µM`; **Vero-E6 `CC50 = 11.5 µM`** (`~10× Cmax,total`, high-content 48 h assay). | **Low–Moderate** *(watch at high conc.)* |
| **Cardiac / hERG / QT** | `hERG pIC50 = 5.122` (`IC50 = 7.55 µM`, **`6.8×` vs. `Cmax,total`**, **`136–680×` vs. est. `Cmax,u`**); no prominent clinical QTc/TdP signals reported. | **Low–Moderate** *(confirm QTc if reformulated to boost `Cmax`)* |
| **Hepatotoxicity / DILI** | Phase III gastric ulcer RCT (n=292, 4–8 wk, 200 mg QD vs. omeprazole 20 mg; Chang et al. 2007): well tolerated (ITT healing `93.0%` vs `89.6%`); **NOT withdrawn for DILI**. However, **early P-CAB class watch-item** (SCH28080, AZD0865, YH4808 halted for ALT/DILI); caution in hepatic impairment. | **Moderate** *(class vigilance required)* |
| **Drug–Drug Interactions** | **Critical:** Retrospective SNUH cohort (`PMID:21799301`) — **73.3% of warfarin co-treated patients experienced `>30%` reduced INR/PT**. Conversely, itopride 150 mg co-dosing (`NCT01332890`, `PMID:22858177`) was bioequivalent (`GMR Cmax,ss = 0.92`, `AUCτ,ss = 0.96`). | **High (Warfarin)** / **Low (Itopride)** |
| **On-Target Acid Suppression** | Potent gastric `H+/K+-ATPase` blockade (`IC50 = 0.35–1.0 µM`, `~1.2× Cmax,total`); **significant hypergastrinemia at 200 mg/day** (`PMID:20880169`), hypochlorhydria, micronutrient malabsorption, infection risk, and rebound acid hypersecretion on chronic use. | **High confounder for chronic aging dosing** |
| **Clinical Trial Status** | `NCT01332890` (Phase 1 DDI, completed); `NCT01750437` (`YH1885L` NERD Phase 2, n=149, completed 2014, **no results posted**); `NCT06902818` & `NCT07385235` (Phase 1 `AD-115A`/`AD-1151` PK). *(Note: `NCT03378284` is tegoprazan.)* | No ROCK2/aging trials |

**Regimen Fit Verdict:** **`INTERMITTENT_PULSE_ONLY`** *(provisional)* — incompatible with unsupervised `CHRONIC_DAILY_CANDIDATE` aging prophylaxis due to `200 mg/day` gastric acid ablation/hypergastrinemia, short `t1/2`, warfarin DDI, and absence of chronic (>8 wk) Western regulatory safety data.

---

## 6. Actionable Next-Step Experimental Gates

1. **Biochemical Kinase Assay (Priority #1):** Test racemic revaprazan HCl **and** both isolated C1-methyl enantiomers (matching docking `[C@H]2C` stereochemistry) against human **ROCK2** (`O75116`) and **ROCK1** at `1 nM–30 µM` (ATP `Km` and physiological `1 mM` ATP), benchmarked against **belumosudil** (`IC50 ~60–105 nM`). *Go/No-Go:* discard if `ROCK2 IC50 > 500 nM` or selectivity index over `H+/K+-ATPase` is unfavorable.
2. **ADME & Stability Validation:** Measure **human plasma `fu`** (equilibrium dialysis), **microsomal CYP3A4/2C9/2C19 phenotyping & induction** (to explain warfarin INR reduction), and **100 ns MD simulation** of the docked pose to verify persistent hinge H-bonding (addressing the single polar contact).
3. **Conditional Formulation / MedChem Pivot:** Only if biochemical `ROCK2 IC50 ≤ 100 nM`, explore lipid/micellar delivery (note `hERG` ceiling if `Cmax,total` rises `>1 µM`) **or** de-risk via a **2-aminopyrimidine medicinal-chemistry analog** designed to abolish `H+/K+-ATPase` potency, lower `ALogP` (`<3.5`), and extend `t1/2`.