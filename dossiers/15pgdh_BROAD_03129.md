# Tier 1 Primary Audit: Obatoclax (`BROAD_03129`) vs 15-PGDH (`CHEMBL1293255`)

## Executive Decision
- **Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(fails both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` criteria)*
- **Candidate:** Obatoclax (free base `CHEMBL408194`; clinical mesylate salt `CHEMBL2107358`, `GX15-070MS`) — synthetic prodiginine/pyrrolylpyrromethene pan-BCL-2 BH3-mimetic.
- **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`).
- **Docking Snapshot:** Consensus `-9.905 kcal/mol` (`conf1` `-9.928`, `conf2` `-9.882`), `max_tanimoto = 0.1529`, `QED = 0.7346`, `13` contacts (`1` polar); **no MD validation performed** (`md_verdict: null`).

Obatoclax is a **structurally novel virtual hit** against 15-PGDH with zero prior direct publications or ChEMBL target records. However, it is **categorically disqualified** for anti-aging 15-PGDH repurposing: it is an **unapproved, IV-only, poorly soluble, BBB-penetrant cytotoxic oncology agent** (sole Phase 3 trial `NCT01563601` withdrawn at n = 0) associated with **dose-limiting CNS neuropsychiatric toxicity** (somnolence, euphoria, ataxia, confusion, psychosis), **sub-micromolar broad cytotoxicity** (median IC50 = `373.8 nM`, p10 = `28.5 nM` across 663 assays), **myelosuppression**, **ECG QTc/cardiac events**, **AhR-driven CYP1A1/1A2/ABCG2 induction**, and **estimated unbound plasma `Cmax,u` (1.8–8.8 nM, `fu` unmeasured) 6–60× below even its optimistic docking-implied `Kd`**.

---

## 1. Chemical Identity, Registry & Access Verification

| Field | Free Base (`obatoclax`) | Clinical Salt (`obatoclax mesylate`) |
| :--- | :--- | :--- |
| **ChEMBL IDs** | `CHEMBL408194` (also tautomer `CHEMBL4525540`) | `CHEMBL2107358` (also tautomer `CHEMBL4777255`) |
| **CAS Registry No.** | `803712-67-6` (ref: `PMID:34188113`; Wikipedia/CAS) | `803712-79-0` (Wikidata `Q27256844`) |
| **FDA SRS UNII / DB / ChEBI** | `QN4128B52A` / DrugBank `DB12191` / BindingDB `50376902` | `39200FJ43J` / ChEBI `CHEBI:752588` |
| **PubChem CID (stereoisomer set)** | `11404337` (among isomers returned for `803712-67-6`) | `16681698` (among isomers returned for `803712-79-0`) |
| **Formula / MW** | `C20H19N3O` / `317.39 g/mol` | `C21H23N3O4S` / `413.50 g/mol` |
| **ChEMBL PhysChem** | `ALogP 4.49`, `LogD7.4 2.55` (`CHEMBL3301361`), `PSA 53.17 Å²`, `HBD 2`, `HBA 2`, `Ro5 viol. 0`, `QED 0.73` | Same free-base core; `PubChem XLogP 3.3`, `TPSA 49.4 Å²` (isomer record) |
| **InChIKey (ChEMBL)** | `RFTSSZJZXOSICM-GRSHGNNSSA-N` | `ZFKXDVMHNXPEIY-PEZBNFGJSA-N` |
| **Regulatory / OTC Status** | **Investigational only — NOT FDA/EMA approved, NOT OTC, NO generic drug** (`openFDA` 404; USAN stem `-toclax`, 2005) | Discontinued after Gemin X → Cephalon → Teva acquisition |
| **Lab Vendor Access** | Research chemical only (e.g., `Molport-046-849-584`) | Research chemical only (`Molport-009-198-790`); clinical supply shortage noted in `NCT00719901` |

*SMILES audit:* Submitted SMILES `COC1=CC(c2cc3ccccc3[nH]2)=N/C1=C\c1[nH]c(C)cc1C` matches `CHEMBL408194` canonical SMILES exactly.

---

## 2. Target Novelty, Binding-Site Analysis & Known Pharmacology

