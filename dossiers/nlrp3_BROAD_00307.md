# Tier 1 Primary Audit: Amcinonide (`BROAD_00307`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(not suitable as `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` for systemic aging/inflammaging indications)*  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`)  
**Compound:** Amcinonide (`CHEMBL1200732`; CAS `51022-69-6`; UNII `423W026MA9`; ATC `D07AC11`)  
**Docking Summary:** Consensus `-9.597 kcal/mol` (`conf1`: `-9.303`, `conf2`: `-9.891`), `max_tanimoto = 0.1444`, QED `0.5897`, 12 contacts (5 polar)

---

## 1. Executive Summary

Amcinonide is a **high-potency (US Class II) fluorinated topical-only glucocorticoid** (`NR3C1` binding `AC50 = 16.0 nM`, `CHEMBL5291721` / `PMID:37468498`; microglial NO-release `IC50 = 3.38 nM`, `PMID:22551518`) originally approved by the FDA in **1979** (`NDA018116`, Cyclocort) solely for dermatologic use. Despite favorable rigid-docking energy in the NLRP3 NACHT allosteric cleft (`-9.597 kcal/mol`, overlapping 9/10 `PDB:7ALV` and 8/10 `PDB:7PZC` inhibitor contacts), **amcinonide fails translational repurposing on four decisive grounds**:

1. **Inverted Selectivity & Unacceptable Systemic Toxicity:** Predicted apparent `Kd` for NLRP3 (`92.3 nM` at 298.15 K; `172.8 nM` at 310.15 K) is **5.8–10.8× weaker than human GR (`NR3C1`) binding (`16.0 nM`)** and **27–51× weaker than cellular GR-mediated suppression (`3.38 nM`)**, guaranteeing severe HPA-axis suppression, Cushingoid toxicity, hyperglycemia, immunosuppression, tissue atrophy, and off-target `PGR` agonism (`AC50 = 212.0 nM`) at any systemic exposure approaching predicted NLRP3 occupancy.
2. **Paradoxical Target Biology (GR-Mediated NLRP3 Priming):** Glucocorticoids do **not** act as direct NLRP3 antagonists; instead, GR signaling **transcriptionally upregulates NLRP3 mRNA and protein** and sensitizes macrophages (`PMID:21940629`) and hippocampal microglia (`PMID:24485491`) to ATP/LPS-driven IL-1β release.
3. **Zero Oral Formulation or Human Oral PK:** Amcinonide has **no approved oral formulation**, **0 registered ClinicalTrials.gov studies**, and **no published human oral `%F`, `Cmax`, `fu`, or `t1/2`**. In rats, oral amcinonide is 10–18× *less* potent anti-inflammatorily than triamcinolone acetonide (`PMID:7206733`).
4. **Probable Hydrophobic Docking Artifact:** Lacking the anionic sulfonylurea clamp required to anchor `ARG578` in CRID3/MCC950 (`max_tanimoto = 0.1444`), amcinonide likely achieves high Vina-like scores via non-specific polycyclic steroid desolvation/packing.

---

## 2. Compound Identity, Physicochemistry & Commercial Access

| Property / Identifier | Verified Value | Source |
| :--- | :--- | :--- |
| **Canonical SMILES** | `CC(=O)OCC(=O)[C@@]12OC3(CCCC3)O[C@@H]1C[C@H]1[C@@H]3CCC4=CC(=O)C=C[C@]4(C)[C@@]3(F)[C@@H](O)C[C@@]12C` | ChEMBL `CHEMBL1200732` / Task |
| **Molecular Formula / MW** | `C28H35FO7` / `502.58 g/mol` | ChEMBL `CHEMBL1200732` |
| **ALogP / TPSA / RotB** | `3.52` / `99.13 Å²` / `3` | ChEMBL `CHEMBL1200732` |
| **HBD / HBA / Ro5 Violations** | `1` / `7` / `1` (`MW > 500`) | ChEMBL `CHEMBL1200732` |
| **Aromatic Rings / NP-likeness / QED** | `0` / `2.02` / `0.59` (`0.5897`) | ChEMBL `CHEMBL1200732` / Task |
| **CAS / UNII / ATC** | `51022-69-6` / `423W026MA9` / `D07AC11` | EuropePMC (`PMID:30000654`, `PMID:36349294`, `PMID:39198945`), OpenFDA, ChEMBL |
| **Chemical Class** | 9α-fluoro-11β-hydroxy-16α,17α-cyclopentylidenedioxy-21-acetoxy pregna-1,4-diene-3,20-dione | OpenFDA `ANDA076096` label |
| **PubChem API Note** | Automated lookup returned HTTP 429; properties cross-verified via ChEMBL | Direct API log |

