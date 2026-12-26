<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03500 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 10 Clinical PK Audit — Pleconaril (`15pgdh_BROAD_03500`)

**Verdict: `PK_LOW_EXPOSURE`** *(primary quantitative PK failure: unbound human `Cmax,u` is 1.57–11.59 nM, failing target engagement across 100 nM–10 µM; compounded by a **co-blocking regulatory/DDI safety liability** — unapproved FDA NDA due to CYP3A4 induction, delayed 9-month accumulation, and historical DVT signals on chronic high-dose combinations).*

---

## 1. Compound & Target Identity

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Candidate / Alias** | Pleconaril (`VP-63843`, `WIN-63843`, `Picovir`, `APO-P001`, `SCH 900819`) | ChEMBL `CHEMBL29609`; `NCT00394914` |
| **SMILES** | `Cc1cc(CCCOc2c(C)cc(-c3noc(C(F)(F)F)n3)cc2C)on1` | Task JSON / `CHEMBL29609` (exact match) |
| **Formula / MW / InChIKey** | `C18H18F3N3O3` / **381.35 g/mol** (381.355) / `KQOXLKOJHVFTRN-UHFFFAOYSA-N` | `CHEMBL29609` (`1 ng/mL = 2.6223 nM`) |
| **Physicochemical Profile** | ALogP **4.68**, TPSA **74.18 Å²**, HBD **0**, HBA **6**, RTB **6**, QED **0.58**, Ro5 **0** | `CHEMBL29609` |
| **Registry IDs** | CAS `153168-05-9`; PubChem CID `1684`; DrugBank `DB05105`; UNII `9H4570Q89D`; ATC `J05AX06`; PDB ligand `W11` (PDB `4WM7`) | WHO/ChEMBL/RCSB (`PMC10527014`) |
| **Canonical Target** | Human rhinovirus/enterovirus VP1 capsid hydrophobic pocket (`CHEMBL3833484`); enterovirus `IC90 = 70 ng/mL` (**183.6 nM**) | `PMID:10471549` (`PMC89431`) |
| **Audit Target** | 15-PGDH / `HPGD` (**UniProt `P15428`**, **`CHEMBL1293255`**); consensus docking **−9.827 kcal/mol** | ChEMBL: **0 / 26,086** records for pleconaril |
| **15-PGDH Benchmark** | `SW033291` (`CHEMBL4061483`): **Ki = 0.1 nM**, **IC50 = 2.2 nM** | `CHEMBL4049436` / `CHEMBL5214995` |

---

## 2. Regulatory Status & Human Dosing Regimens

**No FDA/EMA prescribing label or DailyMed listing exists.** OpenFDA `drugsfda` and `label` endpoints return `404 Not Found` (3 spontaneous reports in OpenFDA `event`). Although two parallel Phase 3 common-cold trials (*n* = 2,096; `PMID:12802751`) were completed and ViroPharma submitted **NDA 21-245** (referenced in `PMC7121974`), the **FDA did not approve pleconaril** because CYP3A4 induction reduced ethinyl estradiol exposure (−34%), caused breakthrough bleeding/contraceptive-failure risk, and added modest efficacy (1-day cold shortening) with viral resistance (`PMC7150273`, `PMC12193398`, `PMC7002245`, `PMC10527014`, `PMC4025830`). Note: ChEMBL conservatively lists `max_phase = 2.0` based solely on ClinicalTrials.gov entries.

| Population / Indication | Regimen & Formulation | Duration | Trial / Source |
| :--- | :--- | :--- | :--- |
| Adult common cold (Phase 3) | **400 mg PO TID** (two 200 mg tablets, 1,200 mg/d; ≤15 min after meal/snack) | 5 days | `PMID:12802751` (`PMC7199898`, *n* = 2,096) |
| Adult VRI (Phase 2) | **400 mg PO BID or TID** (liquid or tablet) | 7 days | `PMID:12008788` |
| Adult/adolescent EV meningitis (Phase 2) | **200 mg PO TID** (600 mg/d) | 7 days | `PMID:16801419` (`PMC1489762`, *n* = 607) |
| Elderly Alzheimer's disease, Apovir (Phase 2a) | **600 mg/d PO** (200 mg AM + 400 mg PM capsules w/ high-fat food) + ribavirin | **9 months** | `PMID:34189413` (`PMC8203284`, *n* = 69, 60–85 y) |
| Pediatric new-onset T1D, DiViD (Phase 2) | **5 mg/kg PO BID** (≤40 kg; max **300 mg BID = 600 mg/d**) + ribavirin | **26 weeks** | `NCT04838145`; `PMID:37789144` (`PMC10667091`) |
| Pediatric single-dose PK (2–12 y) | **5 mg/kg PO** oral solution w/ breakfast | Single dose | `PMID:10049279` (`PMC89172`, *n* = 18) |
| Neonatal EV sepsis (≤15 d, Phase 2) | **5.0 mg/kg** liquid or **8.5 mg/kg** suspension **PO q8h** | 7 days | `NCT00031512`; `PMID:26407253` (`PMC4765488`) |
| Adult/pediatric asthma/cold (intranasal) | **12 mg BID** (24 mg/d nasal spray, `SCH 900819`) | 7 days | `NCT00394914` (*n* = 311, no efficacy posted) |

