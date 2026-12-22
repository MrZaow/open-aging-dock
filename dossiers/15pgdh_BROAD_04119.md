# Tier 1 Primary Audit: STA-5326 (Apilimod) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Verdict
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification**: **`INTERMITTENT_PULSE_ONLY`** (conditional on proving sub-nanomolar 15-PGDH potency; **`CHRONIC_DAILY_CANDIDATE` is disqualified** by potent picomolar off-target PIKfyve inhibition, lysosomal/autophagy disruption, and IL-12/IL-23 immunomodulation; downgrade to `REJECTED_CLINICAL_SAFETY` if experimental 15-PGDH IC50 exceeds ~1–5 nM).
- **Candidate Identity**: **STA-5326** (Apilimod / LAM-002A; `CHEMBL4297643` free base, `CHEMBL6067997` mesylate; PubChem CID `10173277`; CAS `541550-19-0`; SMILES: `Cc1cccc(/C=N/Nc2cc(N3CCOCC3)nc(OCCc3ccccn3)n2)c1`).
- **Commercial / Regulatory Status**: Investigational Phase 2 small molecule (not FDA-approved, not OTC/supplement; available only as a research reagent or via clinical trials).

---

## 2. Target Biology & PubMed Novelty
- **Target**: Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*, `CHEMBL1293255`, UniProt `P15428`). Inhibiting 15-PGDH elevates local PGE2, rejuvenating aged skeletal muscle mass/strength (`PMID:33303683`) and promoting articular cartilage regeneration (`PMID:41308124`).
- **Novelty Check**: PubMed search for `(apilimod OR STA-5326) AND (15-PGDH OR HPGD OR hydroxyprostaglandin)` yielded **0 publications**, and ChEMBL contains **zero** bioactivity records for `CHEMBL4297643` against `CHEMBL1293255`.
- **In Silico Docking & MD Metrics**:
  - Consensus binding energy: **`-10.194 kcal/mol`** (`conf1`: `-10.043 kcal/mol`, `conf2`: `-10.345 kcal/mol`).
  - Scaffold novelty: `max_tanimoto = 0.2651` vs. known 15-PGDH ligands; `QED = 0.4444` (`MW = 418.50 Da`, `XLogP = 3.8`, `PSA = 84.76 Å²`, 0 Ro5 violations).
  - Binding pocket: `18` total contacts (`3` polar) engaging `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`, and cofactor `NAD301_A`.
  - MD simulation: `STABLE_BINDER`, mean RMSD `2.843 Å`, interaction energy `-34.11 kcal/mol`.
- **Gap**: Purely computational hypothesis; enzymatic `IC50`/`Ki` against recombinant human 15-PGDH (`P15428`) is unmeasured.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
STA-5326/apilimod is a **first-in-class picomolar-to-low-nanomolar inhibitor of PIKfyve** (`CHEMBL1938222`), originally developed as an oral IL-12/IL-23 production inhibitor:
- **PIKfyve Potency (`CHEMBL1938222`)**:
  - Biochemical binding `Kd = 0.075 nM` (human partial-length PIKfyve; `75 nM` in a separate recombinant assay).
  - Cellular NanoBRET `IC50 = 0.309–0.312 nM` (HEK293) and `4.0 nM` (HEK293T).
  - Biochemical enzymatic `IC50 = 3.4–15.0 nM` (`CHEMBL5108045`).
- **Secondary Antiviral Effects (host PIKfyve-dependent)**: Ebola/Marburg `IC50 = 10.0 nM` in human macrophages (`PMID:28403145`); SARS-CoV-2 `IC50 = 7.0 nM` (A549-ACE2) / `EC50 = 23.0 nM` (Vero E6). Inactive on HDAC6 (`CHEMBL1865`, `1.14–4.44%` inhibition) and SARS-CoV-2 3CL-Pro (`10.54%` at 20 µM).
- **Cellular Lysosomal & Autophagy Toxicity**: PIKfyve blockade causes profound endolysosomal swelling, impaired lysosomal enzyme maturation, incomplete autophagosome clearance, and altered mitochondrial/redox homeostasis (`PMID:28350209`, `PMID:43050875`):
  - `97.3–100%` cytoplasmic vacuolization at `100 nM` in MDA-MB-231 (`CHEMBL400`) and HeLa (`CHEMBL399`) cells.
  - Antiproliferative `IC50 = 100 nM` (MDA-MB-231), `253.6–1188 nM` (VCaP, `CHEMBL4296508`); Vero E6 `CC50 = 1000 nM` (`CHEMBL4303840`).
  - PIKfyve is also essential for retinal photoreceptor/RPE endolysosomal integrity (`PMID:42143045`), raising chronic ocular/lysosomal risk.