### Regulatory & Lab/OTC Availability (OpenFDA Drugs@FDA & NDC)
- **Original brand (Cyclocort, Astellas — all Discontinued, non-safety Federal Register determination):** `NDA018116` (0.025%, 0.1% cream, approved `1979-10-18`), `NDA018498` (0.1% ointment, `1981-11-13`), `NDA019729` (0.1% lotion, `1988-06-13`).
- **Active US generic Rx topical products (`Prescription`, NOT OTC):** `ANDA076096` (Genus; 0.1% ointment, `2002-11-19`; NDC `73308-407`, Ayurax LLC, marketed `2023-05-01`), `ANDA076229` (Taro; 0.1% cream, `2002-05-31`; NDC `74157-006`, INA Pharmaceutics, marketed `2024-05-09`), `ANDA076329` (Solubiomix; 0.1% lotion, `2002-11-06`). Discontinued generics: `ANDA076065`, `ANDA076367` (NDC `51672-4060`).
- **Bulk API / Research Supply:** Commercially available as bulk ingredient (NDC `63592-0177`, Sicor de Mexico S.A. de C.V., marketed `2018-10-19`) and via chemical vendors as a generic research steroid; **not available OTC** and **no oral drug product exists**.

---

## 3. Target Novelty, Structural Audit & Glucocorticoid–NLRP3 Paradox

### Literature & Database Novelty Check
- **ChEMBL (`CHEMBL1741208`, human NLRP3):** **0** bioactivity records for amcinonide (`CHEMBL1200732`; 140 total ChEMBL activities across other targets).
- **PubMed (`[Title/Abstract]`):** **0** hits for `amcinonide AND (NLRP3 OR inflammasome OR pyroptosis)`.
- **EuropePMC (broad full-text):** 6 incidental hits (`PMID:41356191`, `PMID:39184354`, `PMID:36466169`, `PMID:36937929`, `PMID:39470172`, `PMID:34108969`) reflecting broad bioinformatics/repurposing lists or drug-delivery reviews—**no experimental claim of amcinonide binding or inhibiting NLRP3**.
- **ClinicalTrials.gov (`v2/studies`):** **0** studies matching `amcinonide`.
- **Recent repurposing papers (non-NLRP3):** Identified in an FDA-library screen against radioresistant colorectal cancer EMT via circRNF10/miR-296-5p/Snail (`PMID:42934868`, *Adv Sci* 2026) and *in silico* Zika NS5 / SARS-CoV-2 screens (`PMID:37188743`, *Sci Rep* 2023; `PMID:40263343`, *Sci Rep* 2025).

### Structural Verification of Docking Pose vs. Co-Crystal/Cryo-EM Structures
Per UniProt `Q96P20`, human NLRP3 spans Pyrin (`1–93`), FISNA (`140–210`), and NACHT (`220–536`), with C-terminal HD2/LRR surrounding the allosteric inhibitor cleft. Direct 4.5 Å heavy-atom contact calculation confirms:
- **`PDB:7ALV`** (2.835 Å X-ray, NACHT + ADP + NP3-146/`RM5`; Dekker et al., 2021, `PMID:34687713`, `DOI:10.1016/j.jmb.2021.167309`): **9/10** amcinonide residues (`ALA227_A`, `ALA228_A`, `ARG578_A`, `GLU629_A`, `ILE574_A`, `LEU628_A`, `PHE575_A`, `PRO352_A`, `SER626_A`) directly contact `RM5` (`ASP662_A` lies adjacent to `MET661_A`).
- **`PDB:7PZC`** (3.9 Å cryo-EM, full-length decamer + ADP + CRID3/MCC950/`8GI`; Hochheiser et al., 2022, `PMID:35114687`, `DOI:10.1038/s41586-022-04467-w`): **8/10** residues directly contact `8GI` (`SER626_A` and `ASP662_A` adjacent).

