# Tier 1 Primary Audit: Bicalutamide (`BROAD_00694`) vs. 15-PGDH (`CHEMBL1293255`)

**Task ID:** `15pgdh_BROAD_00694` | **Phase:** Launched (Rx-only) | **Verdict:** **`REJECTED_CLINICAL_SAFETY`** | **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`**

---

## 1. Executive Summary

Bicalutamide (`CHEMBL409`; racemic non-steroidal antiandrogen, Casodex) scored **`-9.872 kcal/mol`** (`conf1: -10.011`, `conf2: -9.734`) against human **15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH; *HPGD*; `CHEMBL1293255`, UniProt `P15428`)** with high scaffold novelty (`max_tanimoto = 0.1685`). However, it is **rejected for clinical aging repurposing** on four decisive translational grounds:

1. **Unproven direct inhibition & AR confounding:** Zero experimental bioactivity records exist for racemic (`CHEMBL409`), *(R)*- (`CHEMBL63560`), or *(S)*-bicalutamide (`CHEMBL124881`) against `CHEMBL1293255`. The sole direct PubMed link (`PMID:14749354`) demonstrates *indirect transcriptional suppression* of DHT/IL-6/forskolin-induced 15-PGDH via androgen receptor (AR) blockade—not enzymatic inhibition.
2. **Disqualifying on-target AR saturation at every dose:** Even low off-label doses (`10 mg/day`) extrapolate to steady-state unbound `(R)`-bicalutamide **`Css,u ≈ 166 nM`**, already **`2.4–8.7×` above human AR `Ki` (`19–70 nM`)**. Standard `50–150 mg/day` dosing drives **`Css,u = 831–2,008 nM`** (`12–106× AR Ki`), guaranteeing systemic antiandrogenic toxicity—and **antagonizing anabolic androgen signaling** in sarcopenia, the flagship 15-PGDH aging indication.
3. **Severe clinical safety liabilities (non-oncology intolerance):** Postmarketing **fatal hepatic failure** (FDA Section 5.1; **LiverTox Score B**, `PMID:31643303`), uncommon **fatal interstitial lung disease (ILD)**, **gynecomastia/breast pain up to 38–39%** (`150 mg` monotherapy), **contraindication in women/pregnancy** (teratogenic at `0.7–2×` exposure; `130-day` male contraception), **CYP3A4 DDI** (midazolam `AUC ↑ 1.9×`), and **warfarin-displacing hemorrhage**.
4. **Inability to pulse-dose:** The active *(R)*-enantiomer's **`5.8-day` elimination half-life** (`~10.4 d` in severe hepatic impairment) requires **~29–35 days** for washout, ruling out intermittent/pulsatile regimens (`INTERMITTENT_PULSE_ONLY`) to dodge endocrine or hepatic exposure.

---

## 2. Target Validation & Competitive Benchmark

15-PGDH (`P15428`, 266 aa) is the rate-limiting NAD(+)-dependent enzyme catabolizing prostaglandin E₂ (`PGE₂`). Inhibition elevates physiological tissue `PGE₂`, driving:
- **Sarcopenia / aged muscle rejuvenation:** `PMID:33303683` (Palla et al., *Science* 2021) established 15-PGDH as a muscle aging "gerozyme" whose inhibition restores mitochondrial function, autophagy, and force.
- **Cartilage regeneration / osteoarthritis:** `PMID:41308124` (Palla et al., *Science* 2026) showed articular cartilage regeneration and pain reduction in aged/injured mice.
- **Multi-organ tissue repair:** `PMID:26068857` (Zhang et al., *Science* 2015) validated hematopoietic, colon, and liver regeneration with **SW033291** (`CHEMBL4061483`; **`Ki = 0.1 nM`**, **`IC50 = 2.2 nM`** on `CHEMBL1293255`, `CHEMBL4049436`/`CHEMBL5214995`).
- **Clinical landscape:** **MF-300** (Epirium Bio), a non-endocrine, orally bioavailable 15-PGDH inhibitor, completed Phase 1 SAD/MAD safety/PK/PD (urinary PGE₂ metabolite suppression) and is registered for Phase 2 in age-related sarcopenia (**`NCT07921420`**, `NOT_YET_RECRUITING`). Repurposing a toxic, potent antiandrogen cannot compete with dedicated, endocrine-sparing inhibitors.

---

## 3. Novelty Audit & ChEMBL Pharmacology

EuropePMC query `bicalutamide AND ("15-PGDH" OR "HPGD" OR "15-hydroxyprostaglandin dehydrogenase")` returned 17 mentions, **none reporting direct catalytic 15-PGDH binding/inhibition**. The sole mechanistic hit is **`PMID:14749354`** (*Endocrinology* 2004, `DOI:10.1210/en.2003-1229`): in LNCaP prostate cancer cells, DHT, IL-6, and forskolin synergistically induced 15-PGDH protein/activity, and **bicalutamide (Casodex) inhibited induction dose-dependently** by requiring functional AR signaling. This creates a major **false-positive risk** in cell-based 15-PGDH readouts.

| Compound / ID | Target (ChEMBL / UniProt) | Assay Metric | Value | Source / Doc |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL409` (rac-bicalutamide) | 15-PGDH (`CHEMBL1293255` / `P15428`) | Direct activity | **None (`n = 0`)** | ChEMBL API |
| `CHEMBL63560` *(R)*-bicalutamide | 15-PGDH (`CHEMBL1293255` / `P15428`) | Direct activity | **None (`n = 0`)** | ChEMBL API |
| `CHEMBL124881` *(S)*-bicalutamide | 15-PGDH (`CHEMBL1293255` / `P15428`) | Direct activity | **None (`n = 0`)** | ChEMBL API |
| `CHEMBL409` (rac-bicalutamide) | Human AR (`CHEMBL1871`) | `Ki` / reporter `IC50` | **`19.0 nM`** / `890 nM` | `CHEMBL1147729` |
| `CHEMBL409` (rac-bicalutamide) | Rat AR (`CHEMBL3072`) | `Ki` / `IC50` | **`14.0 nM`** / **`25.0 nM`** | `CHEMBL1147729`, `CHEMBL1909583` |
| `CHEMBL63560` *(R)*-bicalutamide | Human AR (`CHEMBL1871`, `n=64`) | `Ki` / antag. `IC50` / agon. `EC50` | **`70.0 nM`** / **`128.0 nM`** / `>10,000 nM` | `CHEMBL1148826` |
| `CHEMBL409` (rac-bicalutamide) | Progesterone R (`CHEMBL208`) | `IC50` | `1,819 nM` | `CHEMBL1131477` |
| `CHEMBL409` (rac-bicalutamide) | hERG / KCNH2 (`CHEMBL240`) | Patch-clamp (10 µM) / radioligand | **`7.4%` inh.** / `AC50 > 30,000 nM` | `CHEMBL1287756`, `CHEMBL5291721` |
| `CHEMBL409` (rac-bicalutamide) | GABAₐ receptor (literature) | `IC50` (vs enzalutamide `~3.6 µM`) | `~5.2 µM` (secondary lit., no clinical seizures) | Review data (`PMID:26137992` context) |
| **SW033291** (`CHEMBL4061483`) | 15-PGDH (`CHEMBL1293255`) | **`Ki` / `IC50`** | **`0.1 nM`** / **`2.2 nM`** | `CHEMBL4049436`, `CHEMBL5214995` |

