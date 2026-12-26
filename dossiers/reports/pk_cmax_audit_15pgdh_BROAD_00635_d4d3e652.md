<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00635 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical PK & Safety Audit: Benperidol (`BROAD_00635`) for 15-PGDH

**Candidate:** Benperidol (`CHEMBL297302`, PubChem CID `16363`, CAS `2062-84-2` / `983-42-6`, MW `381.45 g/mol`, XLogP `3.7`, TPSA `58.10 Å²`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`)  
**In Silico Consensus:** `-9.914 kcal/mol` (`md_verdict`: `null`)  
**Verdict:** **`PK_SAFETY_BLOCK`** (compounded by low unbound plasma exposure)

---

## 1. Human Clinical Dosing & Oral Bioavailability (`%F`)

Benperidol is a launched, first-generation butyrophenone antipsychotic (brand names: *Anquil*, *Glianimon*, *Frenactil*) indicated for severe psychotic disorders (continental Europe) and control of deviant/antisocial sexual behaviour (UK SmPC).

- **Standard Oral Regimen:**
  - *Deviant sexual behaviour (UK SmPC, Anquil):* **0.25–1.5 mg/day** in divided oral doses.
  - *Schizophrenia / psychotic disorders:* **2–6 mg/day** orally (occasionally up to 12 mg/day in specialist settings).
- **Absolute Oral Bioavailability (`%F`):** Verified in a randomized crossover study in 13 schizophrenic patients receiving 6 mg benperidol (`PMID: 7701049`):
  - **Oral tablets:** geometric mean **`40.2%`**
  - **Oral liquid:** geometric mean **`48.6%`**
- **Clearance & First-Pass Metabolism:** Undergoes extensive hepatic first-pass metabolism (`CL = 0.50 L/(h·kg)`, `PMID: 7701049`) with minimal renal excretion of unchanged drug (`0.1 ± 0.007%` in urine over 4 mg oral volunteer dosing, `PMID: 3366499`).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), Half-Life & BBB Penetration

| Parameter | Tablet (6 mg) | Oral Solution (6 mg) | Reference / Notes |
| :--- | :--- | :--- | :--- |
| **Total `Cmax`** | **`7.3 ng/mL` (`19.1 nM`)** | **`10.2 ng/mL` (`26.7 nM`)** | Geometric mean (`PMID: 7701049`); MW `381.45` |
| **`Tmax`** | `2.7 h` (lag `1.1 h`) | `1.0 h` (lag `0.33 h`) | `PMID: 7701049`; `2.27 ± 0.57 h` at 4 mg (`PMID: 3366499`) |
| **Elimination `t1/2β`** | `4.7 h` | `5.5 h` (`5.80 h` i.v.) | `PMID: 7701049`; `7.65 ± 2.14 h` in healthy volunteers (`PMID: 3366499`) |
| **Volume of Distribution (`Vd`)** | `4.21 L/kg` (i.v.) | `5.19 ± 1.99 L/kg` (4 mg oral) | Extensive tissue distribution (`PMID: 7701049`, `PMID: 3366499`) |
| **Plasma Protein Binding (`fu`)** | Not explicitly quantized in PK abstracts | Est. **`fu ≈ 0.05–0.10`** (class/lipophilicity estimate) | High lipophilicity (XLogP `3.7`) & butyrophenone albumin binding |
| **Unbound `Cmax` (Est.)** | **`~0.96–1.9 nM`** | **`~1.3–2.7 nM`** | Bounded by `fu = 0.05–0.10`; even at `fu = 1.0`, `<27 nM` |

- **Psychiatric TDM Window:** `1–10 ng/mL` (`2.6–26.2 nM`). At standard UK dosing (`0.25–1.5 mg/day`), total `Cmax` is proportionally lower (~0.8–5 nM).
- **BBB Penetration:** **High.** Physicochemical properties (`MW 381.45`, `TPSA 58.10 Å²`, `XLogP 3.7`, `HBD 1`) support ready passive BBB entry, confirmed directly by human PET imaging (`[18F](N-methyl)benperidol`, `PMID: 18355689`, `PMID: 9290581`; `[11C]`-benperidol, `PMID: 2148346`) and complete striatal dopamine D2 receptor occupancy in treated humans (`PMID: 14709957`).

---

## 3. Target Potency Comparison & ClinicalTrials.gov Review

- **15-PGDH Potency vs. Unbound Exposure:** No experimental 15-PGDH (`HPGD`) `IC50`/`Ki` exists for benperidol in ChEMBL (`CHEMBL297302`) or PubMed. A consensus docking score of `-9.914 kcal/mol` typically corresponds to mid-nanomolar to low-micromolar biochemical potency (~50–1000 nM). By contrast, estimated unbound human plasma `Cmax` at a 6 mg dose is only **`~1.0–2.7 nM`** (and `<2 nM` at standard 0.25–1.5 mg/day), leaving an exposure deficit of **>20–500-fold** relative to plausible 15-PGDH inhibition thresholds.
- **ClinicalTrials.gov Audit (4 registered trials):**
  - `NCT02374567` (*Terminated*, Phase 3): *Pharmacovigilance in Gerontopsychiatric Patients* (age ≥65; dementia, depression, schizophrenia) — safety/pharmacovigilance only, terminated.
  - `NCT02307396` (*Completed*, Phase 4): Long-term antipsychotic maintenance in schizophrenia (ages 18–65).
  - `NCT02435095` (*Terminated*, Phase 4): Antipsychotic-induced structural/functional brain changes in schizophrenia (ages 18–65).
  - `NCT01323205` (*Completed*, Phase 2): JNJ-40411813 in schizophrenia (background antipsychotic).
  - *Gap:* No trials evaluate benperidol for aging, sarcopenia, tissue regeneration, or 15-PGDH-related indications (only an *in silico* AD repurposing screen in `PMID: 29078760`).

---

## 4. Safety Block Assessment & Conclusion

Even apart from sub-therapeutic unbound plasma levels (`~1–2 nM`), dose escalation or chronic off-label administration of benperidol in aging populations is **prohibitively blocked by on-target and class toxicity**:
1. **Dose-Limiting Acute D2 Toxicity:** In healthy volunteers given a single 4 mg oral dose (`PMID: 3366499`), **2 of 5 subjects (40%) developed acute dystonia**. Benperidol achieves near-complete striatal D2 occupancy at clinical mg doses (`PMID: 14709957`).
2. **SmPC Warnings & Contraindications (*Anquil* / *Glianimon*):** High risk of **extrapyramidal symptoms (EPS)** and **tardive dyskinesia** (contraindicated in Parkinson's disease or pre-existing EPS), **QTc prolongation / sudden cardiac death** (baseline ECG/electrolytes required in older adults), **neuroleptic malignant syndrome (NMS)**, **CNS depression**, and **VTE**.
3. **Elderly / Dementia Risk:** Not licensed for dementia-related behavioral disturbances; typical antipsychotics carry class warnings for **increased mortality, stroke, and pneumonia in elderly patients**.

**Final Verdict: `PK_SAFETY_BLOCK`** — Potent central D2 antagonism, acute dystonia at 4 mg, QTc/NMS/EPS liabilities, and elderly mortality risks preclude chronic or pulse systemic repurposing for 15-PGDH inhibition, while clinical unbound `Cmax` (~1.0–2.7 nM at 6 mg) remains well below likely target potency.