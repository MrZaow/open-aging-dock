<!-- task_key=red_team_audit:nlrp3_BROAD_00388 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Translational Audit: Apafant (`BROAD_00388`) → NLRP3 (`CHEMBL1741208`)

**Verdict: `DOWNGRADE_RISK`** *(overturning `prior_verdict: UNCERTAIN_NEEDS_DATA`)*
**Molecule:** Apafant (`WEB 2086`, `DE-081`, `CHEMBL280164`, CAS `105219-56-5`) — `C22H22ClN5O2S`, MW `455.97`, cLogP `3.43`, TPSA `72.61 Å²`, HBD `0`, HBA `7`, RotB `4`, QED `0.60`, Ro5 violations `0`
**Target:** NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`) — `0 / 2,478` ChEMBL records for `CHEMBL280164`
**In Silico Pose:** Consensus `-10.011 kcal/mol`, MD `STABLE_BINDER` (RMSD `1.638 Å`, interaction `-40.59 kcal/mol`), `max_tanimoto = 0.1939`

## 1. Critique of `prior_verdict` & `prior_reason`

`prior_reason` understates the negative experimental record and misstates clinical stage:

1. **Missed direct cellular disproof (`PMID:31558613`):** Beyond `PMID:40204506` (`10 µM` in human hNECs), Deng et al. (*J Exp Med* 2019; `PMC6888982`, `DOI:10.1084/jem.20190111`) directly dosed LPS-primed WT murine BMDMs with **WEB-2086 at `10, 50, and 100 µM` (`100,000 nM`)** + `25 µM` PAF (3 h). Apafant produced **no blockade** of canonical NLRP3–NEK7 assembly or IL-1β release, whereas MCC950 inhibited potently (`50–5,000 nM`). This constitutes dual-species phenotypic failure at concentrations far above clinically achievable unbound plasma peaks.
2. **Stage discrepancy (`Phase 3` unverified):** ChEMBL (`CHEMBL280164`) lists `max_phase = 2.0` (`therapeutic_flag = False`, `withdrawn_flag = False`), and **ClinicalTrials.gov returns `0` studies** for `apafant OR "WEB 2086" OR "WEB-2086" OR "DE-081"`. Oral asthma failed steroid-sparing in randomized Phase II (`40 mg t.i.d. × 12 wk`, n=68 entered, `PMID:8173754`); Santen discontinued ophthalmic `DE-081` in Phase II allergic conjunctivitis (late 2003).
3. **Hidden liabilities omitted:** Eurofins Cerep SafetyScreen44 (`CHEMBL5463721`, `DOI:10.6019/CHEMBL5463721`, `10 µM`) flags **88% displacement of rat-brain central benzodiazepine (`[3H]flunitrazepam`) binding (`12% Ctrl`, est. `IC50 ≈ 1.36 µM`)** and **53% COX-2 inhibition (`47% Ctrl`, est. `IC50 ≈ 8.87 µM`)**. Moreover, P-gp (`ABCB1`) efflux impairs **intracellular accumulation in human PBMCs/lymphocytes** (`PMID:36724603`), the effector compartment for cytosolic NLRP3.

## 2. Structural & SAR Red-Team Analysis

Predicted contacts (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, ILE574_A, MET408_A, PHE575_A, THR439_A`) map to the canonical MCC950/CRID3 allosteric NACHT cavity (`PDB:7PZC`, `7ALV`, `8ETR`). However:

- **Missing charge/H-bond anchor:** Nanomolar NLRP3 inhibitors such as CRID3/MCC950 (`CHEMBL3183703`, HMDM `IC50 = 5.0–8.1 nM`, `pChEMBL 8.09–8.30`) rely on an **acidic sulfonylurea/acylsulfamide warhead (`HBD ≥ 2`)** forming a directional salt-bridge/bidentate H-bond network to **`ARG578` (HD2)** and **Walker A (`ALA227/ALA228`) backbone NHs**. Apafant is a **neutral, rigid thienotriazolodiazepine (`0 HBD`)** with a tertiary morpholinyl-propanamide—capable of hydrophobic packing (`ILE411/PHE575/MET408`) and passive H-bond acceptance that inflate docking/MD energies, but lacking the polar anchor driving high-affinity closure.
- **Scaffold provenance & BET check:** Derived from **brotizolam** (`CHEMBL32479`, PAFR `IC50 = 300 nM`). Low `max_tanimoto` (`0.1939`) reflects a GPCR scaffold hop, not NLRP3 pharmacophore fit. Because thienotriazolodiazepines resemble BET inhibitors, EUbOPEN DSF data (`CHEMBL5308504`) usefully confirm **no BRD4 (`CHEMBL1163125`) binding** (`ΔTm = -0.19 °C`) and clean DNA glycosylase screening (`CHEMBL5665443`).
- **Residual uncertainty:** Neither `PMID:31558613` nor `PMID:40204506` ran nigericin/ATP triggers or cell-free human NLRP3-NACHT binding/ATPase assays; murine-vs-human pocket differences exist. Yet even hypothetical weak (`10–50 µM`) binding fails exposure margins below.

