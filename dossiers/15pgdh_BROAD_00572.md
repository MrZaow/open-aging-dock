# Primary Audit: Balaglitazone (`BROAD_00572`) × 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(not `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `HPGD`, UniProt `P15428`, EC `1.1.1.141`, 266 aa, `CHEMBL1293255`)  
**Candidate:** Balaglitazone (`DRF-2593`, `NN-2344`, `CHEMBL2103991`, `DB12781`, CAS `199113-98-9`, PubChem `9889200`)

## 1. Executive Summary
Balaglitazone is an **unapproved, discontinued Phase 3 thiazolidinedione (TZD) PPARγ partial agonist** (`max_phase = 3.0`, `first_approval = null`; ChEMBL `mec_id: 5233`: *"Discontinueddue to safety concerns"*). While **balaglitazone itself** has zero direct 15-PGDH records, its **2,4-TZD warhead is an established 15-PGDH inhibitor chemotype** since 2002 (`PMID:12220539`, `PMID:12468268`). Thus `max_tanimoto = 0.3333` reflects the `3-methyl-4(3H)-quinazolinone-2-ylmethoxy` tail and saturated C5-benzyl ring—not true pharmacophoric novelty.

Repurposing balaglitazone fails on five independent translational axes: (1) **Phase 3 human safety signals** in `DRF2593-307` (`NCT00515632`, `EudraCT 2007-002088-29`, `N=409`, `PMID:21328517`), including NT-proBNP rise, weight/fat gain, edema, 1 DVT SUSAR, CV exam/ECG worsening, urea rise, and cardiac/HF events at 20 mg QD; (2) **TZD class toxicity** (FDA Boxed Warnings: CHF for `CHEMBL595` pioglitazone, CHF+MI for `CHEMBL121` rosiglitazone; fractures, fatal DILI/BSEP inhibition, bladder cancer concerns); (3) **unpublished human PK** with class-scaled `Cmax,u ≈ 2.9–11.5 nM`, **~235–940× below** ciglitazone's 15-PGDH `IC50` (`2.7 µM`); (4) **confounded PPARγ activation** (`EC50 = 1.35 µM`, `PMID:40186327`) that paradoxically **upregulates 15-PGDH** (`PMID:17412838`, `PMID:34485865`); and (5) **15-PGDH tumor-suppressor risk** under chronic systemic inhibition (`PMID:34655851`, `PMID:40708835`).

## 2. Identity, Stereochemistry & Access
- **Registry IDs:** CAS `199113-98-9` (racemate); `CHEMBL2103991`; `DB12781`; PubChem CID `9889200` (flat); InChIKey `IETKPTYAGKZLKY-UHFFFAOYSA-N`; FDA GSRS UNII `4M1609828O` (racemic), `KPK1FF8WC4` (`(S)-`), `2U9J272649` (`(R)-`).
- **Stereochemistry:** Clinical API/tablets are a **50:50 racemate** (`PMID:15499931`, `PMID:19650045`). By OpenSMILES ring-closure parity vs. GSRS `(S)-` (`...C[C@H]3C(=O)NC(=O)S3`), the docked SMILES (`...C[C@H]3SC(=O)NC3=O`) is **`(R)-balaglitazone`** (`2U9J272649`); saturated 2,4-TZDs also racemize readily at C5 in vivo.
- **Properties (`CHEMBL2103991`):** `C20H17N3O4S`; MW `395.44 Da` (GSRS `395.4335`); `ALogP 2.41`; `TPSA 90.29 Å²`; `HBD 1`, `HBA 7`, `RTB 5`, 3 aromatic rings, 28 heavy atoms, 0 Ro5 violations, `QED 0.71` (`0.7135` pipeline). *(ChEMBL tags `natural_product=1`, but `np_likeness_score=-0.82`; fully synthetic.)*
- **Availability:** **Not approved, generic, or OTC** (OpenFDA label: 404). Research-reagent only: confirmed at **MedChemExpress** (`CAS 199113-98-9`, HTTP 200). Cayman search returned no match; Selleckchem check failed TLS locally.