**Benchmark Inhibitor Contrast:** True direct NLRP3 inhibitors such as MCC950/CRID3 block canonical/noncanonical activation at nanomolar concentrations (`PMID:25686105`, *Nat Med* 2015) by clamping the Walker B ATP-hydrolysis motif (`PMID:31086327`, *Nat Chem Biol* 2019), exploiting an **anionic sulfonylurea** (`pKa ~4.5–5`) that forms a critical electrostatic salt bridge with `ARG578` and backbone H-bonds to `ALA227`/`ALA228`. Amcinonide is **neutral, sterically rigid, and non-aromatic** (`0` aromatic rings, `1` HBD, `max_tanimoto = 0.1444`). Its docking score translates thermodynamically ($\Delta G = RT \ln K_d$) to:
- `conf1` (`-9.303 kcal/mol`): `Kd,app = 151.7 nM` (298.15 K) | `278.4 nM` (310.15 K)
- `consensus` (`-9.597 kcal/mol`): `Kd,app = 92.3 nM` (298.15 K) | `172.8 nM` (310.15 K)
- `conf2` (`-9.891 kcal/mol`): `Kd,app = 56.2 nM` (298.15 K) | `107.2 nM` (310.15 K)

Without biochemical confirmation (SPR/DSF/ATPase/BMDM IL-1β IC50 independent of GR knockout or RU486 blockade), this score should be treated as a **likely hydrophobic packing artifact**.

### Paradoxical Glucocorticoid Mechanism
Crucially, classic and recent studies demonstrate **glucocorticoid agonism opposes direct NLRP3 suppression** in innate immunity:
- **Busillo, Azzam & Cidlowski (`PMID:21940629`, *J Biol Chem* 2011):** Glucocorticoids **induce NLRP3 mRNA and protein via GR**, sensitizing macrophages to extracellular ATP and **enhancing mature IL-1β, TNF-α, and IL-6 release**.
- **Chronic CNS exposure (`PMID:24485491`, *Psychoneuroendocrinology* 2014):** 10-day exogenous corticosterone in rats dose-dependently induced hippocampal `NLRP3`, `Iba-1`, and `MHCII` mRNA and primed microglia to LPS.
- **Dexamethasone-Dectin-1 axis (`PMID:41019046`, *Front Immunol* 2025):** Dexamethasone enhances NLRP3 inflammasome activation via Dectin-1 signaling.
- **Metabolic liability (`PMID:42943316`, 2026):** Glucocorticoid-induced insulin resistance and hepatic metabolic dysfunction intersect with SGK1/NLRP3 pathways.

---

## 4. Secondary Pharmacology & Off-Target Profile (ChEMBL)

