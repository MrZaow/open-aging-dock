# OpenAgingLab Tier 1 Primary Audit — Acalabrutinib (`nlrp3_BROAD_00167`)

## 1. Executive Summary & Audit Verdict

| Field | Value |
| :--- | :--- |
| **Candidate / Internal ID** | Acalabrutinib (`ACP-196`, Calquence; `BROAD_00167`) |
| **Target / ChEMBL / UniProt** | NLRP3 (`CHEMBL1741208` / `Q96P20`) — Canonical primary target: BTK (`CHEMBL5251` / `Q06187`) |
| **Molecule Identifiers** | `CHEMBL3707348` · PubChem CID `71226662` · InChIKey `WDENQIQQYWYTPO-IBGZPJMESA-N` |
| **CAS Numbers** | `1420477-60-6` (freebase) · `2153529-67-4` (maleate salt) |
| **SMILES (verified match)** | `CC#CC(=O)N1CCC[C@H]1c1nc(-c2ccc(C(=O)Nc3ccccn3)cc2)c2c(N)nccn12` |
| **Physicochemical Profile** | C₂₆H₂₃N₇O₂ · MW `465.52` · ALogP `3.31` · PSA `118.51 Å²` · HBA `7` / HBD `2` · RTB `4` · Ro5 `0` · QED `0.45` (`0.4466` pipeline) · Max Tanimoto `0.1959` |
| **Docking Score (MCC950 site)** | Consensus `-9.709 kcal/mol` (Conf1 `-9.706`, Conf2 `-9.711`; `11` contacts, `2` polar) |
| **MD Status** | Not executed (`md_verdict: null`) |
| **Development / Approval** | Launched (Rx-only oncology): FDA capsule Oct 31, 2017 (NDA `210259`); tablet 2022; EMA Nov 5, 2020 |
| **Regimen Classification** | **`REJECTED_CLINICAL_SAFETY`** |
| **Audit Verdict** | **`REJECTED_CLINICAL_SAFETY`** |

**Core conclusion:** Acalabrutinib is a launched, covalent second-generation BTK inhibitor **disqualified for healthy-aging / inflammaging NLRP3 repurposing** on four converging grounds: (1) **low mechanistic novelty** — BTK inhibition is already extensively published as an *indirect upstream* NLRP3 modulator, with **no direct NLRP3 binding data**; (2) **sub-therapeutic free exposure for reversible docking** — steady-state unbound `Cmax,u` (`30.2 nM` fasted; `4.1 nM` `Css,avg,u`) lies **2.5–4.8× below** docking-predicted `Kd` (`76.4 nM` at 298 K; `144.1 nM` at 310 K), and CNS/CSF levels are `~0.10 nM`; (3) **failed clinical anti-inflammatory translation** — two randomized Phase 2 COVID-19 trials (CALAVI) missed their primary endpoints; and (4) **unacceptable clinical safety for preventive geroscience** — serious/opportunistic infections (`29%`), major/CNS hemorrhage (`4.7%`), Grade 3/4 neutropenia (`28%`), second primary malignancies (`16%`), serious cardiac arrhythmias (`7%` AFib/flutter all-grade, `0.3%` fatal ventricular arrhythmia), and an FDA Section 5.6 hepatotoxicity/DILI warning.

---

## 2. Structural & Medicinal Chemistry Critique (Docking vs. Covalent Mechanism)

- **Predicted pocket:** All 10 pipeline contact residues (`ALA227_A, ALA228_A, PRO352_A, ILE411_A, THR439_A, PHE575_A, ARG578_A, LEU628_A, TYR632_A, ASP662_A`) map strictly to the canonical **MCC950 (CRID3) allosteric NACHT pocket** spanning NBD/Walker A (`Ala227–Ala228`), WHD (`Thr439`), and HD2 (`Phe575, Arg578, Leu628, Tyr632`), observed in inactive ADP-bound structures (PDB `7ALV`, `7PZC`).
- **Critical covalent warhead mismatch:** Acalabrutinib contains an electrophilic **2-butynamide Michael acceptor** engineered to covalently alkylate **BTK Cys481** (`PMID:28882879`). The docked MCC950 pocket **contains no nucleophilic cysteine** among its 10 contact residues. Hence, a high non-covalent AutoDock/consensus score (`-9.709 kcal/mol`) for a rigidified 4-ring polyheterocycle (`465.52 Da`, `11` hydrophobic/vdW contacts, only `2` polar contacts) cannot invoke covalent trapping at this site—unlike MCC950 analogs that anchor tightly via sulfonylurea H-bonds to `Ala228/Arg578` (`CHEMBL3183703`, IC₅₀ `5.0–8.1 nM`), or `NT-0796` (`CHEMBL5409389`, IC₅₀ `0.32 nM`).
- **Distinct allosteric Cys463 nuance:** Chemoproteomic screening recently discovered a **separate** allosteric pocket on NLRP3 harboring **Cys463**, covalently engaged by brain-penetrant spirocyclic **butynamide** inhibitors (cryo-EM PDB `9Z03`; `PMID:42569816`, `doi:10.1111/bph.70626`). While acalabrutinib shares a butynamide warhead, there is **no experimental evidence** (SPR/ITC/CETSA/MS) that acalabrutinib engages Cys463, Cys279, or Cys409, and its large imidazo[1,5-a]pyrazine benzamide core is structurally unrelated.

