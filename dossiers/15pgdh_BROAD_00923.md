# Tier 1 Primary Audit: Carmoxirole (`BROAD_00923`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (provisional only; **unsuitable as `CHRONIC_DAILY_CANDIDATE`** in normotensive aging cohorts due to dose-limiting peripheral D2-mediated hypotension/syncope)
- **Summary:** Carmoxirole (`CHEMBL70159`, `EMD 45609`, CAS `98323-83-2`) is a discontinued Phase 2 peripherally restricted dopamine D2 partial agonist showing strong computational affinity (`-10.425 kcal/mol`, MD `STABLE_BINDER`) and complete literature novelty for 15-PGDH (`P15428`). However, its clinical plasma Cmax at maximum tolerated antihypertensive doses (`0.99–9.85 nM` at `0.5–2.0 mg/day`) sits right at its potent primary D2 agonist potency (`AC50 = 4.7–8.4 nM`), leaving no safety margin to dose-escalate if 15-PGDH biochemical IC50 exceeds single-digit nanomolar concentrations.

---

## 2. Target & Literature Novelty
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, ChEMBL `CHEMBL1293255`, UniProt `P15428`), a validated gerozyme target whose inhibition restores PGE2 signaling and muscle/tissue regeneration in aging (`PMID:43176735`, `PMID:43017731`).
- **Novelty Check:** **100% Novel.** PubMed/EuropePMC and PubChem BioAssay (724 assays for CID `57364`) contain **zero** experimental links or publications connecting carmoxirole (`EMD 45609`) to `15-PGDH` or prostaglandin catabolism.
- **In Silico Docking & MD:** Consensus score `-10.425 kcal/mol` (`conf1: -10.658`, `conf2: -10.192`), `max_tanimoto = 0.1948` (structurally novel vs. known ligands), QED `0.5737`, 16 contacts (3 polar) engaging the catalytic pocket and cofactor (`NAD302_A`, `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `PHE185_A`, `PRO183_A`). MD confirms `STABLE_BINDER` (`RMSD mean = 1.366 Å`, interaction energy `-39.34 kcal/mol`).

---

## 3. Known Pharmacology & Off-Target Profile (`CHEMBL70159`)
- **Primary Mechanism:** Potent, selective, peripherally restricted dopamine **D2 receptor** partial agonist (`PubChem AID 1963594` cell-based DRD2 agonist `AC50 = 4.7 nM`; `AID 2061104` `AC50 = 8.4 nM`; also active at D3 in `AID 652048`), with negligible D1 binding (`PMID:1682817`).
- **Secondary Receptors:** Marked in vitro affinity for **5-HT1A** receptors (`PMID:1682817`). At higher concentrations (`300 nM`), blocks prejunctional alpha-autoreceptors / alpha1-adrenoceptors (`PMID:8097997`, `PMID:1352381`). Inhibits 5-HT/adrenaline-induced human platelet aggregation ex vivo at `0.5–2 mg/day` (`PMID:7757314`).
- **ChEMBL HTS Off-Targets (`CHEMBL70159`):** Only weak micromolar hits in PubChem qHTS (`CHEMBL1201862`): `APEX1` (`CHEMBL5619`, potency `39.8 µM`), Ebola entry screens (`AC50 = 2.0–44.7 µM`), and VEGF-stimulated ADSC/ECFC co-culture viability/tube formation (`IC50 = 10 µM`). Inactive against `HDAC6` (`CHEMBL1865`, `-19.8%` / `-3.5%`) and `SARS-CoV-2 3CL-Pro` (`CHEMBL4523582`, `6.6%` at `20 µM`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Mismatch
- **Physicochemical Profile:** MW `374.5 g/mol`, zwitterionic indole-5-carboxylic acid / tetrahydropyridine amine (`XLogP = 2.2`, `ALogP = 4.98`, `PSA = 56.33 Å²`, 7 rotatable bonds), explaining its poor BBB penetration (`PMID:1682817`, `PMID:1356782`).
- **Human PK (`PMID:1356782`, `PMID:7757314`):**
  - Rapid oral absorption (`Tmax = 2–3 h`), plasma elimination `t1/2 = 5.5 h`, linear PK across `0.5–1.5 mg`. Exact absolute oral bioavailability (`%F`) and plasma unbound fraction (`fu`) are not disclosed in public abstracts.
  - Extensive first-pass/systemic conjugation primarily to an **ester-type (acyl) glucuronide**, with renal excretion of parent drug and glucuronide (`PMID:1356782`).
- **Clinical Plasma Cmax vs. Affinity:** In hypertensive patients dosed `0.5, 1.0, and 2.0 mg/day` for 2 weeks (`PMID:7757314`), total plasma concentrations at `2.5 h` post-dose (near `Tmax`) were:
  - `0.5 mg/day`: `0.37 ± 0.612 ng/mL` (`~0.99 nM`)
  - `1.0 mg/day`: `0.95 ± 1.045 ng/mL` (`~2.54 nM`)
  - `2.0 mg/day`: `3.69 ± 2.570 ng/mL` (`~9.85 nM`)
- **Translational Bottleneck:** Total Cmax (`≤9.85 nM`) is **~1,000-fold below** in vitro cytotoxicity (`10 µM`) and sits directly on top of D2 receptor activation (`4.7–8.4 nM`). Unbound plasma concentrations (`<1–5 nM`) can only engage 15-PGDH if biochemical `IC50/Ki` is low single-digit nanomolar (`≤5 nM`).

---

## 5. Clinical Safety, Development Status & Commercial Availability
- **Clinical Safety & Tolerability:**
  - **Normotensive Volunteers (`PMID:7902890`):** At just `0.5 mg/day` for 7 days, **6 of 16 (37.5%)** healthy men reported spontaneous adverse events—**syncope, dizziness, vomiting tendencies, and fatigue**—showing a narrow tolerability ceiling in non-hypertensive individuals.
  - **Hypertensive & Heart Failure Cohorts (`PMID:1356782`, `PMID:7757314`, `PMID:9825185`):** Lowered BP (`163/103` to `143/90 mmHg` at `2 mg/day`) and suppressed norepinephrine (`-40%`), renin (`-30%`), vasopressin (`-19%`), and ANP (`-25%`) at `0.25–1.0 mg` in NYHA III–IV heart failure, with headache, dizziness, nausea, gastric disorders, and orthostatic hypotension as primary AEs.
  - **Endocrine & Metabolic:** Suppresses prolactin via peripheral D2 receptors (`PMID:22742711`, `PMID:12106810`) and elevates blood glucose via spinal D2 receptors when administered intrathecally in mice (`PMID:32627115`).
  - **Structural/Organ Risks:** Forms an ester-type (acyl) glucuronide (`PMID:1356782`), warranting hepatic safety monitoring in longer-term dosing, though no clinical DILI, hERG block, carcinogenicity, or black-box warnings are reported.
- **CAS & Commercial Availability:** CAS `98323-83-2` verified. Reached **Phase 2** (`CHEMBL70159`) with `0` trials on ClinicalTrials.gov; development was **discontinued** and it is **not marketed** as an approved drug or OTC supplement (available strictly as a research chemical).

---

## 6. Recommended Next Experimental Gate
1. Run an in vitro **human 15-PGDH (`P15428`) enzymatic IC50/Ki assay** (`0.1 nM – 10 µM`). **Go/No-Go threshold:** require `IC50 ≤ 5 nM` (matching clinically achievable `1–10 nM` plasma levels) or structural optimization to abolish D2 agonism while retaining the indole-5-carboxylic acid 15-PGDH pharmacophore.
2. Determine human `PPB (fu)` and `Caco-2 / %F` if enzymatic `IC50 ≤ 10 nM`.