---

## 4. Structure-Based Docking & Stereochemistry Critique

- **Active-site geometry:** UniProt `P15428` defines catalytic proton acceptor **`Tyr151`** and substrate-binding residues **`Ser138`** and **`Gln148`**, with NAD(+) contacts at `12–20, 36–37, 63–65, 91, 151–155, 186–188`. RCSB structures (`2GDZ` `1.65 Å` NAD+; `8CVN` `2.4 Å` SW209415; `8CWL` `2.9 Å` SW222746; `8FD8` `3.3 Å` NADH; `9PFL` `1.65 Å` compound 1) reveal a flexible lid/hinge featuring **`Phe185`** (`PMID:34641449`). The docked contacts (`ALA140, GLN148, GLY184, ILE190, LEU139, LEU191, MET143, NAD302, PHE185, SER138`; 15 total, 6 polar) genuinely occupy the substrate/lid cleft, **but omit direct engagement of `TYR151` and `LYS155`**, weakening confidence in catalytic blockade.
- **Physicochemical profile:** `C18H14F4N2O4S`, `MW 430.38`, `ALogP 2.88`, `TPSA 107.26 Å²`, `HBD 2`, `HBA 5`, `RotB 5`, `QED 0.5604`. The naive Boltzmann conversion of `-9.872 kcal/mol` (`ΔG = RT ln Kd`, `298.15 K`, `RT = 0.5925 kcal/mol`) predicts `Kd ≈ 58.0 nM` (`conf1: 45.9 nM`, `conf2: 73.3 nM`). Because empirical docking lacks desolvation/entropic penalties for 5 rotatable bonds and polar sulfone/amide groups, true affinity—if non-zero—is routinely **10–1,000× weaker** (`0.6–58 µM`), yielding **zero selectivity margin** over AR (`19–70 nM`).
- **Critical enantiomer mismatch risk:** The screened SMILES is **non-stereomeric/racemic** (`LKJPYSCBVHEWIU-UHFFFAOYSA-N`). In humans, **`(R)`-bicalutamide** (`CHEMBL63560`, `C[C@](O)...`) represents **`~99%`** of steady-state plasma drug (`Css,R / Css,S ≈ 100:1`; `PMID:15509184`), while **`(S)`-bicalutamide** (`CHEMBL124881`, `C[C@@](O)...`) is cleared rapidly by glucuronidation. Thus:
  - If the docked pose is **`(R)`**, full AR antagonism co-travels with any 15-PGDH activity.
  - If the docked pose is **`(S)`**, racemic dosing cannot achieve sustained exposure.