---

## 3. PubMed / EuropePMC Novelty & Translational Evidence Audit

- **Literature hit volume (EuropePMC):** `187` hits for `acalabrutinib AND NLRP3`; `221` hits for `acalabrutinib AND (inflammasome OR "IL-1beta" OR gasdermin OR pyroptosis)`; `531` hits matching aging/senescence/inflammaging terms (mostly oncology/PI3K reviews, zero geroprotective lifespan/healthspan trials).
- **Direct NLRP3 assays (`CHEMBL1741208`):** **`0` bioactivity records** for acalabrutinib in ChEMBL. Its sole curated direct mechanism is **`BTK` inhibitor** (`CHEMBL5251`, `direct_interaction = 1`).
- **Established indirect BTK→NLRP3 biology (not novel):**
  - **Ito et al. (2015)** (`PMID:26059659`, `10.1038/ncomms8360`): demonstrated BTK is essential for NLRP3 inflammasome activation and ischemic brain injury (via ibrutinib/genetic ablation).
  - **Weber et al. (2017)** (`PMID:29167667`, `10.3389/fimmu.2017.01454`) & **Bittner et al. (2021)** (`PMID:34554188`, `10.1084/jem.20201656`): showed BTK directly binds NLRP3 and operates a **phospho-tyrosine switch** promoting oligomerization and IL-1β maturation. Review: *Targeting the NLRP3 Inflammasome via BTK* (`PMID:33718366`, `10.3389/fcell.2021.630479`).
- **Preclinical acalabrutinib–NLRP3 studies:** In acute murine cisplatin renal/testicular injury (6 and 12 mg/kg PO), acalabrutinib suppressed NLRP3/GSDMD-N pyroptosis and modulated mTOR/AMPK (`PMID:39938312`, 2025). In rat hemorrhagic shock/MODS, acalabrutinib and fenebrutinib attenuated BTK, NF-κB, and NLRP3 activation (`PMID:35129479`, 2023)—demonstrating a **BTK-class upstream effect**, not direct NLRP3 binding.
- **Clinical inflammatory translation failed:** Following an observational severe COVID-19 signal (`PMID:32503877`, 2020), two randomized Phase 2 trials (**CALAVI** US `NCT04380688`, `n = 62`; RoW `NCT04346199`, `n = 177`; `PMID:40461100`, 2025; plus terminated Phase 1 `NCT04497948`) tested acalabrutinib + BSC vs. BSC alone in hospitalized COVID-19 and **failed to meet primary endpoints** (alive and free of respiratory failure). Remaining active/completed trials target B-cell malignancies (`NCT02112526`, `NCT05057494`, `NCT05517265`, `NCT06441097`, `NCT07024706`).

---

## 4. ChEMBL Pharmacology & Off-Target Kinome Selectivity

Total ChEMBL records for `CHEMBL3707348`: `842` across `26` targets. Selectivity over ITK/EGFR/Src exceeds ibrutinib, yet **covalent/affinity engagement of TEC, ERBB4, ERBB2, BLK, TXK, and BMX** occurs near clinical unbound `Cmax,u` (`30.2 nM`).