### 2.1 15-PGDH Novelty Check
- **ChEMBL `CHEMBL1293255`:** **0** bioactivity records for `CHEMBL408194`, `CHEMBL2107358`, `CHEMBL4525540`, or `CHEMBL4777255`.
- **PubMed & EuropePMC:** **0** title/abstract hits for `(obatoclax OR GX15-070 OR prodigiosin)` combined with `(15-PGDH OR HPGD OR 15-hydroxyprostaglandin)` (`epmc_15pgdh_abs` = 0; `epmc_prodigiosin_15pgdh` = 0). Four full-text co-mentions (`PMID:34721764`, `PMID:43032062`, `PMID:34947835`, `PMC9931687`) are broad autophagy/multi-omics reviews or abstract compendia—none report 15-PGDH inhibition or direct binding. One `PGE2`/`COX-2` abstract hit (`PMID:39911136`) concerns an unrelated ER-targeted ibuprofen derivative.
- **Conclusion:** **Structurally and literature-novel hypothesis** (`max_tanimoto = 0.1529` vs known 15-PGDH inhibitors), though unvalidated experimentally.

### 2.2 Structural Pose vs UniProt `P15428` Active Site
Human 15-PGDH (266 aa; crystal structure `PDB:2GDZ`, 1.65 Å with `NAD+`) carries catalytic proton-acceptor **`Tyr151`**, substrate-binding **`Ser138`** and **`Gln148`**, and `NAD+`-binding motifs (`aa 12–20, 36–37, 63–65, 91, 151–155, 186–188`; UniProt `P15428`). Obatoclax's docked contacts (`SER138_A, GLN148_A, NAD302_A, LEU139_A, MET143_A, PRO144_A, PRO183_A, GLY184_A, PHE185_A, MET213_A`) engage the substrate/cofactor cleft (`SER138`, `GLN148`, `NAD+`) and adjacent hydrophobic wall, **but lack reported interaction with catalytic `TYR151` or `LYS155`**, and only **1 polar contact** is formed (`13` total). The planar lipophilic pyrrolylpyrromethene-indole core likely benefits from nonspecific hydrophobic/π-stacking scoring against `PHE185` and `NAD+`—warranting caution absent biochemical/MD confirmation.

### 2.3 Benchmark & Off-Target Pharmacology (`ChEMBL`)

| Target / Readout | ChEMBL ID | Metric & Potency | Assay / Source |
| :--- | :--- | :--- | :--- |
| **15-PGDH (ref. SW033291)** | `CHEMBL4061483` / `CHEMBL1293255` | `Ki = 0.1 nM` (`pChEMBL 10.00`), `IC50 = 1.23–2.53 nM` | `PMID:28398755` (`CHEMBL4049436`), `CHEMBL5214995`, `CHEMBL5726493`, `CHEMBL5726509` |
| **15-PGDH (obatoclax)** | `CHEMBL408194` / `CHEMBL1293255` | **No experimental data** *(docked `-9.905 kcal/mol` → `Kd ≈ 54.9 nM` at 298 K; `104.8 nM` at 310 K)* | Docking only (no MD) |
| **BCL-2** | `CHEMBL4860` | `Ki = 200 nM` (`CHEMBL6103561`) to `1,110 nM` (`CHEMBL4396893`); `EC50 = 300 nM` ELISA (`PMID:23047228`) | `PMID:39708769`, `PMID:31129454`, `PMID:23047228` |
| **MCL-1** | `CHEMBL4361` | `Ki = 1,000–2,000 nM`; `IC50 = 2,900 nM`; `EC50 = 500 nM` ELISA | `PMID:18040043` (`CHEMBL1147088`), `PMID:23047228`, `PMID:29407973` |
| **BCL-XL** | `CHEMBL4625` | `Ki = 4,690 nM` (also `1,000 nM` FP in `CHEMBL1147088` tagged under `CHEMBL3817`); `EC50 = 900 nM` | `PMID:18040043`, `PMID:23047228`, `PMID:31129454` |
| **BCL-W / BFL-1 (A1) / BCL-B** | `CHEMBL4677` / `6044` / `5988` | `Ki = 1,000–7,010 nM` (BCL-W), `1,000 nM` (A1, BCL-B); `EC50 = 600 nM` (A1) | `PMID:18040043`, `PMID:23047228`, `PMID:31129454` |
| **Adenosine A1 receptor** | `CHEMBL226` | `Ki = 5,000 nM` (`pChEMBL 5.30`) | `CHEMBL4396893` (`PMID:31129454`) |
| **Asp/Asn β-hydroxylase (ASPH)** | `CHEMBL4680030` | `IC50 = 11.9–16.4 µM` (`CHEMBL4777255`) | ChEMBL automated record |
| **Cell-panel cytotoxicity (n=663)** | `CHEMBL2107358` | **Min `0.03 nM` (KARPAS-45), p10 `28.5 nM`, Median `373.8 nM`, p90 `4,690 nM`** | Sanger/GDSC `IC50` screen |
| **Primary immune / anti-parasitic** | `CHEMBL612558` / `CHEMBL364` | Mouse splenic lymphocyte toxicity `IC50 < 125 nM`; *P. falciparum* `IC50 = 4.25–4.95 µM` | `PMID:21736388` (`CHEMBL1811838`) |
| **hERG (`KCNH2`)** | `CHEMBL240` | **No experimental IC50 in ChEMBL** | Data gap (see QTc below) |