---

## 3. Clinical Pharmacokinetics, Binding, Metabolism & CNS Distribution

| PK Parameter | Verified Value | Context / Source |
| :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **~70%** *(secondary review estimate; no primary human IV-vs-PO crossover `%F` located)* | `PMC7150273` (2019); DrugBox `DB05105` |
| **Food Effect (200 mg soln, *n* = 12)** | **AUC: 2.23×** (`9.08 ± 3.23` vs `4.08 ± 2.74 mg·h/L`, *p* < 0.0001); **Cmax: 2.48×** (`1.14 ± 0.58` vs `0.46 ± 0.30 mg/L`, *p* = 0.003); preclinical capsule: **~7×** | `PMID:9756781` (`PMC105923`); high-fat English breakfast |
| **Dose Proportionality** | Linear `Cmax` (*r*² > 0.97) and `AUC` (*r*² > 0.90), **50–1,000 mg** single capsule (*n* = 55) | `PMID:10354965` (2-comp. model) |
| **`Tmax`** | **4.68 ± 2.29 h** (fed) / **3.89 ± 1.78 h** (fasted); 4.1 h (ped.); 3.1 h (neonate ss) | `PMID:9756781`; `10049279`; `26407253` |
| **Elimination Half-Life (`t1/2`)** | **6.74 ± 2.43 h** (fed soln, 24 h sampling) / **4.38 ± 1.90 h** (fasted); **24.8 ± 12.3 h** (capsule, extended sampling); **22.8 h** (neonate ss) | `PMID:9756781` (`PMC105923`); `26407253` |
| **Clearance & `Vss`** | `CL` **0.34 ± 0.12 L/h/kg**, `Vss` **1.94 ± 1.54 L/kg** (fed-adjusted, adult soln); ped. `CL/F` 0.81 L/h/kg, `Vdss/F` 4.68 L/kg | `PMID:9756781`; `10049279` |
| **Adult Plasma `Cmax,total`** | 200 mg soln: **460 ng/mL** (fasted) / **1,140 ng/mL** (fed); cited adult clinical range: **800–3,400 ng/mL** (**2.10–8.92 µM**) | `PMID:9756781`; `PMID:26407253` (`PMC4765488`) |
| **Adult `AUC` Range** | **3,582–19,365 ng·h/mL** (200 mg soln: 4,080 fasted / 9,080 fed) | `PMID:26407253`; `PMID:9756781` |
| **Chronic Accumulation (Elderly AD)** | Pre-dose **trough** rose **1,362.9 ng/mL (3.57 µM)** at Month 1 → **2,315.6 ng/mL (6.07 µM)** at Month 9 (delayed steady state!) | `PMID:34189413` (`PMC8203284`, 600 mg/d) |
| **Human Plasma Protein Binding** | **99.87% bound (`fu = 0.0013`)**; **99.9% (`fu ≈ 0.001`)** in Apovir; `>99%` (`fu ≤ 0.01`) in DDI model | `CHEMBL1833869` (`PMID:21907579`); `PMID:34189413`; `PMC9232448` |
| **Metabolism & Excretion** | Hepatic; **5-CF3-1,2,4-oxadiazole** blocks oxidative metabolism (only 2 minor products, ~4% in monkey microsomes); HLM `CLint` **14.45–22.0 mL/min/g**; **<1% unchanged in urine** (UGT/human mass-balance unpublished) | `PMID:7731021` (`CHEMBL1128597`); `CHEMBL3301361`; `CHEMBL1833869`; `DB05105` |
| **Direct CYP Inhibition / TDI** | `CYP1A2/2C9/2C19 IC50 > 10 µM`; `CYP2D6` **1.26 µM**; `CYP3A4` **6.31 µM**; TDI **>50.1 µM** (all 5) | `CHEMBL1833869` (`PMID:21907579`) |
| **Clinical CYP3A4 Induction** | **Oral midazolam** (400 mg TID × 15): `Cmax` **−24%**, oral `CL` **+53%** (persists **≥6 d** post-dose). **IV midazolam** (×16): `AUC` **−28%**, systemic `CL` **+39%**. **Ethinyl estradiol** `AUC` **−34%**. Hepatocytes: `1.7×` (1 µM), `2.7×` (10 µM) vs rifampicin `6.6×`. | `PMID:16467135`; `PMID:16397289`; `PMID:12802751`; `PMID:31881489` |
| **Human CSF / BBB (Direct)** | AD Month 9 mean **CSF = 6.58 ng/mL (17.25 nM, 0.0173 µM)** vs plasma trough 2,315.6 ng/mL → **`CSF/plasma_total = 0.00284` (0.28%)**; `CSF/plasma_u ≈ 2.2` (`fu=0.0013`) or `2.8` (`fu=0.001`) | `PMID:34189413` (`PMC8203284`) |
| **Tissue Partitioning (`[14C]` rat, 2 h PO)** | Total radioactivity: **liver 6.1–17.5**, **nasal 4.2**, **brain 2.8**, **plasma 0.7 mg/L** (`Kp,total,brain = 4.0×`) — reflects lipid partitioning, *not* free `Kp,uu` | `PMC105923`; `PMC8203284` |