| Target (`ChEMBL ID`) | Potency Type & Value | `pChEMBL` | `Cmax,u / IC50 or Kd` | Source Document / PMID |
| :--- | :--- | :---: | :---: | :--- |
| **BTK** (`CHEMBL5251`, primary) | IC₅₀ **`3.1 nM`** (biochem); WB CD19+ **`198 nM`**; basophil **`296.9 nM`** | `8.51` / `6.70` / `6.53` | **`9.8×`** (biochem); `6.1×` (WB total) | `CHEMBL3808322` (`PMID:27210433`); `CHEMBL4020831` (`PMID:29457982`) |
| **NLRP3** (`CHEMBL1741208`) | **No data** (docking `Kd,pred = 76.4–144.1 nM`) | — | **`0.21–0.40×`** (pred) | Docking only (ref: MCC950 `5.0–8.1 nM`, `NT-0796` `0.32 nM`) |
| **TEC** (`CHEMBL4246`) | `Kd = 5.5–14.0 nM`; IC₅₀ **`29.0 nM`** | `7.54–8.26` | **`1.04×`** (IC₅₀); `2.2–5.5×` (`Kd`) | `CHEMBL5131445` (`PMID:35041943`); `CHEMBL4354855` (`PMID:32083858`); `CHEMBL4725253` (`PMID:32527559`) |
| **ERBB4** (`CHEMBL3009`) | IC₅₀ **`16.0 nM`**; `Kd = 60–140 nM` | `6.85–7.80` | **`1.89×`** (IC₅₀) | `CHEMBL4725253`; `CHEMBL5131445`; `CHEMBL4354855` |
| **ERBB2** (`CHEMBL1824`) | `Kd = 7.4–350 nM`; IC₅₀ `1,000 nM` | `6.00–8.13` | `0.03×` (IC₅₀); `0.09–4.1×` (`Kd`) | `CHEMBL4354855`; `CHEMBL5131445`; `CHEMBL4725253` |
| **BMX** (`CHEMBL3834`) | IC₅₀ **`46.0–598 nM`**; `Kd = 610 nM` | `6.21–7.34` | `0.05–0.66×` (IC₅₀) | `CHEMBL4725253`; `CHEMBL4840351`; `CHEMBL4354855` |
| **BLK** (`CHEMBL2250`) | `Kd = 18.0 nM`; IC₅₀ `>1,000 to >10,000 nM` | `7.75` (`Kd`) | `1.68×` (`Kd`) | `CHEMBL5131445`; `CHEMBL4725253`; `CHEMBL5212743` |
| **TXK** (`CHEMBL4367`) | `Kd = 24.0 nM`; IC₅₀ `368 nM` | `6.43–7.62` | `0.08×` (IC₅₀) | `CHEMBL5131445`; `CHEMBL4725253` |
| **GP6** (`CHEMBL3308912`, WB platelets) | IC₅₀ **`1,210 nM`** | `5.92` | `1.0×` (WB total) | `CHEMBL4680264` (`PMID:32463237`) |
| **EGFR / ITK / JAK3 / Src family** | IC₅₀ `>1,000` to `>30,000 nM` (`Kd ≥3,000 nM`) | `≤5.52` | `<0.03×` | `CHEMBL4354855`; `CHEMBL4725253`; `CHEMBL5212743` |

*Cytotoxicity (ChEMBL):* BTK-dependent lymphoma lines `REC-1` IC₅₀ `13 nM`, `TMD8` IC₅₀ `24 nM`; BTK-independent lines `Ramos` `31.3 µM`, `MOLM-13` `358 µM`, `Raji`/`NAMALVA`/`SU-DHL-2`/`Pfeiffer` `>10 µM` (`CHEMBL4840351`).

---

## 5. Human Oral PK, Metabolism, CNS Penetration & Free-Concentration Math

Data verified from the **FDA Calquence Tablet Prescribing Information** (effective `2026-02-19`, SPL Set ID `b1409184-3267-4d8c-8f17-4e01f69828b1`, **100 mg PO q12h**):