---

## 5. Human Oral PK, Delivery & Free-Concentration Math

Per FDA Casodex label (`effective_time: 20260227`) and Cockshott 2004 (`PMID:15509184`; `PMID:8310708`):
- **Absorption / `%F`:** Well-absorbed orally and food-independent, though **absolute oral bioavailability (`%F`) is unknown** (saturable absorption above `50 mg`, plateauing above `300 mg`). No phytosome/sublingual formulation is required for systemic exposure; poor *selectivity*—not oral uptake—is the bottleneck.
- **Distribution / BBB:** **96% plasma protein bound (`fu = 0.04`)**. Substrate of **P-gp (`ABCB1`)** and **BCRP (`ABCG2`)** efflux transporters, yielding low CNS/BBB penetration in rodents (peripheral selectivity; minimal seizure risk despite GABAₐ activity), though partial human central feedback occurs (elevated LH/testosterone up to +80% in monotherapy).
- **Metabolism / Excretion:** Stereospecific hepatic clearance: `(S)` undergoes direct UGT glucuronidation; `(R)` undergoes **CYP3A4-mediated oxidation** to an inactive hydroxy metabolite followed by glucuronidation. Equal urinary (~36%) and fecal (~43%, via biliary glucuronide hydrolysis/unabsorbed drug) elimination; **no renal dose adjustment**; mild-to-moderate hepatic impairment unchanged; severe hepatic impairment (`n=4`) prolongs `t1/2` by **76%** (`5.9 → 10.4 d`).
- **Linearity:** Linear PK up to `50 mg QD` (`PMID:15509184`), supporting linear extrapolation for off-label low-dose hair-loss regimens (`10–25 mg QD`; `PMID:42565959`, `PMID:42564029`).

