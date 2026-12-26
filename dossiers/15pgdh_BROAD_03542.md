# Primary Audit Dossier: Pranlukast (`BROAD_03542`) vs. 15-PGDH (`CHEMBL1293255`)

- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(contingent on confirming sub-10 nM cell-free potency and clean LFT monitoring; unsuitable as a clean `CHRONIC_DAILY_CANDIDATE` for healthy-aging longevity due to hepatobiliary transporter liability, adult neuropsychiatric/EGPA class signals, obligate CysLT1R blockade, and systemic 15-PGDH tumor-suppressor risk)*
- **Candidate:** Pranlukast (`ONO-1078`; brand: *Onon*, *Azlaire*, *Ultair*) | **ChEMBL:** `CHEMBL21333` (parent, Max Phase 4.0) / `CHEMBL3810125` (hydrate) | **DrugBank:** `DB01411` | **CAS:** `103177-37-3` (anhydrous) / `150821-03-7` (hemihydrate)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD+] (`15-PGDH`, gene `HPGD`/`PGDH1`/`SDR36C1`, **UniProt:** `P15428`, 266 aa, **ChEMBL:** `CHEMBL1293255`, **PDB:** `2GDZ`, 1.65 Å X-ray with NAD+)
- **Docking Summary:** Consensus `-9.954 kcal/mol` (Conf1 `-9.944`, Conf2 `-9.965`), `13` contacts (`3` polar), Max Tanimoto `0.325`, `QED = 0.2944`, **MD verdict: pending (`null`)**

> **Chemical Identity QC:** Task SMILES (`O=C(Nc1cccc2c(=O)cc(-c3nn[nH]n3)oc12)c1ccc(OCCCCc2ccccc2)cc1`) matches true 8-substituted pranlukast (`CHEMBL21333`, InChIKey `NBQKINXMPLXUET-UHFFFAOYSA-N`). Note two ChEMBL curation decoys avoided here: `CHEMBL1085767` is the 7-substituted regioisomer, and `CHEMBL11350` (`MW 483.53`) is a dihydro-ring entry.

---

## 1. Executive Synthesis

Pranlukast is a genuinely **novel putative direct 15-PGDH scaffold** (0 bioactivities in ChEMBL `CHEMBL1293255`, 0 direct enzymatic inhibition papers in PubMed/EuropePMC, Max Tanimoto `0.325`) with a 30+ year human safety record in Japan and South Korea (approved March 1995; generic Rx). However, **four translational barriers** preclude calling it `PROMISING_NOVEL` prior to wet-lab validation:

1. **Unvalidated Docking Pose & Weak Drug-Likeness:** No MD simulation has been run (`md_verdict: null`), `QED` is low (`0.2944`), and the reported contact list (`ALA140`, `ALA146`, `GLN147`, `GLN148`, `ILE190`, `ILE194`, `MET213`, `NAD301`, `PHE185`, `PRO144`) lacks direct engagement of the catalytic triad (`SER138`, `TYR151`).
2. **Severe Free-Concentration Gap (`Cmax,u` vs. `Kd,pred`):** Standard oral dosing (`225 mg` BID) yields `Cmax,total ≈ 1.33 µM`, but extreme plasma protein binding (`99.7%–99.8%`, `fu = 0.002–0.003`) collapses unbound `Cmax,u` to **2.7–4.0 nM** (steady-state evening `~3–7 nM`) — **12–19× below** the optimistic Vina-implied `Kd` of `50.5 nM` at 298 K (`96.8 nM` at 310 K), giving only **5–13% peak target occupancy** if docking were exact.
3. **Eicosanoid Assay & Mechanism Confounders:** Pranlukast is a known **SLCO2A1/OATP2A1 (PGT) inhibitor** (>90% PGE2 uptake blockade; `PMID:28479361`), which *mimics* 15-PGDH inhibition in cellular assays by blocking PGE2 import prior to catabolism, and an **mPGES-1 inhibitor** (`IC50 = 2–4 µM`; `PMID:23684692`), which *opposes* 15-PGDH inhibition by suppressing PGE2 synthesis.
4. **Hepatobiliary DILI Ceiling Blocks Dose Escalation:** Dual **BSEP (`IC50 = 2.97 µM`) / MRP4 (`IC50 = 2.70 µM`)** inhibition already exceeds Morgan et al.'s `Css/IC50 ≥ 0.1` dual-hit DILI hazard threshold (`0.122` / `0.134`; `PMID:23956101`). Attempting to overcome poor solubility with phospholipid/microparticle formulations (`3.9–21.9× Cmax`) would drive hepatic exposure deep into BSEP/MRP4, CYP2C9/3A4, and mPGES-1 toxicity/confounding space.

