## Executive Verdict: `REJECTED_CLINICAL_SAFETY`

**Droperidol** (`CHEMBL1108`, CAS `548-73-2`) shows favorable in silico docking against **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)** (`CHEMBL1293255`, UniProt `P15428`) with a consensus score of `-10.0 kcal/mol` (`conf1: -10.433 kcal/mol`, `conf2: -9.567 kcal/mol`), low similarity to known ligands (`max_tanimoto = 0.2`), and engagement of key active-site/cofactor pocket residues (`SER138_A`, `LEU139_A`, `ALA140_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `THR246_A`, `NAD302_A`). However, it is **disqualified on clinical safety grounds** for aging/geroprotective repurposing due to an FDA **Black Box Warning** for fatal QT prolongation / Torsades de Pointes, nanomolar hERG channel blockade, and severe CNS/autonomic off-target pharmacology.

---

### 1. Target Novelty (PubMed & Literature)
- **Novelty Check:** Pre-fetched PubMed novelty query returned `0` hits (`pubmed_novelty = []`). Targeted literature checks confirm **no experimental or clinical validation** of droperidol as a direct 15-PGDH (`HPGD`) enzymatic inhibitor. Only Broad Drug Repurposing Hub cataloguing and exploratory multi-omic sepsis analyses tangentially cross-reference droperidol alongside `HPGD` expression signatures.
- **Prior Clinical Indications:** Launched (`max_phase = 4.0`) butyrophenone dopamine D2 receptor antagonist used exclusively in acute hospital/emergency settings for postoperative nausea and vomiting (`NCT00702442`), acute agitation (`PMID:43194447`, `PMID:43049443`), cannabinoid hyperemesis syndrome (`PMID:42983225`), and acute migraine (`PMID:42709899`, `PMID:42719802`).

---

### 2. ChEMBL Pharmacology & Off-Target Liabilities
ChEMBL bioactivity records for `CHEMBL1108` demonstrate potent nanomolar engagement of critical cardiovascular and CNS targets that dominate systemic pharmacology:
- **hERG Potassium Channel (`KCNH2`):** `IC50 = 32.2 nM` (`CHEMBL1135758`; patch-clamp literature range `32–77.3 nM`), directly driving cardiac action potential prolongation.
- **Alpha-1A Adrenergic Receptor:** `Ki = 0.669 nM`, `IC50 = 1.653 nM` (`CHEMBL1909046`) — high-potency vasodilation/orthostatic hypotension risk.
- **Alpha-1B / Alpha-1D Adrenergic Receptors:** `Ki = 9.78 nM` (`IC50 = 18.0 nM`) and `Ki = 41.0 nM` (`IC50 = 83.0 nM`) (`CHEMBL1909046`).
- **Alpha-2B / Alpha-2C Adrenergic Receptors:** `Ki = 101.0 nM` and `Ki = 256.0 nM` (`CHEMBL1909046`).
- **Brain Sodium Channel Alpha Subunits (Types I–III):** `IC50 = 740.0 nM` (`CHEMBL1122963`).

---

### 3. Human Oral Bioavailability, PK & Dose Realism
- **Oral Bioavailability (`%F`):** ~`75%` gastrointestinal absorption (`Tmax = 1–2 h`), though no chronic oral formulation is clinically marketed for general outpatient use; standard delivery is IV/IM (`0.625–2.5 mg` for PONV; `2.5–10 mg` for acute agitation).
- **Distribution & Elimination:** High plasma protein binding (`85–90%`, unbound fraction `fu ~ 0.10–0.15`), large steady-state volume of distribution (`Vss ~ 100–168 L`), high plasma clearance (`570–732 mL/min`), and short terminal elimination half-life (`t1/2 ~ 2–2.3 hours`, `134 ± 13 min`), while CNS sedative effects persist up to `2–12 hours`.
- **Unbound Cmax vs. Affinity/Toxicity Window:** Clinical IV/IM boluses yield transient total plasma levels in the tens to low hundreds of ng/mL (sub-nanomolar to low-nanomolar unbound plasma concentrations), which already overlap with `alpha-1A` (`Ki = 0.669 nM`) and `hERG` (`IC50 = 32.2 nM`) thresholds. Attempting to escalate doses to sustain systemic 15-PGDH inhibition in tissues is clinically unfeasible without unacceptable cardiac and neuroleptic toxicity.

---

### 4. Regimen & Safety Classification
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **Critical Safety Barriers:**
  - **FDA Black Box Warning (`black_box_warning = 1` in ChEMBL):** Risk of **QT interval prolongation and fatal Torsades de Pointes (TdP)** even at low antiemetic doses (`0.625–1.25 mg`) in patients without known cardiac risk factors; requires baseline 12-lead ECG (contraindicated if QTc >440 ms in males or >450 ms in females) and `2–3 hours` of continuous ECG monitoring post-dose.
  - **CNS & Autonomic Toxicity:** Sedation, extrapyramidal symptoms (akathisia, acute dystonia, tardive dyskinesia risk with repeated dosing), neuroleptic malignant syndrome, and hypotension.

---

### 5. Lab & OTC Access
- **CAS Number:** `548-73-2` (`CHEMBL1108`).
- **Availability:** Available commercially as a generic **prescription-only parenteral (IV/IM)** hospital medication and research chemical standard; **not** available OTC or as a dietary supplement.
- **Recommendation:** Reject `droperidol` from clinical repurposing advancement; if the butyrophenone/piperidine scaffold is of structural interest for 15-PGDH (`P15428`) tool compounds, only non-cardiotoxic, hERG-sparing, peripherally restricted analogs lacking D2/alpha-1/KCNH2 activity should be considered.