| Regimen | Total Plasma Conc. (`µg/mL`) | Total (`µM`, MW `430.38`) | Unbound **`Cmax,u` / `Css,u`** (`fu=0.04`) | Ratio vs. Dock `Kd` (`58 nM`) | Ratio vs. Human AR `Ki` (`19–70 nM`) | Data Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **10 mg QD** (off-label FPHL, linear est.) | `~1.79` (`Css`) | `4.15 µM` | **`166 nM`** (`0.166 µM`) | `2.9×` | **`2.4–8.7×` (saturated)** | Scaled from FDA `50 mg` (`PMID:15509184`) |
| **25 mg QD** (off-label FPHL, linear est.) | `~4.47` (`Css`) | `10.39 µM` | **`415 nM`** (`0.415 µM`) | `7.2×` | **`5.9–21.8×` (saturated)** | Scaled from FDA `50 mg` |
| **50 mg single dose** (`n=30` healthy) | **`0.768 ± 0.178`** (`Tmax 31.3 h`) | `1.78 µM` | **`71 nM`** (`0.071 µM`) | `1.2×` | **`1.0–3.7×`** | FDA label Table 3 (`NCT00973050` class) |
| **50 mg QD** (`n=40` PCa, **`Css`**, `t1/2 5.8 d`) | **`8.939 ± 3.504`** | `20.77 µM` | **`831 nM`** (`0.831 µM`) | `14.3×` | **`11.9–43.7×` (saturated)** | FDA label Table 3 (`CL/F 0.320 L/h`) |
| **150 mg QD** (monotherapy lit. **`Css`**) | `~21.6` | `50.19 µM` | **`2,008 nM`** (`2.008 µM`) | `34.6×` | **`28.7–105.7×` (saturated)** | Literature (Cockshott/Tyrrell) |

*Key insight:* Unbound exposure is **high enough in absolute terms**, but because **`AR Ki ≤ predicted 15-PGDH Kd`**, **there is NO therapeutic window without near-complete AR blockade**.

---

## 6. Clinical Safety, DDI & Toxicology Matrix

| Domain | Risk Level | Quantitative Evidence & Regulatory Status | Source |
| :--- | :--- | :--- | :--- |
| **FDA Boxed Warning** | None | **No Boxed Warning** (`boxed_warning` absent); risks reside in Warnings & Precautions (5.1–5.5) and Contraindications (4). | OpenFDA (`20260227`) |
| **DILI / Hepatotoxicity** | **HIGH (Red Flag)** | **LiverTox Score B** (likely cause of clinically apparent liver injury). Mild transaminase elevations ~6–7% (`30/401` trial); hepatitis/discontinuation **~1%**; **postmarketing fatal hepatic failure** (typically months 1–4). Requires baseline + regular LFTs ×4 mo; stop if ALT >2× ULN or jaundice. | FDA 5.1, `PMID:31643303`, `PMID:9037299` |
| **Interstitial Lung Disease** | **HIGH (Red Flag)** | **Uncommon** (EMA SmPC); interstitial pneumonitis & pulmonary fibrosis, **some fatal**, most often `>50 mg/d`. | FDA 6.2, `PMID:9628626` |
| **Endocrine / Reproductive** | **HIGH (Red Flag)** | **Gynecomastia (38%) & breast pain (39%)** (`150 mg` mono); **contraindicated in women & pregnancy** (male fetus hypospadias/cryptorchidism at `0.7–2×` exposure); seminiferous tubule atrophy / impaired spermatogenesis (`130-d` male contraception); **anti-anabolic AR blockade opposes sarcopenia goal**. | FDA 4, 5.3, 8.1, 8.3, `PMID:42565959` |
| **Metabolic / Renal** | **Moderate** | Reduced glucose tolerance / hyperglycemia (`6%` w/ LHRH-A, FDA 5.4). Preclinical mesangial cell ROS/HIF-1 mitochondrial renal injury. | FDA 5.4, `PMID:32403414` |
| **CYP / DDI / Bleeding** | **Moderate–High** | FDA 7 (`20260227`): `(R)`-bicalutamide inhibits CYP3A4 (**midazolam `Cmax ↑ 1.5×`, `AUC ↑ 1.9×`**; note earlier negative note in `PMID:15509184`) + weaker CYP2C9/2C19/2D6. Displaces **coumarin anticoagulants** → serious GI/intracranial/retroperitoneal bleeding (FDA 5.2). | FDA 5.2, 7; `PMID:15509184` |
| **hERG / QT Prolongation** | **LOW (Clean)** | `7.4%` inhibition at `10 µM` patch-clamp; radioligand `AC50 > 30,000 nM`; no QT warning in FDA Casodex label. | `CHEMBL1287756`, `CHEMBL5291721` |
| **CNS / Seizure Risk** | **LOW (Clean)** | Poor BBB entry (P-gp/BCRP); no clinical seizure signal (unlike enzalutamide `0.6–1.1%`). | `PMID:26137992` context |
| **Carcinogenicity / Genotox** | **Low (human)** | Genotox battery **negative**. 2-yr rodent tumors: benign Leydig cell (`0.7×`), thyroid follicular adenoma (`0.7×`), uterine adenoCA (`1.5×`), mouse HCC (`4×`) — largely rodent-specific endocrine/enzyme-induction mechanisms. | FDA 13.1 |