---

## 2. Target Novelty, Eicosanoid Crosstalk & Structural SAR

### 2.1 Novelty & Confounder Matrix
| Mechanism / Target | Direction vs. 15-PGDH Inhibition | Evidence / Potency | Primary Source |
| :--- | :--- | :--- | :--- |
| **Direct 15-PGDH (`HPGD`)** | Target (direct inhibition) | **0 hits** in `CHEMBL21333` (264 acts) & `CHEMBL3810125` (2 acts); 0 EuropePMC enzymatic hits | ChEMBL / EuropePMC audit |
| **OATP2A1 / `SLCO2A1` (PGT)** | **Confounder (synergistic / mimics)** | >90% inhibition of PGE2 uptake (sub-µM–low-µM range in 636-drug FDA screen) | `PMID:28479361`, `PMID:38783936` |
| **mPGES-1 (PGE2 synthase)** | **Opposing (lowers PGE2)** | Enzymatic `IC50 = 2–4 µM`; cellular PGE2 suppression `IC50 ≈ 20 µM` | `PMID:23684692` |
| **CysLT2R -> JNK -> 15-PGDH** | Indirect (antagonist may block LTC4 induction) | LTC4 induces 15-PGDH in colon cancer cells; pranlukast is 842× selective CysLT1 > CysLT2 | `PMID:28402256`, `CHEMBL3599868` |
| **15-PGDH in Asthma (Disease Synergy)** | Translational context | 15-PGDH/15-oxoETE drives airway epithelial senescence; `SW033291` rescues asthma models | `PMID:42419638` |
| **15-PGDH in Aging** | Reference validation | Muscle rejuvenation (`PMID:33303683`), BBB/AD/TBI (`PMID:40397680`), tissue repair (`PMID:26068857`) | *Science* 2015/2021; *PNAS* 2025 |

### 2.2 Structural & Physicochemical Comparison vs. Benchmark (`SW033291`)
| Property | Pranlukast (`CHEMBL21333`) | `SW033291` (`CHEMBL4061483`) | SAR Assessment |
| :--- | :--- | :--- | :--- |
| **MW / Formula** | `481.51 g/mol` / `C27H23N5O4` | `412.61 g/mol` | Larger, elongated scaffold (+69 Da) |
| **ALogP / TPSA** | `4.63` / `123.0 Å²` | `6.18` / `61.97 Å²` | Higher polar surface area (tetrazole + amide + chromenone) |
| **HBD / HBA / RotB** | `2` / `7` / `9` (Ro5 viol: 0) | — (compact sulfoxide-thienopyridine) | High entropic penalty (`9` RotB) reduces real binding odds |
| **Ionization (`pKa`)** | Acidic tetrazole (`pKa ≈ 4.96`, anionic at pH 7.4) | Neutral | Distinct electrostatics; risk of unmodeled charge penalty |
| **15-PGDH Potency** | Predicted `Kd ≈ 50.5 nM` (298 K; ±1.5 kcal/mol = `4–636 nM`) | Measured **`Ki = 0.1 nM`**, `IC50 = 2.2–2.53 nM` | `CHEMBL4051525`, `CHEMBL4051488`, `CHEMBL5732788` |
| **Binding Pocket (`PDB: 2GDZ`)** | `ALA140`, `ALA146`, `GLN147`, `GLN148`, `ILE190`, `ILE194`, `MET213`, `NAD301`, `PHE185`, `PRO144` | `PHE185` / `ALA140` hydrophobic, `GLN148` H-bond, `SER138`/`TYR151` proximal (`PMID:34641449`) | Shares pocket tunnel walls (`ALA140`, `GLN148`, `PHE185`) + `NAD301`, **but lacks catalytic `SER138`/`TYR151` contacts** |

---

## 3. ChEMBL Pharmacology & Off-Target Profile

