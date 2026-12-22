# Tier 1 Primary Audit: GSK-1521498 (`CHEMBL4297383`) on ROCK2 (`CHEMBL2973`)

## 1. Verdict & Executive Summary
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Compound:** `GSK-1521498` (`CHEMBL4297383`, PubChem CID `24737629`, CAS `1007573-18-3`)
- **Docking & Novelty:** Consensus docking score **`-10.748 kcal/mol`** (`conf1 = -10.583`, `conf2 = -10.912 kcal/mol`; nominal thermodynamic `Kd ~ 13 nM`), `15` binding-site contacts (`2` polar) across `ALA102_A, ALA119_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, LEU122_A, LEU123_A`, `QED = 0.5099`, `max_tanimoto = 0.2692`, and `md_verdict = null`.

While GSK-1521498 is structurally novel relative to known ROCK2 inhibitors (`max_tanimoto = 0.2692`) and completed 5 Phase 1/2 clinical trials with acceptable short-term tolerability, **there is zero experimental evidence of ROCK2 inhibition** (`0` ChEMBL nM bioactivity records, `0` PubMed/EuropePMC co-mentions) and **severe on-target μ-opioid receptor (MOR) selectivity risk** (`Ki ~ 0.34 nM`).

---

## 2. PubMed Novelty & Target Biology
- **GSK-1521498 vs ROCK2 Novelty:** `0` publications in PubMed / EuropePMC (out of `83` total EuropePMC hits for `GSK1521498`) link GSK-1521498 to `ROCK2` (`O75116`) or Rho-kinase pathways. All published studies focus on MOR antagonism/inverse agonism in compulsive eating, alcohol use disorder, and PET imaging (`PMID:21502953`, `PMID:22162534`, `PMID:23147384`, `PMID:23934621`, `PMID:27109624`, `PMID:38722383`).
- **ROCK2 Aging Relevance:** ROCK2 inhibition (e.g., KD025/belumosudil) is a validated geroscience/anti-fibrotic target shown to attenuate hypertensive end-organ damage (`PMID:42836284`), endothelial senescence pathways (`PMID:42312904`), and aging-associated tissue fibrosis (`PMID:43105293`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **ROCK2 Activity (`CHEMBL2973`):** `0` nM activity records for `CHEMBL4297383` in ChEMBL37 (`chembl_total_nM_records = 0`). The difluorobiphenyl-triazole aminoindane scaffold lacks canonical kinase hinge-binding validation and has not yet undergone MD stability screening (`md_verdict = null`).
- **Primary Pharmacology / Dominant Off-Target (`CHEMBL233`):** ChEMBL mechanism annotation (`mec_id = 7815`) identifies GSK-1521498 as a potent **Mu opioid receptor (`CHEMBL233`) antagonist / inverse agonist** (`PMID:23147384`, `PMID:26141191`).
  - Reported binding affinities: **MOR `Ki ~ 0.34 nM`**, DOR `Ki ~ 0.43 nM`, KOR `Ki ~ 0.94 nM`.
  - In human `[11C]carfentanil` PET imaging, brain MOR occupancy `EC50 = 7.10 ng/mL` (~`17.6 nM` total plasma; `PMID:21502953`), and NHP PET confirmed `72–84%` central MOR blockade (`PMID:38722383`).
  - **Selectivity Bottleneck:** Sub-nanomolar central MOR blockade occurs well below the predicted ROCK2 nominal docking affinity (~`13 nM`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs Predicted Affinity
- **Physicochemical Profile:** `MW = 402.4 g/mol`, `XLogP = 4.9`, `5` rotatable bonds (PubChem CID `24737629`).
- **Oral Bioavailability (`%F`):** Consistent systemic exposure is demonstrated across oral solution and capsule dosing in humans, though **explicit absolute human oral `%F` and plasma unbound fraction (`fu`) are undisclosed/proprietary**.
- **Human Clinical PK (`PMID:22162534`, `PMID:23934621`, `NCT01366573`):**
  - Clinical doses tested: `2 mg`, `5 mg`, and `10 mg` once daily (Phase 1/2 multi-dose, `PMID:22162534`, `PMID:23147384`, `PMID:27109624`); `20 mg` single dose (`PMID:23934621`); single-dose range `0.4–100 mg` (`PMID:21502953`).
  - `Tmax`: `2–5 h` (range `1–8 h`); `t1/2`: **`21–23 h`**; steady state reached in `~7 days` with slightly greater-than-dose-proportional AUC/Cmax (`PMID:22162534`).
  - At a single `20 mg` oral dose, geometric mean total plasma **`Cmax = 118 ng/mL`** (`~293 nM`, CV `26.7%`; `PMID:23934621`). At Phase 2 daily doses (`2–5 mg/day`; `PMID:23147384`), total `Cmax` is estimated around `~12–30 ng/mL` (`~30–75 nM`).
- **Unbound `Cmax` vs Docking Affinity:** Given high lipophilicity (`XLogP = 4.9`), plasma protein binding is expected to be substantial (typically `fu <= 0.01–0.05`). Consequently, **unbound plasma `Cmax` at Phase 2 clinical doses (`2–5 mg/day`) is estimated at `~0.3–4 nM`**—sufficient for near-complete MOR occupancy (`Ki ~ 0.34 nM`), yet **below** the nominal docking-derived ROCK2 `Kd` (`~13 nM`), which itself requires biochemical verification.

---

## 5. Clinical Safety, Regimen Fit & Commercial Availability
- **Clinical Trials (`5` Completed):** `NCT00857883` (FTIH, Phase 1), `NCT00976105` (repeat dosing, Phase 1), `NCT01195792` (35-day obesity/binge-eating study, Phase 2), `NCT01366573` (20 mg alcohol interaction, Phase 1), and `NCT01738867` (10 mg OPRM1 A118G pharmacogenetics, Phase 1).
- **Safety Profile:** Well tolerated in 10-day (`2–10 mg/day`) and 28-day (`2–5 mg/day`) studies with no clinically significant vitals, hematology, chemistry, DILI, or reported hERG/QT liabilities (`PMID:22162534`, `PMID:23147384`, `PMID:23934621`). Dose-dependent CNS pharmacodynamic AEs included reduced pressure pain threshold/tolerance, mild attention impairment, and transient mood/alertness alterations (`PMID:22162534`, `PMID:23934621`).
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`**
  - *Rationale:* Not `REJECTED_CLINICAL_SAFETY` (human Phase 1/2 safety up to 28 days was clean without DILI, black-box warnings, or cardiac toxicity). However, **`CHRONIC_DAILY_CANDIDATE` is precluded** because chronic daily dosing would cause sustained `>80%` central MOR blockade (`Ki ~ 0.34 nM`, `t1/2 ~ 21–23 h`), risking chronic hyperalgesia, affective/hedonic blunting, and lack of >28-day long-term safety data, without any proven ROCK2 therapeutic window. Only intermittent/exploratory probing could be considered if biochemical ROCK2 potency is experimentally confirmed.
- **CAS & Availability:** CAS **`1007573-18-3`** verified in PubChem (CID `24737629`). Discontinued/unapproved investigational drug (failed primary weight/fat-mass endpoints in Phase 2, `PMID:23147384`); **not commercially approved or OTC** (research reagent only).

---

## 6. Recommended Next Steps
1. **Biochemical Assay:** Measure enzymatic `ROCK2` (`O75116`) and `ROCK1` `IC50` / `Ki` (and kinome selectivity panel) for `GSK-1521498` (`CAS 1007573-18-3`).
2. **Molecular Dynamics:** Run MD simulation (`md_verdict`) on the `GSK-1521498–ROCK2` docked complex to assess hinge/ATP-pocket stability.
3. **PK Gap Closure:** Determine human plasma `fu` and absolute oral `%F` to establish whether any unbound exposure window exists below MOR blockade (`Ki ~ 0.34 nM`).