# Primary Audit Dossier: JNJ-38877618 (`BROAD_02340`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Compound & Target Identity
- **Candidate:** **JNJ-38877618** (synonym: **OMO-1**; `BROAD_02340`)
- **Identifiers:** `CHEMBL5095255` | PubChem `CID 57654476` | CAS `943540-74-7`
- **Structure & Physicochemical Profile:** `FC(F)(c1ccc2ncccc2c1)c1nnc2ccc(-c3ccncc3)nn12` (`C20H12F2N6`; MW `374.35 g/mol`; XLogP `2.7` [PubChem] / ALogP `3.87` [ChEMBL]; PSA `68.86 Å²`; HBD `0`, HBA `6`; rotatable bonds `3`; QED `0.4794`; ChEMBL Max Phase `1.0`).
- **Intended Aging Target:** NACHT, LRR and PYD domains-containing protein 3 (**NLRP3**, `CHEMBL1741208`, UniProt `Q96P20`).
- **Commercial / Regulatory Status:** Unapproved investigational oncology small molecule (`Max Phase 1.0`). Available **strictly as a research reagent** (e.g., Selleck `S8854`, MedChemExpress `HY-111050`); **no approved prescription or OTC formulation**.

---

## 2. In Silico Docking & MD Summary (NLRP3)
- **Docking:** Consensus `-9.837 kcal/mol` (`conf1: -10.067 kcal/mol`, `conf2: -9.607 kcal/mol`); novel scaffold relative to known NLRP3 ligands (`max_tanimoto = 0.1562`).
- **Binding Pose:** `13` total contacts (`3` polar) across `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, PHE410_A, PHE575_A, PRO352_A` in the NLRP3 NACHT pocket.
- **Molecular Dynamics:** `STABLE_BINDER` (`RMSD_mean = 1.635 Å`, `md_interaction_kcal = -25.85 kcal/mol`).

---

## 3. PubMed Novelty & ChEMBL Pharmacology / Off-Targets
- **NLRP3 Novelty (`PMID` & ChEMBL):** Zero (`0`) PubMed studies or ChEMBL bioassays link JNJ-38877618/OMO-1 to direct inhibition of **NLRP3** (`CHEMBL1741208` / UniProt `Q96P20`). While `PMID:33731699` (2021) reported stromal immune modulation (reduced neutrophil infiltration and enhanced macrophage depletion with cisplatin) in a 4T1 murine TNBC model, no inflammasome target engagement has been tested.
- **Primary Established Pharmacology (Major Off-Targets for Aging):**
  - **c-Met / HGFR Tyrosine Kinase:** Potent, selective oral ATP-competitive inhibitor (`Kd ≈ 1.4 nM`, `IC50 ≈ 2–3 nM` against wild-type and mutant c-Met). Note: `CHEMBL5095255` currently lacks curated quantitative `IC50`/`Ki` rows in the ChEMBL API (0 activity records, 1 clinical indication link to `NCT03138083` / `Neoplasms`), so biochemical potency values come from peer-reviewed oncology disclosures and reagent datasheets.
  - **OCT-2 (Organic Cation Transporter 2):** Clinically validated potent inhibition of renal tubular OCT-2 (`PMID:37260332` / `PMC10712729`), blocking active renal creatinine secretion.
  - **NCI-60 Cytotoxicity / Growth Inhibition:** In PubChem BioAssays for `CID 57654476` (78 assays), JNJ-38877618 scored `Active` in `17` human tumor cell line growth-inhibition assays (including colon, breast, ovarian, NSCLC, CNS, renal, and leukemia lines; `AID 2202623–2202678`).

---

## 4. Human Pharmacokinetics, Bioavailability & Exposure vs. Affinity
- **Clinical Trials:**
  - `NCT01964872` (`COMPLETED`, N=84 healthy male volunteers): Single and 7-day multiple ascending oral doses.
  - `NCT03138083` (`TERMINATED`, N=40 advanced solid tumors; `PMID:37260332`): Stopped early for strategic/funding reasons, not lack of efficacy or formal DLTs, after establishing RP2D.