## 3. Target Novelty, Docking Caveats & TZD SAR
- **Literature Check:** `0/12` PubMed balaglitazone records and `0` `CHEMBL1293255` assays test balaglitazone on 15-PGDH, so *molecule* novelty is high while *chemotype* novelty is low (24-year TZD 15-PGDH literature).
- **Docking & Kinetic Mismatch:** Score `-9.931 kcal/mol` (`conf1 -10.06`, `conf2 -9.803`; theoretical `Kd = 52.5 nM` at 298 K, **uncalibrated**). Contacts (`ALA140`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `ILE210`, `LEU139`, `LEU191`, `MET143`, `NAD302`) occupy the canonical `P15428` substrate/NAD+ pocket (`Q148` verified substrate-binding, adjacent to catalytic `Y151`/`S138`; `2GDZ`, 1.65 Å, `PMID:21072165`). **Caveat 1:** Ciglitazone and CT-8 inhibit 15-PGDH **noncompetitively vs NAD+ and uncompetitively vs PGE2**, overlapping the imipramine activator site (`PMID:12220539`, `PMID:12468268`). **Caveat 2:** Potent non-TZD leads (`SW209415`, cryo-EM `8CVN` 2.4 Å, `PMID:36774348`; `9PFL`/`9PFM`, 1.65–1.88 Å, `PMID:40864846`) capture a dynamic lid via `F185`/`Y217` hinges absent in rigid docking.

| Compound | ID / Citation | Key C5 / N3 Feature | 15-PGDH `IC50` (nM) | `pChEMBL` | Notes |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Balaglitazone** | `CHEMBL2103991` | **5-benzyl** + quinazolinone, free TZD-NH | Not tested | — | PPARγ `EC50=1,350 nM` (`PMID:40186327`) |
| **Ciglitazone** | `PMID:12468268` | **5-benzyl** TZD (saturated C5) | **2,700** | 5.57 | Uncompetitive vs PGE2; closest saturated analog |
| **CT-8** | `CHEMBL599406` (`PMID:21650226`) | **5-benzylidene** + cyclohexylethoxy | **51** | 7.29 | Planar C5=C boosts potency ~50× |
| **Cmpd 2** | `CHEMBL1800138` (`PMID:21650226`) | 5-benzylidene + 3-OMe | **25** | 7.60 | Raises A549 PGE2 |
| **Cmpd 3** | `CHEMBL1800139` (`PMID:21650226`) | 5-benzylidene + 3-Cl | **8.0** | 8.10 | Peak TZD potency; `ALogP 5.22` |
| **Cmpd 4** | `CHEMBL1800140` (`PMID:21650226`) | 5-benzylidene analog | **19** | 7.72 | Improves HaCaT scratch healing |
| **N-Me Cmpd 2** | `CHEMBL1800076` (`PMID:21650226`) | **TZD N3-methyl** | **>50,000** | <4.3 | **>2,000× drop**: free TZD-NH mandatory |
| **HW201877** | `PMID:40568827` (2025) | Non-TZD naphthyridine | **3.6** | 8.44 | Orally bioavailable; IBD/IPF efficacy |

Balaglitazone preserves the essential free TZD-NH (methyl is on quinazolinone N3) but lacks the planar 5-benzylidene olefin, suggesting **high-nM to low-µM** true potency (ciglitazone-like), not `52.5 nM`. Moreover, pioglitazone/rosiglitazone **induce 15-PGDH transcription** in NSCLC (`PMID:17412838`) and pituitary/liver (`PMID:34485865`), risking feedback reversal (contrast murine CML downregulation, `PMID:28115365`). *(Retracted `PMID:22787115` / `PMID:35652223` excluded.)*