## 3. Human PK, Free-Concentration (`Cmax,u`), & Margin Math

Healthy-volunteer PK/PD (`PMID:1646613`, n=101; single PO `1.25–400 mg`, `100 mg t.i.d. × 7d`, IV `0.5–50 mg`, linear RIA PK) reports: **`tmax = 1–2 h`**, **`PPB ≈ 60%` (`fu ≈ 0.40`)**, **`Vd = 28 L`**, **`~44%` of oral dose excreted in urine**, and **`CL_renal = 192 mL/min` (`11.52 L/h`)** with no accumulation in normal renal function. *(Exact RIA `Cmax`/`t1/2` table is paywalled; bounds below are **1-compartment Bateman estimates** assuming `fe,oral = F × fe,IV = 0.44` and `tmax = 1.5 h`. Because the abstract states "excreted in the urine" without confirming parent-only fraction, `%F ≥ 44%` may overestimate true parent `%F` if metabolites contribute.)*

**Renal secretion flag:** `CL_renal (192 mL/min)` is **`3.84×` passive `GFR × fu` (`125 × 0.40 = 50 mL/min`)**, indicating **active tubular secretion**. Across `F = 0.44–1.00`, `CL_tot = 11.5–26.2 L/h` gives **`t1/2 ≈ 0.74–1.68 h`**, explaining `t.i.d.` dosing and absence of accumulation.

| Oral Regimen | `%F` | Est. `t1/2` (h) | Est. `Cmax,tot` (ng/mL / µM) | Est. `Cmax,u` (nM) | `Cav,ss,u` t.i.d. (nM)† | vs PAFR `Ki` (`9.9 nM`) | vs NLRP3 `>10 µM`* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **40 mg t.i.d.** (`PMID:8173754`) | 44–100% | 0.74–1.68 | 339–373 / 0.74–0.82 | **297–327** | 168 | **30–33×** | **≤ 0.033×** |
| **100 mg t.i.d.** (`PMID:2920502`) | 44–100% | 0.74–1.68 | 848–933 / 1.86–2.05 | **744–818** | 419 | **75–83×** | **≤ 0.082×** |
| **400 mg single** (`PMID:1646613`) | 44–100% | 0.74–1.68 | 3,391–3,731 / 7.44–8.18 | **2,975–3,273** | N/A | **301–331×** | **≤ 0.327×** |

*†`Cav,ss,u = (0.44·Dose·fu)/(CL_renal·8 h)`, independent of `%F` when `fe,oral = 0.44`. \*`PMID:40204506` inactive at `10 µM` in human hNECs; matching `10 µM` unbound would require **`~1.2–1.4 g/dose` (`>3.6 g/d`)**, and **`>12 g/dose`** for murine `>100 µM` (`PMID:31558613`).*

**Inverted selectivity vs. primary pharmacology:** Full ex vivo platelet blockade occurs at `≥20 mg PO` (`PMID:1646613`; `87–100%` at `5–90 mg`, lasting `10–12 h`, `PMID:3181277`). Human potency spans `Ki = 9.9 nM` (`CHEMBL5463730`), binding `IC50 = 50–94 nM` (`CHEMBL1126425`, `CHEMBL1131622`), platelet aggregation `IC50 = 40–170 nM` (`CHEMBL1125750`, `CHEMBL5463731`), and neutrophil aggregation `IC50 = 360 nM` (`CHEMBL5463732`)—**`>1,000×` more potent** on PAFR than any putative `≥10 µM` NLRP3 activity.

## 4. Safety, Off-Targets, Efflux, & FTO Assessment