*Mechanism caveat:* Beyond BH3 mimetism, obatoclax's poor solubility complicates classical binding assays (`PMID:26231047`), and it kills cells via **BAX/BAK-independent lysosome neutralization / necrosis** (`PMID:27144341`), **autophagy-dependent necroptosis** (`PMID:28947954`, `PMID:23393050`), **MCL-1-mediated DNA-repair disruption**, and **p38/p21 cell-cycle arrest** (`PMID:24788582`). Separately, *in vitro* autophagy induction rescued mutant FUS-ALS iPSC neurons at nM concentrations (`PMID:37759469`)—relevant to fatal neurodegeneration, **not** chronic systemic 15-PGDH inhibition in aging muscle/organs.

---

## 3. Clinical Development, Human PK & Free-Concentration Math

### 3.1 Clinical Trial Landscape (`ClinicalTrials.gov`: n = 20 trials)
**All 20 registered trials administered obatoclax mesylate exclusively intravenously (IV)** (1 h, 3 h, or 24 h infusions; 12 Completed, 6 Terminated, 2 Withdrawn). Note: `NCT00724841` (terminated, n = 1) is primarily a GMX1777 trial mis-tagged in its intervention text.
- **Phase 3 `NCT01563601`** (Cephalon/Teva; carboplatin/etoposide ± 30 mg fixed-dose IV obatoclax d1–3 q21d in ES-SCLC): **WITHDRAWN (n = 0, "Business Decision")** after randomized Phase 2 `NCT00682981` (n = 155 treated; `PMID:24997137`) failed to significantly improve ORR (62% vs 53%, 1-sided p = 0.143), PFS (5.8 vs 5.2 mo), or OS (10.5 vs 9.8 mo; HR 0.823, p = 0.121).
- **Single-agent Phase 2 failures:** Myelofibrosis (`NCT00360035`, `PMID:20709666`: 0% CR/PR, n = 22), untreated MDS (`NCT00413114`, `PMID:25052051`: 8% response, terminated early), elderly AML (`NCT00684918`, `PMID:25285531`: 0% CR).

### 3.2 Quantitative Human PK & Oral Bioavailability Table