## 4. Quantitative PK, Free-Concentration Math & Safety Comparison
Human PK for balaglitazone (`%F`, `Cmax`, `AUC`, `t1/2`, `fu`, CYP/UGT, hERG, BBB) is **unpublished** (`DRF2593-307` measured serum drug levels without reporting PK parameters in the synopsis). Benchmarking against approved TZD FDA labels:

| Parameter | Balaglitazone (`CHEMBL2103991`) | Pioglitazone (`CHEMBL595`, ACTOS / `PMID:11594240`) | Rosiglitazone (`CHEMBL121`, AVANDAMET) |
| :--- | :--- | :--- | :--- |
| **Status / Dose** | Discontinued Ph 3; `10–20 mg QD` | Approved; `15–45 mg QD` | Approved (restricted); `4–8 mg QD` |
| **Oral `%F` / `Tmax`** | **Unpublished** *(est. ~80–99%)* | **83%** / `1.5–2 h` (`3–4 h` fed) | **99%** / `0.6–1.0 h` |
| **`t1/2` / `Vd/F`** | **Unpublished** | `3–7 h` (M-III/IV `16–24 h`) / `0.63 L/kg` (~44 L) | `3.9–4.3 h` / `17.6 L` (30% CV) |
| **PPB (`fu`)** | **Unpublished** *(est. >99%)* | **>99%** (`fu < 0.01`; M-III/IV >98%) | **99.8%** (`fu = 0.002`) |
| **Total `Cmax`** | **Est. `0.57–2.87 µM`** *(cap, 10–20 mg)*† | `CL/F = 5–7 L/h` (linear 15–30 mg) | **`242–254 ng/mL` (`677–711 nM`, 4 mg)** |
| **Unbound `Cmax,u`** | **Est. `2.9–11.5 nM`** *(class cap)*† | Low-nM (albumin-buffered) | **`1.35–1.42 nM`** (4 mg) |
| **Metabolism / DDI** | **Unpublished** *(likely CYP2C8/3A4, UGT)* | CYP2C8 (major), 3A4, 1A1; gemfibrozil DDI | CYP2C8 (major), 2C9; N-desmethyl, UGT/SULT |
| **CNS / BBB** | Unknown (`TPSA 90.3 Å²`; TZD anion) | Limited (nanocarriers used, `PMID:43154242`) | Limited (nanocarriers, `PMID:42016855`) |
| **Primary / Off-target** | PPARγ `EC50 1.35 µM` (`pChEMBL 5.87`, `LE 0.29`); HDAC6/SARS-CoV-2 inactive | Full PPARγ agonist | Full PPARγ agonist |
| **BBW / DILI / hERG** | No label; **hERG N/A**; 2 Ph 3 ECG shifts; class DILI | **BBW: CHF**; fatal DILI; BSEP inh. (`PMID:28486596`); bladder cancer (`PMID:29970962`, `PMID:29476615`; 2026 null `PMID:42755180`) | **BBW: CHF + MI**; hepatic, edema, anemia, fracture warnings |

†*Class-analog upper bound (`MW 395.44`, `F=1`, instant absorption):* rosiglitazone-like (`Vd/F 17.6 L`, `fu 0.002`) → `Ctotal 1.44–2.87 µM`, `Cmax,u 2.87–5.75 nM`; pioglitazone-like (`Vd/F 44.1 L`, `fu 0.01`) → `Ctotal 0.57–1.15 µM`, `Cmax,u 5.73–11.47 nM` (10–20 mg).

**`Cmax,u` Coverage Math:** vs. ciglitazone `IC50` (`2,700 nM`): **`0.0011–0.0042×`** (requires ~235–940× higher dose—guaranteed CHF/edema toxicity); vs. uncalibrated docking `Kd` (`52.5 nM`): **`0.055–0.22×`** (still sub-`IC50`); vs. PPARγ `EC50` (`1,350 nM`): `0.002–0.009×` *(genomic PPARγ engages via chronic nuclear partitioning below reporter `EC50`)*.