| Target (`ChEMBL ID`) | Readout / Value | `pChEMBL` | Assay / Doc Source | Translational Implication |
| :--- | :--- | :---: | :--- | :--- |
| **NR3C1 / GR (`CHEMBL2034`)** | `AC50 = 16.0 nM` | `7.80` | Cell-free radioligand (`CHEMBL5291721` / `PMID:37468498`) | **Primary MoA; 10.8× *more* potent than predicted NLRP3 `Kd` (310 K)** |
| **Microglial NO (GR-driven)** | `IC50 = 3.38 nM` | `8.47` | Cellular nitrite vs TA `1.78 nM` (`PMID:22551518`) | **51× more potent than predicted NLRP3 `Kd` (310 K)** |
| **PGR / PR (`CHEMBL208`)** | `AC50 = 212.0 nM` | `6.67` | TR-FRET agonist (`CHEMBL5291721`) | Endocrine cross-reactivity (only **13.3×** GR selectivity!) |
| **CNR1 / CB1 (`CHEMBL218`)** | `AC50 = 4,247.2 nM` | `5.37` | Membrane binding (`CHEMBL5291721`) | Minor off-target at µM |
| **KCNH2 / hERG (`CHEMBL240`)** | `AC50 = 17,293 nM` | `4.76` | Binding assay (`CHEMBL5291721`) | Weak cardiotoxicity flag (`17.3 µM`) |
| **OATP1B3 (`CHEMBL1743121`)** | `56.58%` inhib. | — | CHO equimolar (`CHEMBL3039007` / `PMID:23571415`) | Potential hepatic uptake transporter DDI |
| **OATP1B1 (`CHEMBL1697668`)** | `35.76%` inhib. | — | CHO equimolar (`CHEMBL3039007` / `PMID:23571415`) | Moderate OATP1B1 inhibition |
| **ROR-γ (`CHEMBL1293231`)** | `Potency = 8,912.5 nM` | `5.05` | qHTS (`CHEMBL1201862`) | Weak nuclear receptor cross-activity |
| **NPSR1 (`CHEMBL5162`)** | `Potency = 3,981.1 nM` | `5.40` | qHTS cAMP (`CHEMBL1201862`) | Weak |
| **HIF-1α (`CHEMBL4261`) / miR-21 (`CHEMBL1615322`)** | `1.3 nM` / `4.1 nM` | `8.89` / `8.39` | Dual ago/antag qHTS (`CHEMBL1201862`) | Reporter/GR-mediated artifactual dual flags; unvalidated |
| **ESR1 (`CHEMBL206`) / rAR (`CHEMBL3072`)** | `>30,000 nM` | — | Cell-free (`CHEMBL5291721`) | Clean at ≤30 µM |
| **Adrenergic panel (`ADRB1/2`, `ADRA1A/2A/2B/2C`)** | `>10,000 nM` | — | Cellular/binding (`CHEMBL5291721`) | Clean at ≤10 µM |
| **HDAC6 / 3CLpro / SAMHD1** | `-24.98%` to `9.76%` | — | Enzymatic screens (5–20 µM) | Inactive |
| **NLRP3 (`CHEMBL1741208`)** | **ND (0 assays)** | — | ChEMBL | **No experimental confirmation** |

---

## 5. Oral Bioavailability, Human PK & Free-Concentration Math

### PK Evidence & Analog Benchmarking
- **Amcinonide Human Oral PK:** **No data (`ND`).** Label (`ANDA076096`) notes percutaneous absorption varies by vehicle, epidermal inflammation, and occlusion; once absorbed, steroids undergo plasma protein binding, hepatic metabolism, and renal/biliary excretion. Its C21-acetate ester (`CC(=O)O...`) renders it a classic lipophilic topical ester susceptible to skin/plasma/hepatic esterase hydrolysis; notably, **oral amcinonide in rats was 18× less active than triamcinolone acetonide on carrageenin plantar edema (`ID50 = 1.85 mg/kg`) and 10× less active on air-pouch granuloma (`ID50 = 4.2 mg/kg`, `PMID:7206733`)**, consistent with substantial first-pass hepatic clearance and/or poor oral dissolution.
- **Structural Class Comparators (OpenFDA labels):**
  - *Fluticasone propionate* (`NDA020833`): Oral `%F < 1%` due to incomplete absorption + extensive gut/liver presystemic metabolism.
  - *Budesonide* (`ANDA206200`): High GR affinity (~200× cortisol, 15× prednisolone); oral 9 mg/day reduces 24 h plasma cortisol `AUC0–24` by **45%** (vs. **78%** with prednisolone 20 mg/day).
  - *Triamcinolone acetonide* (`NDA014901`, Kenalog-40): IM 60–100 mg suppresses adrenal function within 24–48 h for **30–40 days**.
  - *Halcinonide* (`NDA017823`): Topical-only PK language identical to amcinonide.
- **BBB / CNS Penetration:** High lipophilicity (`ALogP = 3.52`) favors passive diffusion, but `MW = 502.58` and `TPSA = 99.13 Å²` sit at the upper edge for CNS penetration, and no human CSF/brain data exist.
- **Can Phytosome/Liposomal/Sublingual Formulations Rescue Oral PK?** **No.** Enhancing systemic delivery only accelerates systemic **GR saturation (`AC50 = 16 nM`; cellular `IC50 = 3.38 nM`)**, worsening HPA suppression, metabolic toxicity, and immunosuppression rather than opening an NLRP3 window.