*Off-label dermatology context:* Even at `≤50 mg/d` in women (`PMID:42565959`, 2026 cohort, `n=187`), bicalutamide required **more lab monitoring/abnormalities** and was **inferior** to spironolactone (`37.3%` vs `54.4%` ≥1 Sinclair grade improvement, `p = 0.030`), underscoring its unfavorable non-oncology risk/monitoring burden.

**Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (cannot be `CHRONIC_DAILY_CANDIDATE` due to LiverTox B DILI, fatal ILD, universal AR blockade, teratogenicity, and CYP3A4/warfarin DDIs; cannot be `INTERMITTENT_PULSE_ONLY` due to `5.8-day t1/2` causing ~1-month systemic AR washout).

---

## 7. Chemical Access & Commercial Status

- **CAS Numbers:** Racemate **`90357-06-5`** (PubChem `CID 2375`); `(R)`-enantiomer **`113299-40-4`** (`CID 56069`); `(S)`-enantiomer **`113299-38-0`** (`CID 441405`).
- **Clinical / OTC Status:** **Prescription-only (`Rx`), NOT OTC.** Inexpensive generic `50 mg` oral tablets (FDA Orange Book AB-rated generics, e.g., Mylan, Sandoz, Accord; ~$15–40/month cash discount).
- **Research Reagents:** Widely stocked (Sigma-Aldrich, Cayman Chemical, MedChemExpress, Selleckchem) strictly for laboratory/analytical use.

---

## 8. Recommendations

1. **Do NOT advance bicalutamide** into aging/sarcopenia repurposing studies or clinical trials (`REJECTED_CLINICAL_SAFETY`).
2. **Optional mechanistic de-risking (academic only, low priority):** If validating the virtual-screen hit (`max_tanimoto = 0.1685`), test **pure `(R)`- and `(S)`-bicalutamide separately** in a **cell-free recombinant human 15-PGDH (`P15428`) NAD+/PGE₂ enzymatic assay** (benchmark: SW033291 `Ki = 0.1 nM`, `CHEMBL4061483`)—never in AR-positive cells (`PMID:14749354` confound). Only if the **AR-inactive `(S)`-enantiomer (`CHEMBL124881`)** displays sub-µM direct enzymatic inhibition should medicinal chemistry pursue **de-novo non-AR-binding analogs** (removing the `4-cyano-3-trifluoromethyl` AR pharmacophore, cf. `PMID:15833816`).
3. **Prioritize endocrine-sparing 15-PGDH scaffolds** (e.g., SW033291/MF-300 chemotypes, `NCT07921420`) for translational aging programs.