| Target (`ChEMBL ID`) | Readout | Potency | Selectivity / Clinical Relevance | Source |
| :--- | :--- | :--- | :--- | :--- |
| **CysLT1R** (`CHEMBL1798` / `CHEMBL5645`) | Human `IC50` (dU937 / HEK293) | `0.8–4.3 nM` *(hydrate: `23 nM`)* | Primary target; GP lung `IC50 = 0.044 nM`, `Ki = 0.8 nM`; `LTE4/LTD4 Ki = 0.63/0.99 nM` | `CHEMBL1219966`, `CHEMBL3599869`, `PMID:26200813` |
| **MRP4 / ABCC4** (`CHEMBL1743128`) | Human Sf9 vesicle `IC50` | **`2,700 nM`** | **`Css/IC50 = 0.134`** (300 mg QD) — DILI risk factor | `CHEMBL4028924`, `CHEMBL4029219`, `PMID:23956101` |
| **BSEP / ABCB11** (`CHEMBL6020`) | Human Sf9 vesicle `IC50` | **`2,970 nM`** | **`Css/IC50 = 0.122`** (300 mg QD) — dual-hit DILI hazard | `CHEMBL4028921`, `CHEMBL4029218`, `PMID:23956101` |
| **DRD1** (`CHEMBL2056`) | Binding `AC50` | `2,880 nM` *(CRO)* / `10,060 nM` | CNS secondary screen (~700× > `Cmax,u`) | `CHEMBL5291780`, `PMID:37468498` |
| **CysLT2R** (`CHEMBL4330`) | Human HEK293T `IC50` | `3,620 nM` | 842× selective vs. CysLT1R | `CHEMBL3599868`, `PMID:26200813` |
| **CYP2C9 / CYP2C8** | HLM reversible `Ki` | `3.82–3.90 µM` | `[I]in,max,u/Ki = 0.004`; low DDI at 225 mg BID | `PMID:15370959`, `PMID:19336906` |
| **GPR17** (`CHEMBL1075162`) | Binding `Ki` | `4,060 nM` | Oligodendrocyte/neuroinflammation receptor | `CHEMBL3269457`, `PMID:24900835` |
| **CYP3A4** | HLM reversible `Ki` | `4.1 µM` | `[I]in,max,u/Ki = 0.003`; substrate (non-dominant) | `PMID:19336906` |
| **HTR1A / DRD3 / OPRM1** | Binding `AC50` | `4,100` / `4,450` / `4,640 nM` | Secondary pharmacology panel | `CHEMBL5291815`, `5291782`, `5291855` |
| **PGR / PDE4A / FXR / AR** | `AC50` / `EC50` | `6.2` / `8.2` / `15.0` / `17.5 µM` | Weak nuclear receptor / PDE off-targets | `CHEMBL5291863`, `5291857`, `4365155`, `5291749` |
| **PTGS1 (COX-1)** (`CHEMBL221`) | `AC50` | `26,690 nM` (`>30 µM` repeat) | Negligible COX-1 inhibition | `CHEMBL5291869`, `CHEMBL5291871` |
| **MRP2 / MRP3** (`CHEMBL5748`/`5918`) | Sf9 vesicle `IC50` | `>133,000 nM` | Clean on MRP2/MRP3 | `CHEMBL4028922`, `CHEMBL4028923` |

*Other published non-ChEMBL off-targets:* **LRRC8/VRAC** (~50% max block; `PMID:31390227`), **CD49f/α6β1 integrin** (`PMID:32494122`, `PMID:42697433`), bacterial **GtfC** (`PMID:42143051`), **PD-L1** homodimerization (`PMID:39411933`). **hERG (`KCNH2`):** No IC50 recorded in ChEMBL.

---

## 4. Human Oral PK, Delivery & Free-Concentration Math