| Parameter | Acalabrutinib (Parent, MW `465.52`) | ACP-5862 (Active Metabolite M27, MW `481.52`) |
| :--- | :--- | :--- |
| **Absolute Oral Bioavailability (`%F`)** | **`25%`** (geometric mean) | Formed via first-pass/hepatic CYP3A oxidation |
| **High-Fat Food Effect (tablet)** | AUC unchanged; **`Cmax` −54%**; `Tmax` +1–2 h (capsule: −73%) | No PPI interaction (tablet; maleate salt) |
| **`Tmax`** | `0.5 h` (`0.2–3.0 h`) | `0.75 h` (`0.5–4.0 h`) |
| **`Cmax,total` (100 mg BID, fasted)** | `563 ng/mL` (29% CV) = **`1,209 nM`** | `451 ng/mL` (52% CV) = **`937 nM`** |
| **`AUC24h` (100 mg BID)** | `1,843 ng·h/mL` (38% CV) | `3,947 ng·h/mL` (43% CV; ~2–3× parent, ~50% BTK potency) |
| **Plasma Protein Binding / `fu`** | **`97.5%`** / **`fu = 0.025`** | **`98.6%`** / **`fu = 0.014`** |
| **`Cmax,u` (fasted / high-fat fed)** | **`30.2 nM`** (`14.1 ng/mL`) / **`13.9 nM`** | **`13.1 nM`** (`6.31 ng/mL`) |
| **`Css,avg,total` / `Css,avg,u`** | `165.0 nM` / **`4.12 nM`** | `341.5 nM` / **`4.78 nM`** |
| **`Vss` / `CL/F` / `t½` (tablet)** | `101 L` / `148 L/h` / **`1.4 h`** (50% CV) | `67 L` / `19 L/h` / **`6.4 h`** (37% CV) |
| **Blood-to-Plasma Ratio** | `0.8` | `0.7` |
| **Metabolism & Excretion (`¹⁴C`, 100 mg)** | Primary **CYP3A**; minor GSH conjugation & amide hydrolysis (negligible UGT). **84% feces / 12% urine** (`<2%` unchanged each). | Major oxidative pyrrolidine ring-opening product; CYP3A-cleared. |
| **CNS / BBB Penetration** | **Low** — P-gp & BCRP substrate. Rat brain 3–4%, CSF 1–2%. Human PCNSL CSF median **`4.6 ng/dL` = `0.099 nM`** (`0.33%` of `Cmax,u`). | P-gp & BCRP substrate. Human PCNSL CSF median **`7.06 ng/dL` = `0.147 nM`** (`1.12%` of `Cmax,u`). |

**Explicit free-concentration vs. predicted affinity math ($\Delta G = RT \ln K_d$, consensus `-9.709 kcal/mol`):**
- At **298.15 K** (`RT = 0.5925`): `Kd,pred = 76.4 nM` → `Cmax,u / Kd = 0.40×` (peak reversible occupancy **`28.3%`**); `Css,avg,u / Kd = 0.054×` (avg occupancy **`5.1%`**).
- At **310.15 K** (`RT = 0.6163`): `Kd,pred = 144.1 nM` → `Cmax,u / Kd = 0.21×` (peak reversible occupancy **`17.3%`**).
- Combined BTK-weighted `Cmax,u` (parent + 0.5× ACP-5862) = `36.8 nM`, sufficient for **≥95% irreversible covalent BTK occupancy** over 12 h (`FDA 12.2`), but **grossly inadequate for reversible CNS or peripheral MCC950-pocket NLRP3 saturation** without covalent engagement. Strong CYP3A inhibition (itraconazole: `3.9× Cmax` → `118 nM Cmax,u`, `5.1× AUC`) causes toxicity rather than a clean window. Note: formulation/liposomal delivery would **not** fix poor intrinsic safety or `t½ = 1.4 h` / P-gp brain efflux for an anti-aging target.

---

## 6. Clinical Safety, Toxicology, DDI & Regimen Fit Assessment

Pooled FDA safety database (`N = 2,055`, `1,258` monotherapy + `797` combination; `89% ≥6 mo`, `82% ≥1 yr`; **no FDA Boxed Warning**). *Caveat:* Hematologic malignancy cohorts carry baseline immunosuppression, bleeding, and secondary-cancer confounding; nevertheless, mechanism-linked BTK/platelet/hepatic toxicities preclude preventive geroscience dosing.