### Free-Concentration Math (`MW = 502.58 g/mol`; `fu` Unreported — Sensitivity Analysis)

**Target Thresholds Required for `Cmax,u = Target Potency`:**
- **GR (`NR3C1`) `AC50` = `16.0 nM`** → `8.04 ng/mL` unbound → **`80.4–160.8 ng/mL` total** *(illustrative `fu = 0.05–0.10`)*
- **Predicted NLRP3 `Kd,app` (298 K) = `92.3 nM`** → `46.39 ng/mL` unbound → **`463.9–927.8 ng/mL` total** *(illustrative `fu = 0.05–0.10`)*
- **Predicted NLRP3 `Kd,app` (310 K) = `172.8 nM`** → `86.85 ng/mL` unbound → **`868.5–1,736.9 ng/mL` total** *(illustrative `fu = 0.05–0.10`)*
- **PGR `AC50` = `212.0 nM`** → `106.55 ng/mL` unbound *(nearly overlapped with NLRP3 `Kd,app` at 310 K!)*
- **hERG `AC50` = `17,293 nM`** → `8,691 ng/mL` unbound *(margin ~50× above `172.8 nM`, but clinically irrelevant because GR toxicity fires >50× earlier)*

| Hypothetical Total Plasma `Cmax` | `Cmax,total` (nM) | Illustrative `fu` | `Cmax,u` (nM) | `Cmax,u / NLRP3 Kd(310K)` | `Cmax,u / NR3C1 AC50` | Outcome |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `1 ng/mL` (trace topical) | `1.99` | `0.10` | `0.20` | `0.0012×` | `0.012×` | Negligible NLRP3 engagement |
| `5 ng/mL` (heavy occlusion) | `9.95` | `0.10` | `0.99` | `0.0058×` | `0.062×` | Zero NLRP3; rising HPA risk |
| `10 ng/mL` (systemic low) | `19.90` | `0.10` | `1.99` | `0.0115×` | `0.124×` | Approaching cellular GR `IC50` (`3.38 nM`) |
| `50 ng/mL` (systemic high) | `99.49` | `0.10` | `9.95` | `0.0576×` | `0.622×` | **Severe GR/HPA suppression; <6% NLRP3** |
| `868.5 ng/mL` *(to hit `Kd`)* | `1,728` | `0.10` | **`172.8`** | **`1.00×`** | **`10.8×` (`51×` cell `IC50`)** | **Catastrophic Cushingoid/immunosuppressive toxicity + PGR agonism (`0.82×`)** |

---

## 6. Structured PK & Clinical Safety Summary Table

| Parameter / Risk Domain | Finding | Evidence / Status |
| :--- | :--- | :--- |
| **Route & Approved Dose** | Topical 0.1% cream/ointment/lotion, thin film 2–3×/day (once daily favored due to tachyphylaxis, `PMID:6852325`) | OpenFDA `ANDA076096`, `ANDA076229`, `ANDA076329` |
| **Human Oral `%F` / `Cmax` / `t1/2` / `fu`** | **ND** (no human oral PK studies; topical-only; extensive hepatic clearance expected) | OpenFDA label; rat oral `ID50` (`PMID:7206733`) |
| **Endocrine / HPA Axis** | **HIGH RISK** — reversible HPA suppression, Cushing's syndrome, hyperglycemia, glucosuria, growth retardation | OpenFDA label; `NR3C1 AC50 = 16 nM` |
| **Cutaneous / Local** | Skin thinning detectable by sonography at **day 4** (continuing to day 21; recovers 10–12 d post-stop); allergic contact dermatitis | `PMID:2924987`, `PMID:2946521`, `PMID:2964991`, `PMID:2144811` |
| **Pediatric / CNS** | HPA suppression, Cushing's, **intracranial hypertension** (bulging fontanelles, papilledema) | OpenFDA `PEDIATRIC_USE` |
| **DILI / Hepatotoxicity** | FDA HLAED & DILIps training scores = `0.0` (no chronic oral exposure data); **OATP1B3 56.6% / OATP1B1 35.8%** inhibition | `CHEMBL1697861`, `CHEMBL1909294`, `CHEMBL1697781`, `PMID:23571415` |
| **hERG / Cardiotoxicity** | Weak in vitro binding (`AC50 = 17.3 µM`, `pChEMBL = 4.76`) | `CHEMBL5291721` / `PMID:37468498` |
| **CYP / DDI** | No curated amcinonide CYP IC50s found in ChEMBL/EuropePMC; class-level hepatic metabolism & OATP1B1/3 inhibition warrant caution | OpenFDA; `PMID:23571415` |
| **Reproductive / Teratogenicity** | **FDA Pregnancy Category C** — teratogenic in animals both systemically and after potent dermal dosing; unstudied in lactation | OpenFDA label; `PMID:30000654` |
| **Carcinogenicity / Mutagenicity** | Long-term carcinogenicity/fertility studies **not performed** for topical amcinonide (prednisolone/hydrocortisone mutagenicity negative) | OpenFDA label |
| **Black-Box / ChEMBL Warnings** | `black_box_warning = 0`; `0` ChEMBL `drug_warning` entries *(reflects topical-only labeling, not systemic safety)* | ChEMBL `CHEMBL1200732` |
| **Chronic Daily Aging Fit** | **`REJECTED_CLINICAL_SAFETY`** — inverted GR/NLRP3 window, systemic steroid morbidity, paradoxical NLRP3 priming | Integrated assessment |