| Parameter | Value / Profile | Evidence / Notes |
| :--- | :--- | :--- |
| **Approved Regimen** | `225 mg` PO BID (`450 mg/day`), post-meal | PMDA *Onon* label; generic JP/KR (`PMID:12699401`) |
| **Aqueous Solubility** | **`1.03 ± 0.32 µg/mL`** | BCS Class II/IV-like (`SL-E`; `PMID:26307829`, `PMID:41087674`) |
| **Oral Bioavailability (`%F`)** | **Low:** `≥12.5%` absorbed post-meal (human); `~4.3%` absolute `%F` (rat) | Fed/fasted clinical `AUC` ratio `1.3`; `FaSSIF/FeSSIF = 9.1` (`PMID:41087674`) |
| **Chrono-PK & Accumulation** | `AUC +56%`, `Cmax +14%` evening vs. morning; repeat-dose `AUC 1.6×` | `PMID:9296325` (300 mg high-fat); `PMID:9010703` (112.5–675 mg BID; trough up to 14× eve/AM) |
| **Elderly PK** | `AUC` ratio `1.00 [0.71–1.41]`; `Cmax` ratio `0.93 [0.66–1.33]` | No age/sex adjustment required (`PMID:8880285`, mean 70.4 vs. 30 yr) |
| **`Tmax` / `t1/2`** | `Tmax = 2–6 h` (median `4.5 h`) / **`t1/2 ≈ 1.15–2.8 h`** | Short half-life necessitates BID dosing; secondary absorption peaks (`PMID:9010703`) |
| **Total `Cmax` (225 mg SD)** | **`642.3 ± 151.0 ng/mL`** (`1.33 ± 0.31 µM`, MW 481.51; `1.31 µM` reported) | PMDA/KEGG clinical PK summary; non-proportional >450 mg |
| **PPB / `fu`** | **`99.7%–99.8%`** (predominantly albumin) → **`fu = 0.002–0.003`** | PMDA/KEGG ultrafiltration; `[I]in,max,u ≈ 12–16 nM` implied by `PMID:19336906` |
| **Metabolism & DDI** | Oxidative CYP3A4 (<50% inhibited by ketoconazole/mAb); minor UGT/CYP | Clarithromycin DDI: `AUC GMR 1.06 [0.91–1.24]`, `Cmax 1.17 [0.95–1.45]` (`PMID:19122337`) |
| **CNS / BBB Penetration** | Detected in mouse brain by LC-MS/MS; human CSF/Kp,uu unquantified | High `TPSA = 123 Å²` & anionic tetrazole limit passive BBB flux |

