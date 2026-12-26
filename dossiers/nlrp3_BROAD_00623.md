# Tier 1 Primary Audit: Belotecan (`BROAD_00623`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Verdict & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging indications).
- **Summary:** Despite favorable *in silico* NLRP3 docking/MD (`-9.269 kcal/mol`, `STABLE_BINDER`, RMSD `1.282 Å`, interaction `-37.6 kcal/mol`, Tanimoto `0.1915`), belotecan is a **cytotoxic DNA topoisomerase I (TOP1) poison and G-quadruplex (G4) stabilizer** approved in South Korea as IV oncology chemotherapy (`Camtobell Inj.`, Chong Kun Dang, `2003-10-22`; `PMID:39386268`). There is **zero experimental NLRP3 inhibition data**. At clinical IV doses (`0.50 mg/m²/d × 4–5 d q3w`), plasma exposure exceeds nanomolar cytotoxicity (`IC50 = 1.2–2.4 nM`), driving severe Gr3/4 myelosuppression, sepsis deaths, organ atrophy at `0.4×` HED, and teratogenicity at `≤1×` HED.

## 2. Identity, Regulatory Status & Access

| Property | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes** | Belotecan (`CKD-602`, `Camtobell Inj.`); HCl salt (`CKD-602 HCl`) | `CHEMBL2111084`, `CHEMBL2107315`, `PMID:39386268` |
| **CAS No.** | **`256411-32-2`** (base) / **`213819-48-8`** (HCl) | NCI Cactus; Wikidata `Q4884574`; `PMID:12785124` |
| **IDs / InChIKey** | PubChem CID `6456014`*; DrugBank `DB12459`; UNII `27Z82M2G1N`; `LNHWXBUNXOXMRL-VWLOTQADSA-N` | Wikidata `Q4884574` (*PubChem API HTTP 429); ChEMBL |
| **Formula / MW** | `C25H27N3O4` (`433.51 g/mol`) / HCl: `C25H28ClN3O4` (`469.97 g/mol`) | `CHEMBL2111084` / `CHEMBL2107315` |
| **SMILES** | `CC[C@@]1(O)C(=O)OCc2c1cc1n(c2=O)Cc2c-1nc1ccccc1c2CCNC(C)C` | Exact match: task & `CHEMBL2111084` |
| **Physicochem** | `ALogP 2.62`, `TPSA 93.45 Å²`, `HBD 2`, `HBA 7`, `RotB 5`, `0 Ro5 viol.`, `QED 0.470`, aq. sol. `8.22 mg/mL` (HCl), `pKa 2.32/9.15` | `CHEMBL2111084`; `PMID:12052706` |
| **Regulatory** | **MFDS/KFDA approved** (S. Korea, `2003-10-22`, IV Rx for SCLC/ovarian). **NOT FDA-approved** (OpenFDA 404; ChEMBL `max_phase=3.0`). Belotecan-derivative payload `KL610023` (`T030`) powers anti-TROP2 ADC `sac-TMT` (`SKB264`/`MK-2870`). | `PMID:39386268`; OpenFDA; `PMID:36620535`; `PMID:40481574` |
| **Commercial / OTC** | **Rx-only IV cytotoxic.** Not OTC, no oral product, no cheap oral generic. Research-grade library supply only; specific vendor SKUs/prices not verified via API. | ClinicalTrials.gov; `PMID:39386268` |

## 3. Target Novelty & ChEMBL Pharmacology (`NLRP3`, UniProt `Q96P20`)

- **Novelty Check:** **0 PubMed hits** for `belotecan`/`CKD-602` + NLRP3/inflammasome/pyroptosis; **0 ChEMBL NLRP3 bioactivities** (`CHEMBL1741208`, which holds `312` potent hits with `pChEMBL ≥ 7`, e.g., `CHEMBL3183703`, `IC50 = 5–8 nM`). Two broad EuropePMC hits (`PMID:33513721`, `PMID:29383142`) are oncology synergy studies with no NLRP3 data. **0 geroscience/senolytic papers.**
- **Docking Contacts (unvalidated):** `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET661_A, PHE575_A, PHE579_A, PRO352_A, THR439_A` (10 contacts, 3 polar; conf1 `-9.968`, conf2 `-8.570`, consensus `-9.269 kcal/mol`).