| Safety Domain | Verified Finding / Rate (`FDA 2026-02-19` / ChEMBL) | Implication for Aging Repurposing |
| :--- | :--- | :--- |
| **Infections (5.1)** | Serious / Grade ≥3: **`29%`** (respiratory `18%`, pneumonia `14%`), mostly *without* neutropenia; opportunistic HBV/EBV reactivation, fungal/PJP pneumonia, CMV, **PML**. | **Disqualifying** — chronic innate/B-cell suppression |
| **Hemorrhage (5.2)** | Major/Gr ≥3 or CNS bleed: **`4.7%`** (fatal **`0.1%`**); all bleeding excl. bruising/petechiae **`39%`**. WB `GP6` IC₅₀ `1.21 µM`. | **Disqualifying** — severe bleeding; hold 3–7 d peri-op |
| **Cytopenias (5.3)** | `N = 1,758`: Gr 3/4 neutropenia **`28%`** (Gr 4 **`14%`**), ALC **`10%`**, Hgb **`9%`**, platelets **`9%`**. | **Disqualifying** — myelosuppression |
| **2nd Primary Malignancies (5.4)** | **`16%`** (NMSC `9%`, solid tumors `8%`, hematologic `1.1%`; fatal **`0.8%`**). No 2-yr carcinogenicity studies done. | **High concern** — impaired tumor surveillance |
| **Cardiac Arrhythmias / QT (5.5)** | AFib/flutter: **`7%`** all-grade, **`2.2%`** Gr 3/4. Gr ≥3 ventricular arrhythmia: **`0.5%`** (fatal **`0.3%`**). **TQT negative** up to `400 mg` (`4×` dose; `ACE-HV-005`). | Arrhythmia hazard despite clean QTc (better than ibrutinib, `PMID:34310172`) |
| **Hepatotoxicity / DILI (5.6)** | **Life-threatening / fatal DILI warning** (baseline & serial LFT monitoring; discontinue if confirmed). Child-Pugh C AUC **`5.3×`** (avoid). | **Disqualifying** — irreversible liver risk |
| **Genotox / Repro / Fertility** | AMES / chromosomal aberration / rat micronucleus **negative**. Rat dystocia & rabbit fetal growth reduction at **`2×` AUC**. Rat fertility OK at `11×` (M) / `9×` (F). | Contraindicated in pregnancy |
| **DDI & Transporters** | Sensitive **CYP3A** substrate: itraconazole **`5.1× AUC / 3.9× Cmax`**; rifampin **`−77% AUC`**. Inhibits CYP3A4/5, 2C8, 2C9, BCRP (ACP-5862: 2C8, 2C9, 2C19, MATE1); induces CYP1A2, 2B6, 3A4. **Not** UGT1A1/2B7/P-gp inhibitor. | Polypharmacy liability in older adults |

**Regimen Fit: `REJECTED_CLINICAL_SAFETY`** (unsuitable as `CHRONIC_DAILY_CANDIDATE` due to cumulative infections, bleeding, arrhythmias, DILI, SPM, and DDI; unsuitable as `INTERMITTENT_PULSE_ONLY` because covalent BTK inactivation persists days beyond plasma clearance and failed Phase 2 acute hyperinflammation RCTs `PMID:40461100`).

---

## 7. Commercial Access, OTC Status & Patent Status

- **Lab research vendors:** Widely available as analytical/research-grade powder — **MedChemExpress** (`HY-17600`), **Selleckchem** (`S8116`), **Sigma-Aldrich / MilliporeSigma**.
- **Human clinical / OTC / generic status:** **Strictly prescription-only (Rx)** oncology drug; **NOT OTC**, **NO FDA-approved generic** available in the US (brand Calquence list price ~**\$14,000–\$16,000 / 30 days**). Orange Book patents/exclusivities extend into **2032–2036** (maleate tablet reformulation further protects lifecycle).

---

## 8. Key Verified References

- **ChEMBL:** `CHEMBL3707348` (acalabrutinib), `CHEMBL1741208` (NLRP3 / `Q96P20`), `CHEMBL5251` (BTK / `Q06187`), `CHEMBL3183703` (MCC950), `CHEMBL5409389` (NT-0796), docs `CHEMBL3808322` (`PMID:27210433`), `CHEMBL4020831` (`PMID:29457982`), `CHEMBL4354855` (`PMID:32083858`), `CHEMBL4680264` (`PMID:32463237`), `CHEMBL4725253` (`PMID:32527559`), `CHEMBL5131445` (`PMID:35041943`).
- **Regulatory:** FDA Calquence Tablet Label (`2026-02-19`, SPL Set ID `b1409184-3267-4d8c-8f17-4e01f69828b1`, NDA `210259`); EMA EPAR (Nov 5, 2020).
- **PubMed / EuropePMC:** `PMID:26059659` (`Ito 2015`); `PMID:29167667` (`Weber 2017`); `PMID:34554188` (`Bittner 2021`); `PMID:33718366` (`2021 review`); `PMID:28882879` (`Barf 2017`); `PMID:26641137` (`Byrd 2016`); `PMID:34310172` (`ELEVATE-RR 2021`); `PMID:32503877` (`2020 COVID`); `PMID:40461100` (`CALAVI 2025`, `NCT04380688`, `NCT04346199`); `PMID:35129479` (`2023 HS`); `PMID:39938312` (`2025 cisplatin`); `PMID:42569816` (`2026 Cys463 butynamide`, PDB `9Z03`).
- **Structures:** PDB `7ALV`, `7PZC` (MCC950 pocket), `9Z03` (Cys463 pocket).