### Free-Concentration vs. Affinity Math (`ΔG = -9.954 kcal/mol → Kd,298K = 50.5 nM`; `Kd,310K = 96.8 nM`)
| Dosing / Formulation Scenario | `Cmax,total` | `Cmax,u` (`fu = 0.002–0.003`) | `Cmax,u / Kd(50.5 nM)` (Peak Occ.) | `Cmax,tot / BSEP IC50` (`2.97 µM`) | `Cmax,tot / MRP4 IC50` (`2.70 µM`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **225 mg PO SD (PMDA)** | `1.33 µM` | **`2.67–4.00 nM`** | `0.05–0.08×` (`5.0–7.3%`) | `0.45×` *(SS `Css` ratio: `0.122`)* | `0.49×` *(SS `Css` ratio: `0.134`)* |
| **225 mg BID SS + Eve (`1.82×`)** | `2.43 µM` | **`4.87–7.30 nM`** | `0.10–0.14×` (`8.8–12.6%`) | `0.82×` | `0.90×` |
| **Microparticle (`3.9×`, `PMID:26150699`)** | `5.20 µM` | `10.4–15.6 nM` | `0.21–0.31×` (`17–24%`) | **`1.75×` (DILI hazard)** | **`1.93×` (DILI hazard)** |
| **Phospholipid PPC (`21.9×`, `PMID:26307829`)** | `29.2 µM` | `58.4–87.6 nM` | `1.16–1.73×` (`54–63%`) | **`9.83×` (severe DILI/CYP)** | **`10.81×` (severe DILI/CYP)** |

*Takeaway:* At approved doses, `Cmax,u` covers **CysLT1R** (`0.6–5× IC50`) cleanly but reaches only **5–13% peak occupancy** on 15-PGDH even at the optimistic `50.5 nM` docking estimate (`<1%` if true `IC50 ≥ 0.5 µM`). **Formulation boosting (phytosome/PPC/nanosizing) is NOT a safe workaround** because it breaches BSEP/MRP4, CYP2C9/3A4 (`Ki = 3.82–4.1 µM`), and mPGES-1 (`IC50 = 2–4 µM`) thresholds simultaneously.

---

## 5. Clinical Safety, Pharmacovigilance & Regimen Fit

| Safety Domain | Finding | Regulatory / Evidence Basis |
| :--- | :--- | :--- |
| **FDA/EMA Boxed Warning** | **None for pranlukast** (not FDA/EMA-approved); *cf.* **montelukast 2020 FDA Boxed Warning** (neuropsychiatric) | JP/KR PMDA label (*Onon*) |
| **Hepatotoxicity / DILI** | **Clinically significant risk:** PMDA lists hepatic dysfunction & jaundice (AST/ALT/ALP ↑); dual BSEP/MRP4 `Css/IC50 ≥ 0.1` (`0.122`/`0.134`) correlates with ~100% human liver injury signal | PMDA *Onon* insert; `PMID:23956101` *(less hepatotoxic than zafirlukast, VigiAccess ROR 5.87, `PMID:42745939`)* |
| **Neuropsychiatric (NPE)** | Lower spontaneous ADR disproportionality than montelukast (WHO VigiAccess ROR `0.03–1.82` vs. `1.22–19.41`, `PMID:42745939`; Korea KAERS, `PMID:35278057`), **but** 10-yr Korean cohort found adult NPE **OR = 1.25 [1.15–1.35]** within 6 mo (montelukast OR `1.31 [1.21–1.41]`) | `PMID:39299666`; meta-analysis adult LTRA `RR = 1.30 [1.08–1.56]`, `PMID:42147306` |
| **Vasculitis (EGPA)** | Rare class signal across FAERS/JADER/CVAR (median onset 233 d; 11/95 published LTRA-EGPA cases involved pranlukast) | `PMID:41801966`, `PMID:42969448` |
| **Hypersensitivity / GI** | GI disorders are #1 ADR (29.7% of 2,724 WHO VigiAccess entries); rare anaphylactic shock (`PMID:26922938`) and SJS | `PMID:42745939`, PMDA *Onon* label |
| **hERG / QT / Genotox / Repro** | No clinical QT/hERG warning; negative Ames, micronucleus, rodent carcinogenicity, and teratogenicity; human 1st-trimester cohorts reassuring | PMDA preclinical/post-marketing summaries |
| **Target-Mechanism (Cancer)** | `15-PGDH` (`HPGD`) is a **colorectal tumor suppressor**; chronic sustained systemic PGE2 elevation raises neoplasia/angiogenesis risk | `PMID:28402256` |

- **Clinical Trials (CT.gov, n=5):** `NCT00127647` (Ph3 AR, completed), `NCT01539304` (Ph3 pediatric PAR, completed), `NCT00410735` (Ph3 chronic sinusitis, completed), `NCT07231861` (Ph1 BE, completed), `NCT03826485` (Ph1 PK, unknown).
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** (never chronic daily unsupervised longevity dosing). Requires baseline/periodic LFTs and psychiatric screening if tested clinically.

---

## 6. Commercial / Access Status & Decisive Next-Step Experiments

- **Access:** **Rx-only generic** in Japan & South Korea (approved 1995; *Onon* + generics); **not OTC** and **not FDA/EMA-approved**. Research API (`CAS 103177-37-3`) widely stocked by MedChemExpress, Cayman, TCI Chemicals, Fisher (~$121–133/100 mg; ~€86/100 mg TCI).
- **Go / No-Go Gatekeeper Experiments:**
  1. **500 ns Explicit-Solvent MD + MM/GBSA** on `PDB: 2GDZ` to verify tetrazole/chromenone stability vs. `SER138`/`TYR151`/`GLN148` and `NAD+`.
  2. **Cell-Free Purified Recombinant Human 15-PGDH (`P15428`) NAD+-Coupled Enzymatic Assay** (± `SW033291` control, **10 nM–30 µM** curve) to eliminate `SLCO2A1`/`mPGES-1` cellular confounding, plus **orthogonal DSF/SPR**.
  3. **Kill Criterion:** Terminate pranlukast repurposing if cell-free `IC50 > 50 nM` (unachievable at safe `Cmax,u = 2.7–7 nM` without violating the BSEP/MRP4 DILI ceiling). If `IC50 ≤ 20 nM`, explore neutral/non-anionic **tetrazole-replacement analogs** to lower PPB (`fu > 0.05`), shed `CysLT1R`/BSEP/MRP4 liability, and test **pulsed** tissue-regeneration dosing.