| Parameter | Value / Status | Route / Conditions | Evidence Source |
| :--- | :--- | :--- | :--- |
| **Human Oral Bioavailability (`%F`)** | **Not determined / IV-only** | Poor aqueous solubility; IV formulated in **PEG 300 + polysorbate 20** | `PMID:20538761`, `PMID:26231047`, CT.gov |
| **Clinical MTD / Regimens** | **1.25 mg/m²** (1-h IV wkly); **20 mg/m²** (3-h IV wkly); **28 mg/m²** (3-h IV q3w); **20 mg/d** (3-h ×3d, elderly AML); **30 mg/d** (3-h ×3d + CbE); **60 mg/24h** q2w | All IV infusions; oral/phytosome/sublingual formulations unstudied | `PMID:20538761`, `PMID:18931344`, `PMID:25285531`, `PMID:22333598`, `PMID:20709666` |
| **Total Plasma `Cmax`** | **`176 nM`** (≈ `55.9 ng/mL` free base; `72.8 ng/mL` mesylate) | Recommended adult dose (LC-MS total drug, bound + unbound) | `PMID:23393050`, `PMID:20538761` |
| **PK Proportionality** | Dose-proportional `Cmax`/`AUC` (3-h IV); <proportional (1-h IV); no accumulation over 5 weekly doses | Triphasic decline (`t1/2α` = **0.26–0.41 h**, rapid distribution) | `PMID:18931344`, `PMID:20538761` |
| **Terminal Half-life (`t1/2z`)** | **10.6–45.5 h** (GX001, 1-h IV); **~34 h** (GX005, 3-h IV) | Human plasma, noncompartmental | `PMID:20538761` (`PMC3703245`) |
| **Clearance (`CL`)** | **46.3–135.2 L/h/m²** (~**83–243 L/h** at 1.8 m² BSA) | Very high clearance (exceeds typical liver blood flow; extrahepatic/tissue uptake possible) | `PMID:20538761` (`PMC3703245`) |
| **Volume of Distribution (`Vss`)** | **221.1–1,981.2 L/m²** (~**398–3,566 L** at 1.8 m²) | Extensive tissue distribution (also CNS) | `PMID:20538761` (`PMC3703245`) |
| **Rat Hepatocyte `CLint`** | **`22.39 µL·min⁻¹·(10⁶ cells)⁻¹`** | *In vitro* hepatic clearance (moderate-to-high) | `CHEMBL3301361` |
| **Plasma Protein Binding (`fu`)** | **Not reported in retrieved primary sources** | `ALogP 4.49` + rapid `t1/2α` suggest high binding (sensitivity `fu = 0.01–0.10`) | `PMID:20538761` |
| **Metabolism / DDI (Phase I/II)** | **UGT/SULT/CYP human pathways not published**; induces **`CYP1A1`, `CYP1A2`, `ABCG2` 5–7× via AhR in nM range**; inhibits P-gp/BCRP/CYPs only above plasma levels | LS180 cells / reporter assays | `PMID:26255619` |
| **CNS / BBB Penetration** | **High / clinically proven** | Acute infusional euphoria, somnolence, ataxia, psychosis; murine brain-penetrant rescue | `PMID:20538761`, `PMID:22333598`, `PMID:37759469` |

### 3.3 Explicit Free-Concentration (`Cmax,u`) vs Target Affinity Math
- **Total adult peak `Cmax` (IV):** `176 nM` (`176 × 317.39 / 1000 = 55.86 ng/mL` free base; `72.78 ng/mL` mesylate; `PMID:23393050`).
- **Docking-implied thermodynamic `Kd`** (`ΔG = -9.905 kcal/mol`, `Kd = exp(ΔG/RT)`): **`54.9 nM`** (298 K) or **`104.8 nM`** (310 K).
- **Sensitivity table (`fu` unmeasured):**
  - If `fu = 0.01` (99% bound, typical lipophilic basic heterocycle): **`Cmax,u = 1.76 nM`** → **`31×` to `60×` BELOW docking `Kd`** (`55–105 nM`).
  - If `fu = 0.05` (95% bound): **`Cmax,u = 8.80 nM`** → **`6.2×` to `11.9×` BELOW docking `Kd`**.
  - If `fu = 0.10` (90% bound): **`Cmax,u = 17.6 nM`** → **`3.1×` to `6.0×` BELOW docking `Kd`**.
- **Therapeutic index collapse:** At the exact same **IV-only** exposure (`Cmax,total = 176 nM`), plasma concentrations sit at **`0.47×` median cancer-cell cytotoxicity `IC50` (`373.8 nM`)**, **`6.2×` ABOVE the p10 cytotoxic `IC50` (`28.5 nM`)**, **inside the nanomolar AhR-induction range** (`PMID:26255619`), and **above the threshold producing acute CNS toxicity** (57–87% euphoria/somnolence)! *Meanwhile, oral delivery is unviable without complete reformulation, and even lipid/phytosome/sublingual delivery cannot fix intrinsic systemic cytotoxicity, BBB neurotoxicity, or AhR induction.*

---

## 4. Clinical Safety, Toxicity & Target-Biology Mismatch