- **Unmasked BZD CNS liability (`CHEMBL5463750`):** Rat-brain `[3H]flunitrazepam` binding dropped to **`12.0% Ctrl` @ `10 µM`** (`Active`, est. `IC50 ≈ 1.36 µM`, Hill = 1). Prior claims of CNS-sparing separation (`PMID:1668111`) likely reflect **P-gp BBB exclusion**, *not* clean BZD selectivity. Any CNS-bypass formulation or efflux-removing analog risks acute sedation/ataxia/cognitive harm in aging patients.
- **COX-2 & CYP3A4:** `CHEMBL5463737` shows **COX-2 `47.0% Ctrl` @ `10 µM`** (est. `IC50 ≈ 8.87 µM`; `COX-1 = 96.0% Ctrl`), introducing chronic CV/renal risk at high exposure and confounding cellular anti-inflammatory screens `≥10 µM`. PubChem qHTS (`CHEMBL1201862`) flags **`CYP3A4` (`CHEMBL340`) at `7.94 µM`** (`pChEMBL 5.10`) and `ALOX15` at `31.6 µM`. `hERG` `[3H]dofetilide` binding (`CHEMBL5463762`) is clean (`105% Ctrl @ 10 µM`), though patch-clamp `IC50` is unverified; ~40 remaining SafetyScreen44 assays read `86–114% Ctrl` (`LCK 123%`).
- **Chronic tox, DILI & bleeding:** No ChEMBL drug warnings or DILI reports appear; `100 mg t.i.d. × 7d` (`PMID:2920502`) and `40 mg t.i.d. × 12 wk` (`PMID:8173754`) were tolerable without major bleeding. However, **chronic GLP tox (>12 wk), high-dose DILI safety, and CKD/elderly PK** (given `3.84× GFR·fu` active renal secretion) are absent. IncuCyte `10 µM` data (`CHEMBL5303304`, `CHEMBL5058564`) are largely benign at 12–24 h (`0.58–0.99`; negative `t=0 h` outliers `-0.56`/`-0.81` reflect normalization noise vs `6.08` DMSO control).
- **Dual P-gp efflux (`BBB` + `PBMCs`):** Caco-2 `B→A / A→B` ratio is **`9×`** (`<10 µM`, `PMID:12128165`); MDCK-MDR1 `Papp = 3.0 × 10⁻⁶ cm/s` @ `1 µM` (`CHEMBL5500420`, `PMID:38949964`); in vivo BPR rises **`8×` in `Mdr1a` KO rats** (`9.5×` dKO, `7.3×` zosuquidar, unchanged in `Bcrp` KO; `PMID:25053619`) and **`~10×` in `mdr1a(-/-)` mice** (`PMID:12128165`). Critically, **P-gp lowers intracellular apafant levels in human PBMCs** (`PMID:36724603`; RA treatment-resistant lymphocytes show `2×` higher P-gp; K562/Adr gain `≤1.4×` with P-gp blocker), eroding cytosolic NLRP3 engagement even peripherally. *(Note: dog BBB `Kp,brain` did not track inter-individual P-gp levels linearly, `PMID:39921770`.)*
- **Delivery & IP/FTO:** Adequate oral absorption means formulation cannot rescue a potency/selectivity deficit; only local ocular drops (`0.1%`, `PMID:12964956`, `15286429`, `41873899`) suit PAFR-driven eye disease. Original CoM patents (`EP0176927`, 1980s) are expired—no IP moat—whereas dedicated non-PAFR NLRP3 candidates (e.g., dapansutrile `CHEMBL3989943`, Phase 2) avoid these liabilities.

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **NLRP3 Validation** | Inactive @ `10 µM` (human hNECs) & `10–100 µM` (mouse BMDMs); `0` ChEMBL NLRP3 rows | **CRITICAL** | `PMID:40204506`; `PMID:31558613`; `CHEMBL1741208` |
| **Exposure Margin** | Est. `Cmax,u` `0.30–0.82 µM` (`40–100 mg` PO); `≤0.08×` vs `>10 µM`; `t1/2 ~0.7–1.7 h` | **HIGH** | `PMID:1646613` (model); `PMID:8173754` |
| **Primary Pharm.** | PAFR `Ki = 9.9 nM` (`>1,000×` stronger than putative `≥10 µM` NLRP3 effect) | **HIGH** | `CHEMBL5463730`; `CHEMBL1125750`; `PMID:3181277` |
| **CNS Off-Target (BZD)** | `88%` rat `[3H]flunitrazepam` inhibition @ `10 µM` (`12% Ctrl`, est. `IC50 ~1.4 µM`) | **HIGH** | `CHEMBL5463750` (`DOI:10.6019/CHEMBL5463721`) |
| **Dual P-gp Efflux** | `8–10×` BBB efflux (`Caco-2 ER 9×`); lowers intracellular PBMC exposure; non-BCRP | **HIGH** | `PMID:25053619`; `PMID:12128165`; `PMID:36724603` |
| **COX-2 / CYP3A4** | COX-2 `47% Ctrl @ 10 µM` (COX-1 `96%`); qHTS CYP3A4 `7.94 µM` | **MEDIUM** | `CHEMBL5463737`; `CHEMBL1201862` (`CHEMBL340`) |
| **Stage / FTO** | Discontinued Phase II (not verified Phase 3); `0` CT.gov trials; `EP0176927` expired | **MEDIUM** | `CHEMBL280164`; `PMID:8173754`; CT.gov v2 |
| **Renal PK (Aging)** | `CL_renal = 192 mL/min` (`3.84× GFR·fu`); active secretion risks CKD accumulation | **MEDIUM** | `PMID:1646613` |
| **hERG / BET / Cytotox** | `hERG` binding `105% Ctrl`; BRD4 `ΔTm -0.19 °C`; IncuCyte 12–24 h benign | **LOW** | `CHEMBL5463762`; `CHEMBL5308504`; `CHEMBL5303304` |

## 6. Recommendation & Minimal Falsification Gate

**Deprioritize (`DOWNGRADE_RISK`)**—do not advance apafant for systemic or CNS NLRP3 repurposing. Only if preserving the docking scaffold for med-chem exploration, run one gate before retiring it: (1) cell-free human NLRP3-NACHT DSF/SPR (`±ADP`, MCC950 control) and (2) human THP-1/HMDM **nigericin/ATP** IL-1β IC50 (`0.1–30 µM`) **`± zosuquidar` (P-gp blocker)** with LDH control. Reopen only if direct `IC50 < 0.5 µM` (still facing `9.9 nM` PAFR and BZD selectivity barriers).