---

## 4. Human Pharmacokinetics, Exposure & Margin vs. Affinity
- **Oral Bioavailability & Kinetics**: Rapid GI absorption (`Tmax = 1.0–1.5 h`), reported oral bioavailability **`%F ~79%`**, terminal `t1/2 = 3.0–6.5 h` (up to ~8–13 h in expanded profiles), minimal accumulation at steady state (reached in 2–3 days).
- **Clinical Doses & Plasma/CSF Cmax**:
  - Autoimmune/Crohn's trials (`NCT00088062`, `NCT00138840`, `NCT00250198`, `NCT00263237`): `14–70 mg` QD/BID; a `15 mg` single oral dose achieved total `Cmax ~225 ng/mL` (`~368 nM`), and therapeutic levels averaged `~0.265 ± 0.183 µg/mL` (`~633 nM` total).
  - C9orf72 ALS Phase 2a (`NCT05163886`, `PMID:38606777`): `125 mg BID` (250 mg/day) for 12–24 weeks yielded measurable Week-12 CSF exposure (`1.63 ± 0.937 ng/mL`, `~3.9 nM`), `>2.5-fold` plasma sGPNMB induction, and `73%` CSF poly(GP) reduction.
- **Unbound Exposure vs. Target/Off-Target Affinity**:
  - Exact human plasma protein binding (`fu`), hERG `IC50`, and DILI metrics are **absent** from retrieved ChEMBL/PubMed records (data gap).
  - Even with high protein binding (e.g., `fu = 0.01–0.1`), total clinical `Cmax` (`368–633+ nM`) implies unbound plasma levels (`~4–63 nM`) that **exceed cellular PIKfyve `IC50` (`0.31 nM`) by >10–200×** and saturate `Kd` (`0.075 nM`). Without an experimentally determined 15-PGDH `IC50`/`Ki` well below `0.3 nM` (unlikely given `-10.194 kcal/mol` docking), systemic dosing cannot selectively engage 15-PGDH without full PIKfyve/autophagy inhibition.

---

## 5. Clinical Safety & Regimen Assessment
- **Human Clinical Experience**: Evaluated across >700 subjects in autoimmune, B-NHL oncology, and neurodegenerative trials (`NCT00088062`, `NCT00138840`, `NCT00250198`, `NCT05163886`). In the 24-week ALS Phase 2a trial (`125 mg BID`, `PMID:38606777`), `93%` completed the double-blind phase with **no drug-related SAEs**; Crohn's development halted mainly for insufficient efficacy rather than acute toxicity.
- **Aging Regimen Fit**:
  - **`CHRONIC_DAILY_CANDIDATE`: Disqualified.** Chronic daily autophagy/lysosomal blockade via PIKfyve (`IC50 = 0.31 nM`), IL-12/IL-23 immune suppression, and potential retinal/lysosomal toxicity (`PMID:42143045`, `PMID:28350209`) are incompatible with chronic preventive geroscience use.
  - **`INTERMITTENT_PULSE_ONLY` (Tentative)**: Only plausible for short-term/pulsed tissue-regeneration paradigms *if* wet-lab assays prove potent 15-PGDH inhibition (`IC50 < 1–5 nM`) and acceptable hERG/DILI/`fu` margins.
- **Next Gatekeeping Experiments**: (1) Biochemical human 15-PGDH (`P15428`) `IC50`/`Ki` enzyme assay; (2) counter-screen selectivity vs. PIKfyve (`CHEMBL1938222`); (3) human plasma `fu`, hERG patch-clamp, and hepatocyte DILI profiling.