- **Human PK (`PMID:37260332`, `PMC10712729`):**
  - Orally bioavailable with rapid absorption (`Tmax = 5–7.8 h` across BID dosing at 0 and 4–5 h) and short elimination half-life (`t1/2 = 2.5–3 h`); dose-proportional `AUC0-8h` without accumulation.
  - At the **250 mg BID RP2D**, total plasma **`Cmax = 1372 ng/mL` (`3.67 µM`)** and `AUC0-8h = 5684 h·ng/mL`.
  - **Missing PK Parameters:** Absolute human oral bioavailability (`%F`) and plasma protein binding (`fu` / **unbound plasma `Cmax`**) are **not publicly disclosed**. Even with conservative protein binding (`fu ~ 0.05–0.15`), unbound `Cmax` (~`180–550 nM`) exceeds c-Met `Kd`/`IC50` (`1.4–3 nM`) by >60–350-fold, whereas any putative NLRP3 `IC50`/`Ki` remains experimentally unmeasured.

---

## 5. Clinical Safety & Regimen Classification
- **Clinical Adverse Events (`PMID:37260332`, N=24 dose-escalation, 100–400 mg BID):**
  - `23/24` patients experienced `129` drug-related TEAEs. Most common overall: **nausea (46%; 13% SAE)**, **fatigue (42%; 4% Grade ≥3)**, **vomiting (38%; 8% Grade ≥3, 8% SAE)**, **increased blood creatinine (38%; 4% Grade ≥3, 4% SAE)**, and **headache (21%)**.
  - At the **250 mg BID RP2D** (n=7): nausea `57%` (14% SAE), vomiting `43%`, fatigue `43%` (14% Grade ≥3), blood creatinine increased `43%` (14% Grade ≥3).
  - **High-Dose Intolerability:** `350 mg BID` and `400 mg BID` were declared **unsuitable for long-term dosing** (66.7% discontinuation at 400 mg BID due to Grade 2 nausea/bilirubin↑/creatinine↑/diarrhea, Grade 3 flu-like symptoms, and Grade 2 hypersensitivity with retching/tremor). Overall GI toxicity and treatment discontinuations exceeded approved MET TKIs (capmatinib, tepotinib).
- **Mechanistic & Class Risks for Longevity:**
  - **c-Met Blockade Liability:** Potent nanomolar inhibition (`1.4–3 nM`) of c-Met/HGFR impairs physiological tissue repair, hepatocyte regeneration, and vascular homeostasis—unacceptable for aging physiology.
  - **OCT-2 Blockade Liability:** Causes reversible hypercreatininemia in ~38–43% of subjects (cystatin C and KIM-1 were negative for acute tubular injury in `PMID:37260332`, unlike earlier analogue `JNJ-38877605` which caused human-specific aldehyde oxidase-mediated crystalluria), creating renal monitoring confounders and drug-drug interaction risks (e.g., with metformin).
  - **Missing Safety Data:** No published hERG `IC50`, long-term (>1 year) DILI/carcinogenicity, or endocrine toxicity data.

### Regimen Fit Classification
**`REJECTED_CLINICAL_SAFETY`** — Unsuitable for chronic daily (`CHRONIC_DAILY_CANDIDATE`) or intermittent pulse (`INTERMITTENT_PULSE_ONLY`) geroprotective repurposing. JNJ-38877618 is an unapproved, terminated Phase 1 oncology kinase inhibitor (`NCT03138083`) with `1.4–3 nM` c-Met inhibition, potent OCT-2 blockade, `43–57%` GI/fatigue/creatinine AE rates at its oncology RP2D (`PMID:37260332`), antiproliferative activity in `17` NCI-60 lines, and zero experimental evidence of NLRP3 selectivity or potency.