| Safety Domain | Clinical / Preclinical Finding | Severity & Incidence / Evidence |
| :--- | :--- | :--- |
| **CNS / Neuropsychiatric** | Euphoria/mood alteration, somnolence, dizziness, ataxia, confusion, memory impairment, extrapyramidal disorder, **psychosis** | **Primary DLT across trials.** Euphoria `57–63%`, dizziness `60%`, somnolence up to `87%` (combo); Grade 3 DLTs at `1.25–2.5 mg/m²` (1-h IV) & `30 mg/d` (3-h ×3d); single-agent psychosis/confusion `1/3` (`NCT00918931`); `NCT00521144` ataxia SAE `5/22`, all-grade `16/22` (`PMID:20538761`, `PMID:25285531`, `PMID:24679008`, `PMID:25052051`) |
| **Cardiac / QTc / hERG** | Automated ECG **QTc prolongation**, **Grade 3 QTc** (n = 3, confounded by baseline QTc), dose delay for QTc; **Grade 3 heart failure**; **AFib & AFlutter SAEs** | `PMID:19088047` (cited in `PMC4186779`), `PMID:21620511`, `PMID:20709666`, `NCT00521144` (`1/22` each AFib/AFlutter). **No hERG IC50 found (`CHEMBL240`).** |
| **Hematologic / Cytotoxic** | Anemia, thrombocytopenia, lymphopenia, neutropenia, febrile neutropenia | Grade 3/4: anemia `21–27%`, thrombocytopenia `13–22%`, lymphopenia `20%`, febrile neutropenia `16%` w/ docetaxel (`PMID:20538761`, `PMID:20709666`, `PMID:25052051`, `PMID:24346101`). Mouse lymphocyte `IC50 < 125 nM` (`PMID:21736388`) |
| **Hepatic / DILI** | AST, ALT, ALP, and bilirubin SAE elevations | `NCT00521144` (+topotecan): AST `3/22`, ALT `2/22`, ALP `2/22`, bilirubin `1/22` (confounded by combo/disease; no formal DILI label) |
| **DDI / AhR Carcinogenic Risk** | **AhR activation (nM range)** → 5–7× induction of `CYP1A1`, `CYP1A2`, `ABCG2` (BCRP) | `PMID:26255619` (major DDI & chronic-exposure liability) |
| **Black-Box / Reprotox / Label** | **None issued** (never approved) | Preclinical repro/carcinogenicity uncharacterized publicly |
| **Electrolytes / Other** | Hyponatremia (Grade 3/4 `14%`), fatigue (`11%`), nausea (`38%`), diarrhea (`25%`) | `PMID:20538761`, `PMID:25052051` |

**Translational mismatch for 15-PGDH (`HPGD`) aging indications:** Preclinical 15-PGDH inhibition elevates tissue `PGE2` to regenerate aged skeletal muscle (`PMID:43176735`, `PMID:42228536`), heart (`PMID:39952309`), and liver (`PMID:40643509`)—an indication demanding a **non-cytotoxic, peripherally restricted, well-tolerated oral agent** akin to the `0.1 nM` benchmark `SW033291` (`PMID:28398755`). Obatoclax is the opposite on every translational axis: IV-only, PEG/polysorbate-formulated, neurotoxic across the BBB, broadly cytotoxic, myelosuppressive, and AhR-activating. Even if biochemical 15-PGDH binding were confirmed *in vitro*, it would serve **at most** as an unoptimized academic scaffold seed (requiring complete medicinal-chemistry de-risking away from prodiginine cytotoxicity/ionophore/BBB liabilities), never a clinical repurposing candidate.

---

## 5. Key Missing Data & Verification Notes
- Unmeasured human **oral `%F`**, **plasma protein binding (`fu`)**, **Phase I/II CYP/UGT/SULT metabolic clearance**, and **hERG patch-clamp `IC50`**.
- **No experimental 15-PGDH enzyme assay (`IC50`/`Ki`) or MD simulation** performed.
- No regulatory FDA/EMA label exists; safety synthesis integrates peer-reviewed Phase I/II publications and `ClinicalTrials.gov` results (`NCT00521144`, `NCT00918931`, `NCT00719901`).

## 6. Bottom Line
**Do not advance `15pgdh_BROAD_03129` (obatoclax) for repurposing or MD follow-up.** Reject cleanly on clinical safety, route/PK infeasibility, and unfavorable `Cmax,u`/toxicity margin (`REJECTED_CLINICAL_SAFETY`).