---

## 7. Translational Conclusion & Recommendation

**Do NOT advance amcinonide (`BROAD_00307`) to cellular, *in vivo*, or repurposing pipelines for NLRP3 inhibition.** Its favorable consensus docking score (`-9.597 kcal/mol`) against the `PDB:7ALV`/`7PZC` NACHT pocket is unsupported by experimental evidence, chemically diverges from the required anionic `ARG578`-clamping pharmacophore (`max_tanimoto = 0.1444`), sits **>10–51× worse** than potent systemic glucocorticoid receptor agonism (`NR3C1`), and runs directly counter to established biology showing glucocorticoids transcriptionally *prime* NLRP3 (`PMID:21940629`, `PMID:24485491`, `PMID:41019046`). Prioritization resources should instead focus on non-steroidal small molecules lacking nuclear-receptor agonism and preserving polar engagement with `ARG578` and the Walker A/B ATP-hydrolysis motif.

## 8. Key Verified References
- **ChEMBL / UniProt / PDB:** `CHEMBL1200732`, `CHEMBL1741208`, `Q96P20`, `CHEMBL5291721` (`PMID:37468498`, `DOI:10.1038/s41467-023-40064-9`), `CHEMBL3039007` (`PMID:23571415`, `DOI:10.1124/mol.112.084152`), `PDB:7ALV` (`PMID:34687713`, `DOI:10.1016/j.jmb.2021.167309`), `PDB:7PZC` (`PMID:35114687`, `DOI:10.1038/s41586-022-04467-w`).
- **NLRP3 & Steroid Biology:** `PMID:25686105` (`DOI:10.1038/nm.3806`), `PMID:31086327` (`DOI:10.1038/s41589-019-0277-7`), `PMID:21940629` (`DOI:10.1074/jbc.M111.275370`), `PMID:24485491` (`DOI:10.1016/j.psyneuen.2013.11.006`), `PMID:41019046` (`DOI:10.3389/fimmu.2025.1656288`), `PMID:42943316` (`DOI:10.3390/ph19101619`).
- **Amcinonide PK, Efficacy & Safety:** `PMID:7206733`, `PMID:22551518` (`DOI:10.3109/08923973.2012.671332`), `PMID:2924987` (`DOI:10.1159/000248399`), `PMID:6852325` (`DOI:10.1159/000249855`), `PMID:3891239`, `PMID:3533806`, `PMID:2946521`, `PMID:2964991`, `PMID:2144811`, `PMID:30000654`, `PMID:42934868` (`DOI:10.1002/advs.78502`), `PMID:37188743`, `PMID:40263343`, `PMID:41730175`.
- **FDA Records:** `NDA018116`, `NDA018498`, `NDA019729`, `ANDA076096`, `ANDA076229`, `ANDA076329`, `ANDA076065`, `ANDA076367`; comparators `NDA020833`, `NDA014901`, `ANDA206200`, `NDA017823`, `ANDA201270`.