| Target / Cell Line | Identifier | Measured Potency | Role / Implication |
| :--- | :--- | :--- | :--- |
| **NLRP3 (`Q96P20`)** | `CHEMBL1741208` | **No wet-lab data** (docking ≈ naive `Kd 160.6 nM` at 298.15 K*) | *Theoretical only; not ΔGexp |
| **DNA Topoisomerase I** | `CHEMBL1781`; `PMID:9875499` | nM cleavable-complex poison (`~3×` topotecan; `>` CPT) | Primary cytotoxic MoA (DSBs, G2/M arrest) |
| **G4 DNA / RNA** | `CHEMBL5209894`, `6066606` (`PMID:39793440`) | `ΔTm1/2`: NRAS G4 `16.2 °C`, c-Myc `15.9 °C`, YY1 `12.7 °C`, HER2 `7.5 °C`; RNA NRAS `14.7 °C`; `Ka = 2.3×10^5 M^-1` | Off-target nucleic-acid binding / c-MYC suppression |
| **Breast Cancer** | `CHEMBL387`/`613834`/`400` (`CHEMBL6153050`) | `IC50`: **MCF7 `1.2 nM`**, **SK-BR-3 `2.0 nM`**, **MDA-MB-231 `2.4 nM`** (`IC25 0.5–1.4 nM`) | Extreme cytotoxicity (`67–134×` below naive `Kd`) |
| **Glioma (48 h)** | `PMID:19424618` | `IC50`: LN229 `9.07`, U251 `14.57`, U343 `29.13`, U87 `84.66 nM` | Broad CNS tumor cytotoxicity |
| **OSCC (72 h)** | `PMID:25435947` | `IC50`: YD-38 `0.05` (`115 nM`), YD-9 `0.18` (`415 nM`), YD-8 `2.4 µg/mL` (`5,536 nM`) | G2/M arrest & apoptosis; HT-29 `C^n·T` (`n=0.481`, `PMID:12433211`) |
| **SARS-CoV-2** | `CHEMBL4303835` (`CHEMBL4651402`) | `IC50 > 20,000 nM` | Inactive |

**Close-Analog Inflammasome SAR Paradox:** No direct NLRP3 NACHT binding is shown for camptothecins. Indirectly, TOP1 poisons act bidirectionally: **(a)** suppressing Pol II transcription of inflammatory genes/lethal sepsis (`PMID:27127234`, *Science* 2016) and attenuating SCI pyroptosis/NLRP3 with CPT (`PMID:35579890`) or topotecan (`PMID:35851945`); vs. **(b)** **activating** NOX-2/ROS IL-1β/IL-18 mucositis (`PMID:24952429`), exosomal dsDNA **AIM2 inflammasome** (`PMID:28409562`), and colonic **NLRP3** diarrhea with irinotecan/SN-38 (`PMID:31813002`). Thus, mechanism-based inflammaging benefit is non-selective and risks pro-inflammatory injury.

## 4. Human PK, Oral Delivery & Free-Concentration (`Cmax,u`) Math

| PK / ADME Metric | Verified Finding | Source |
| :--- | :--- | :--- |
| **Clinical IV Dose** | `0.50 mg/m²/d` (30-min IV) d1–4/5 q3w (`0.3–0.5` w/ cisplatin) | `PMID:17947485`; `NCT00826644`; `NCT01497873` |
| **Oral `%F` / Efflux** | **Poor: `11.4%`** (vs `32.0%` topotecan); boosted to **`61.5%`** by CsA `40 mg/kg` (P-gp/BCRP/MRP2 efflux + low passive perm.) | Rat, 5 mg/kg PO (`PMID:18654741`) |
| **Hydrolysis / Metab.** | Rapid reversible pH-dependent **E-ring lactone ↔ inactive carboxylate** hydrolysis; albumin sequesters carboxylate. Direct human CYP/UGT metrics absent in retrieved abstracts. | `PMID:12052706`; `PMID:31227499` |
| **Human `CL` / `t1/2`** | **`CL = 5.78 ± 1.32 L/h`**, **`t1/2 = 8.55 ± 2.12 h`** (`ke ≈ 0.0811 h^-1`; 1-comp `Vd ≈ 71.3 L`) | Human Phase I IV, n=17 (`PMID:17947485`) |
| **Excretion** | Human renal **`fe = 37.36 ± 5.55%`** (OAT1/BCRP, `PMID:19552531`); rat biliary `28.29%` (MRP2, ↓`19.96%` w/ probenecid, `PMID:18087819`). | `PMID:17947485`; Rat |
| **Protein Binding (`fu`)** | **Exact human `fu` unavailable** in public APIs/abstracts; sensitivity tested across `fu = 0.05–1.00`. | Flagged gap |
| **CNS / BBB** | Active P-gp/BCRP/MRP2 efflux limits BBB entry; U87MG mouse glioma needed `40–60 mg/kg` q4d×4 (`PMID:22154203`). | Preclinical; no human CSF PK |
| **Liposomal `S-CKD602`** | IV MTD `2.1 mg/m²` q3w (`NCT00177281`); 1–2 wk circulation, 2.7× higher AUC in ≥60 yr (`P=0.02`), saturable RES clearance. | `PMID:19190127`; `PMID:19675541`; `PMID:21233302` |