## 5. Phase 3 Clinical Safety Audit (`DRF2593-307`)
From the official **EMA/EudraCT CSR Synopsis** (21 Dec 2009; `EudraCT 2007-002088-29`, `NCT00515632`, `N=409` T2DM on ≥30 U/day insulin, 26 wk, DK/SE/FI) and `PMID:21328517` (HbA1c vs. placebo: `-0.99%` Bala 10 mg, `-1.11%` Bala 20 mg, `-1.22%` Pio 45 mg; `p<0.0001`):
- **Fluid/Cardiac:** **NT-proBNP increased (`p<0.05`) in all active arms** (placebo flat, all within normal range). Ankle edema rose vs. baseline in all active arms (Bala 10 mg NS vs. placebo). **Serious TEAEs (38):** Bala 10 `6`, Bala 20 `12`, Pio 45 `12`, PBO `8`. **Serious cardiac TEAEs (9):** Bala 10 `0`, Bala 20 `3`, Pio 45 `4`, PBO `2`. **HF AEOSIs:** Bala 10 `0`, Bala 20 `2`, Pio 45 `3`, PBO `2`. **IHD AEOSIs:** Bala 10 `1`, Bala 20 `3`, Pio 45 `6`, PBO `6`.
- **Thromboembolic/ECG/Renal:** **1 DVT SUSAR** (Bala 10 mg, recovered). **CV exam normal→abnormal CS:** Bala 10 **`3`**, Bala 20 **`3`**, Pio 45 `1`, PBO `0`. **ECG normal→abnormal CS:** Bala 10 **`1`**, Bala 20 **`1`**, Pio 45 `0`, PBO `0`. **Urea normal→high:** Bala 10 **`29`**, Bala 20 **`28`**, Pio 45 `20`, PBO `20`.
- **Metabolic/Bone/Oncology:** All active arms gained trunk/peripheral fat (`p<0.05`; Bala 10 gained `1.43 kg` less weight than Pio 45). Hypoglycemia: `0.72` (10 mg), `1.01` (20 mg), `0.83` (Pio), `0.45` (PBO) events/subject-month. No 26-week total-body BMD loss—too brief to exclude ≥12–24 mo TZD fracture risk. Post-hoc BALLET analyses tied ALT/Pro-C3 drops to high Pro-C3 (`PMID:27765759`) and edema to low endotrophin (`PMID:27631136`). **Active cancer and trace hematuria were excluded.**

## 6. Conclusion & Translational Alternatives
**Verdict: `REJECTED_CLINICAL_SAFETY`.** Despite preclinical promise of 15-PGDH inhibition in muscle (`PMID:33303683`), cartilage (`PMID:41308124`), NMJ (`PMID:37820010`), HSC (`PMID:40608981`), heart (`PMID:39952309`), and AD/PD (`PMID:40397680`, `PMID:42398271`), balaglitazone's **unapproved/discontinued Phase 3 status**, **human NT-proBNP/edema/DVT/CV/ECG signals**, **TZD BBW class liabilities**, **missing PK/hERG/carcinogenicity data**, **~235–940× sub-`IC50` `Cmax,u` estimate**, **paradoxical PPARγ cross-talk**, and **15-PGDH tumor-suppressor risk** (`PMID:34655851`) preclude safe aging repurposing.

**Key data gaps:** direct 15-PGDH `IC50`/`Ki`/kinetics, human PK (`%F`, `Cmax`, `fu`, `t1/2`, CYP/UGT), `hERG IC50`, long-term BMD/carcinogenicity. **Alternatives:** advance **PPARγ-sparing non-TZD inhibitors** (`SW033291`/`SW209415`, `PMID:26068857`, `PMID:36774348`; oral `HW201877`, `IC50 = 3.6 nM`, `PMID:40568827`) or **local/topical delivery**.