**Mechanistic note on CYP3A4 induction:** `CHEMBL1833869` (`PMID:21907579`) reports potent hPXR (`NR1I2`, `CHEMBL3401`) agonism (**EC50 = 251.2 nM, Emax = 88%**; adult total `Cmax / EC50 = 35.5×`, though unbound `Cmax,u / EC50 = 0.046×`), whereas Lane et al. (`PMID:37327878` / `PMC10527014`) found no hPXR agonism in their assay and noted HLM CYP3A4 catalytic autoactivation at high concentrations. Notably, pleconaril is also a **false-negative outlier** in uncorrected FDA/EMA `R3` static induction models due to nonspecific binding (NSB factor `0.2`) and extreme PPB (`PMID:35344159` / `PMC9232448`).

---

## 4. Free-Concentration Arithmetic & 15-PGDH Target Engagement

Conversion: `C_total (nM) = C_total (ng/mL) × 1,000 / 381.35`. Free plasma peak: `Cmax,u = Cmax,total × fu` (primary experimental `fu = 0.0013`, `CHEMBL1833869`; sensitivity checks at `fu = 0.001` from `PMC8203284` and `fu = 0.01` upper bound from `PMC9232448`).

| Exposure Scenario | Total `Cmax` / `Ctrough` (ng/mL; nM) | `fu` | **Unbound Conc. (nM; µM)** | Ratio @ `IC50 = 100 nM` | Ratio @ `IC50 = 1 µM` | Ratio @ `IC50 = 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 200 mg oral soln, fasted (`PMID:9756781`) | 460; **1,206.2 nM** (1.21 µM) | 0.0013 | **1.57 nM** (0.0016 µM) | **0.016×** | **0.0016×** | **0.00016×** |
| 200 mg oral soln, fed (`PMID:9756781`) | 1,140; **2,989.4 nM** (2.99 µM) | 0.0013 | **3.89 nM** (0.0039 µM) | **0.039×** | **0.0039×** | **0.00039×** |
| Adult clinical low-end (`PMID:26407253`) | 800; **2,097.8 nM** (2.10 µM) | 0.0013 | **2.73 nM** (0.0027 µM) | **0.027×** | **0.0027×** | **0.00027×** |
| **Adult clinical high-end (`PMID:26407253`)** | **3,400; 8,915.7 nM (8.92 µM)** | **0.0013** | **11.59 nM (0.0116 µM)** | **0.116×** | **0.0116×** | **0.00116×** |
| Adult high-end (Apovir PPB, sensitivity) | 3,400; 8,915.7 nM (8.92 µM) | 0.0010 | **8.92 nM** (0.0089 µM) | **0.089×** | **0.0089×** | **0.00089×** |
| Adult high-end (99% PPB upper bound) | 3,400; 8,915.7 nM (8.92 µM) | 0.0100 | **89.16 nM** (0.0892 µM) | **0.892×** | **0.0892×** | **0.00892×** |
| Elderly AD M9 trough (`PMID:34189413`) | 2,315.6; **6,072.1 nM** (6.07 µM) | 0.0013 | **7.89 nM** (0.0079 µM) | **0.079×** | **0.0079×** | **0.00079×** |
| **Elderly AD M9 CSF (`PMID:34189413`)** | **6.58; 17.25 nM (0.0173 µM)** | 1.0 (CSF) | **17.25 nM (0.0173 µM)** | **0.173×** | **0.0173×** | **0.00173×** |
| *Neonate ss median / max (`PMID:26407253`)* | 836 / 2,408; 2,192 / 6,314 nM | 0.0013 | 2.85 / 8.21 nM | 0.029 / 0.082× | 0.0029 / 0.0082× | 0.0003 / 0.0008× |

**Interpretation:** Even at peak adult clinical plasma exposure (**3,400 ng/mL**), **unbound `Cmax,u` is only 11.59 nM** (and direct CSF at 9 months in AD is **17.25 nM**). Target engagement would exceed `1× IC50` **only** if pleconaril inhibited 15-PGDH with single-digit nanomolar potency comparable to the purpose-built inhibitor `SW033291` (`IC50 = 2.2 nM`; `11.59 / 2.2 = 5.27×`). At any realistic virtual-screen repurposing potency (`100 nM–10 µM`), fractional occupancy is negligible (**<1% at 1 µM**, **<11% at 100 nM**).

---

## 5. Aging, Inflammation & Chronic Clinical Trials Assessment

No ClinicalTrials.gov study tests pleconaril for longevity, sarcopenia, frailty, fibrosis, or 15-PGDH/PGE2 modulation. The three registered trials (`NCT04838145`, `NCT00394914`, `NCT00031512`) are all completed Phase 2 antiviral trials; notably, two chronic trials explored **age-related/autoimmune inflammation** with combination ribavirin:

- **Apovir Alzheimer's Disease Phase IIa (EudraCT `2013-002126-23`, *n* = 69, ages 60–85, 9 months; `PMID:34189413` / `PMC8203284`):** Primary ADAS-cog endpoint **not met** (*p* = 0.1809; inconclusive due to high attrition). AE-driven discontinuation was **12/35 (34.4% reported)** on Apovir vs **3/34 (8.8%)** placebo; severe AEs **17.1% vs 5.9%**. Dominant toxicities (decreased Hb 45.7% vs 5.9%, fatigue 34.3% vs 17.6%, weight loss 22.9% vs 2.9%) largely reflect ribavirin, while GI events (diarrhea 25.7% vs 11.8%, nausea 17.1% vs 8.8%) overlap pleconaril. Crucially, the sponsor cut pleconaril to 600 mg/d partly because **3 ALS patients on named-patient high-dose pleconaril combos developed deep venous thrombosis (DVT)** — notable alongside the Phase 3 platelet (+15 × 10³/mm³, *p* < 0.001) and nonfasting cholesterol (+5 mg/dL) bumps (`PMID:12802751`).
- **DiViD Type 1 Diabetes (`NCT04838145`, *n* = 96, 6–15 y, 26 wk; `PMID:37789144`, `39804800`):** Met 12-month stimulated C-peptide AUC endpoint (*p* = 0.037, 0 SAEs, 2/47 withdrawals), demonstrating acceptable 6-month pediatric tolerability, **but efficacy was lost at Years 2 and 3** (`PMID:39804800`).
- **Asthma/RV (`NCT00394914`, *n* = 311, 2007):** Intranasal `SCH 900819`, 0 SAEs, no efficacy posted.
- **Acute Enteroviral Sepsis (`NCT00031512`, *n* = 61 neonates; `PMID:26407253`):** Day-5 primary culture endpoint negative; 2-month ITT mortality lower (23% vs 44%, *p* = 0.02; EV-confirmed *p* = 0.26).

---

## 6. Final Verdict & Translational Recommendation

**Verdict: `PK_LOW_EXPOSURE`**

1. **Primary blocker (Quantitative Free Exposure):** Because of extreme human plasma protein binding (**99.87–99.9%**, `fu = 0.001–0.0013`), adult peak unbound concentration (`Cmax,u`) is only **1.57–11.59 nM** (and direct CSF at 9-month steady/accumulating dosing in elderly AD is **17.25 nM**). Target-engagement ratios fail across `100 nM` (**0.016–0.12×**), `1 µM` (**0.0016–0.012×**), and `10 µM` (**0.00016–0.0012×**). Pleconaril is **inactive/untested** against 15-PGDH (`0` ChEMBL assays).
2. **Secondary co-blocker (Regulatory/Chronic Safety):** FDA NDA non-approval due to clinically meaningful **CYP3A4 induction** (−28% to −53% exposure of midazolam/ethinyl estradiol; major polypharmacy risk in older adults for statins, DOACs, CCBs), **unexpected 9-month plasma accumulation** (1,363 → 2,316 ng/mL), and **3 historical named-patient DVT events** on high-dose combos make chronic off-label geroscience dosing inadvisable.
3. **Actionable Next Step:** Deprioritize pleconaril itself. Only pursue the scaffold if **biochemical recombinant 15-PGDH assay (`P15428`)** demonstrates `IC50 ≤ 10 nM`, paired with polar medicinal-chemistry optimization (cf. isoxazole-3-carboxamide analogs `10g` / `11526092`, `PMID:31881489`, `PMID:37327878`) to lower ALogP/PPB and eliminate CYP3A4 induction.