**Explicit `Cmax,u` vs. Potency Math (`MW = 433.51`, `BSA = 1.73 m²`, `Dose = 0.865 mg` IV / 30 min, `CL = 5.78 L/h`, `t1/2 = 8.55 h`):**
- **Exact `AUC0–∞`:** `0.865 mg / 5.78 L/h =` **`149.7 ng·h/mL` (`345.2 nM·h`)**; 24-h `Cavg = 6.24 ng/mL` (`14.4 nM`).
- **1-comp IV `Cmax` lower bound:** `(1,730 µg/h ÷ 5.78 L/h) × (1 − e^(−0.0811×0.5)) =` **`11.89 ng/mL` (`27.4 nM`)**. *(True 2-comp peaks are higher; Phase I HPLC validated range: `0.2–400 ng/mL`, `PMID:12504179`. Pig RIPAC `PMID:39575997` shows an anomalous abstract unit mismatch—`Cmax 905 ng/mL` vs `AUC 2,260 pg·h/mL`—and is excluded.)*
- **`fu` Sensitivity (`Cmax,u` vs. naive dock `Kd 160.6 nM` vs. MCF7 `IC50 1.2 nM`):**
  - `fu=1.00`: `27.4 nM` (`0.17× Kd` | **`22.9× IC50`**); `fu=0.30`: `8.2 nM` (`0.05×` | **`6.9×`**); `fu=0.10`: `2.7 nM` (`0.02×` | **`2.3×`**); `fu=0.05`: `1.4 nM` (`0.01×` | **`1.1×`**).
- **Hypothetical PO (`0.865 mg`, rat `F=11.4%`):** `AUC ≈ 17.1 ng·h/mL` (`39.4 nM·h`). Phytosome/liposomal/sublingual reformulation **cannot** rescue a **negative therapeutic index** (`IC50,cytotox` ≪ putative `Kd,NLRP3`).

## 5. Clinical & Preclinical Safety Summary

| Domain | Verified Risk Profile | Source |
| :--- | :--- | :--- |
| **Myelosuppression (DLT)** | **Phase III (`NCT00826644`, BP vs EP, n=70):** Gr3/4 neutropenia **`77.1%`**, leukopenia **`60.0%`**, thrombocytopenia **`54.3%`** (`p<0.001`), anemia **`34.3%`** (`p=0.003`), febrile neutropenia **`15.7%`**. **Phase 2b (`NCT01497873`, mono, n=80):** Gr3/4 neutropenia **`68%`**, thrombocytopenia **`36%`**, anemia **`28%`**, FN **`5%`**, SAEs `38–45%`. Other Ph II: Gr3/4 neutropenia **`80.8%–100%`**, FN up to **`39.0%`**. | `PMID:27566413` (`PMC5002146`); `PMID:33191408` (`PMC7884704`); `PMID:18405948`; `PMID:23510628`; `PMID:23918044`; `PMID:20832894` |
| **Fatalities / ADC** | Sepsis/pneumonia deaths: **4 deaths** (`PMID:23510628`), **1 TRD** each (`PMID:21355002`, `PMID:20138389`). Even ADC `sac-TMT` (`KL610023`) caused **`63.1%` Gr3/4 TRAEs** & 1 fatal MODS. | `PMID:23510628`; `PMID:21355002`; `PMID:20138389`; `PMID:42806387` |
| **4-wk IV Organ Tox** | **Dog:** `0.01 mg/kg/d` (**HED `0.20 mg/m²/d` = `0.4×` clinical daily dose**) caused WBC/RBC/Hb drop, **marrow, spleen, thymus & lymph node atrophy**; continuous IV increased mortality. **Rat:** marrow atrophy/fibrosis & thymic/splenic atrophy. | `PMID:15778009`; `PMID:20600456`; `PMID:15546689` |
| **Repro / Teratogenicity** | **Rat:** teratogenic at `80 µg/kg/d` (**HED `0.48 mg/m²/d` ≈ `0.96×` clinical**)—anophthalmia, agnathia, dilated ventricle, rib/vertebral fusion; F1/F2 anomalies (`51 µg/kg/d`); fetal death (`42 µg/kg/d`). **Rabbit:** abortions & maternal deaths at `48–96 µg/kg/d`. | `PMID:15808800`; `PMID:15720034`; `PMID:16814440`; `PMID:16896929` |
| **Genotox / DILI / CV** | Direct DSB/γ-H2AX clastogen (`PMID:39793440`, `33513721`). No hERG IC50 retrieved; rat/dog safety pharm: no CV effect `≤1 mg/kg` IV (`PMID:12785124`). Gr4/5 liver enzymes `0.5%`, Gr4/5 lung infection `3.2%`, Gr3/4 diarrhea `1–2.9%`. | `PMID:12785124`; `PMID:28018128`; `PMID:27566413` |
| **DDIs / Labels** | **P-gp, BCRP, MRP2, OAT1** substrate (renal impairment or CsA/probenecid elevate exposure). ChEMBL `black_box_warning=0` only reflects lack of US FDA label, **not** safety. | `PMID:18654741`; `PMID:18087819`; `PMID:19552531` |

## 6. Recommendation
**Permanently reject and deprioritize `BROAD_00623` (belotecan) for NLRP3/aging.** Its camptothecin scaffold is inseparably tied to nanomolar TOP1/G4 DNA poisoning, lethal hematologic/reproductive toxicity at `≤1×` HED, efflux-limited oral bioavailability (`11.4%`), and unvalidated, potentially paradoxical inflammasome biology. Do not run wet-lab NLRP3 assays or pursue camptothecin analogs for inflammaging.