# Tier 1 Scientific Audit: JNJ-37822681 (`BROAD_02338`) vs. MAO-B (`CHEMBL2039`)

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(provisional/exploratory only — **not** suitable as a `CHRONIC_DAILY_CANDIDATE` in aging without biochemical MAO-B IC50 << 39 nM to separate MAO-B engagement from central D2 antagonism).*
- **Rationale:** JNJ-37822681 (`CHEMBL3234237`, `CID 16058752`, CAS `935776-74-2`) is a Phase 2 discontinued fast-dissociating dopamine D2 receptor antagonist (`Ki = 158.0 nM`) and newly identified neuronal Kv7.2–5 potassium channel opener (`PMID:40702669`). It exhibits strong *in silico* binding to MAO-B (`UniProt:P27338`, `-11.757 kcal/mol`, MD `STABLE_BINDER`) and zero prior PubMed or ChEMBL evidence linking it to MAO-B or aging. However, human clinical plasma concentrations (`27–58 ng/mL` / `~72.5–155.8 nM`) directly engage central D2 receptors (`EC50 = 14.5 ng/mL` / `~38.9 nM`), causing dose-dependent akathisia (~13%) in Phase 2 (`NCT00728195`) and severe EPS-like signs without a comfortable exposure safety margin in cynomolgus monkeys (`PMID:24105799`).

---

## 2. Target Engagement & *In Silico* Structural Assessment
- **Target:** Human Monoamine Oxidase B (`MAO-B`, `CHEMBL2039`, `UniProt:P27338`).
- **Docking & Novelty:** Consensus docking score `-11.757 kcal/mol` (`conf1 = -11.962 kcal/mol`, `conf2 = -11.552 kcal/mol`) with `max_tanimoto = 0.1818` vs. known MAO-B ligands, indicating a structurally distinct piperidine–trifluoromethylpyridazinamine scaffold (`QED = 0.8281`, MW `372.34`, `XLogP = 3.4`).
- **Binding Pose & MD Stability:** Forms `14` contacts (`3` polar) within the canonical substrate/cofactor cavity (`CYS172_A`, `FAD600_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE103_A`, `PHE168_A`), directly contacting the `ILE199` gating residue and `FAD600` cofactor. MD simulation classifies it as `STABLE_BINDER` (`RMSD = 1.329 Å`, interaction energy `-40.5 kcal/mol`).
- **Mechanistic Caveat:** The scaffold lacks a covalent warhead (unlike selegiline/rasagiline), implying reversible binding; therefore, intermittent dosing would not yield durable irreversible MAO-B inhibition unless residence time is unusually long.

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** `0` PubMed hits for `JNJ-37822681` combined with `MAO-B`/`monoamine oxidase`, and `0` hits for aging/senescence/longevity/neurodegeneration (out of 16 total PubMed records, e.g., `PMID:40702669`, `PMID:40562708`, `PMID:24105799`, `PMID:23754735`, `PMID:22995972`).
- **ChEMBL Bioactivity (`CHEMBL3234237`, 11 records; 0 on `CHEMBL2039`):**
  - **Dopamine D2 receptor (`CHEMBL217`):** `Ki = 158.0 nM` (fast-dissociating antagonist; primary clinical mechanism).
  - **Dopamine D3 receptor (`CHEMBL234`):** `Ki = 1159.0 nM` (~7.3-fold D2/D3 selectivity).
  - **Inactive/Negligible Screening Hits:** `CHEMBL1865` (HDAC6: `20.35%` and `-6.74%` inhibition), `CHEMBL4303835` (SARS-CoV-2: `IC50 > 20,000 nM`).
  - **Newly Reported Off-Target (`PMID:40702669`):** Potent activator of neuronal **Kv7 (Kv7.2–5)** potassium channels (retigabine-like pore binding), creating secondary neuromodulatory liability/repurposing potential.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Gap
- **Clinical Trials:** Completed Phase 2 studies `NCT00728195` (fixed doses 10, 20, 30 mg BID in schizophrenia) and `NCT01812642` (PK/safety/tolerability).
- **Oral PK (`PMID:23754735`):** Rapid oral absorption (`Tmax ≈ 1–3 h`), long terminal half-life (`t1/2 ≈ 24–38 h`), two-compartment disposition; food significantly alters absorption rate (`Ka`) and apparent bioavailability, and clearance (`CL/F`) is ~11% higher in females.
- **Missing PK Parameters:** Absolute human oral bioavailability (`%F`), unbound plasma fraction (`fu`), and unbound brain-to-plasma `Kp,uu` are **not publicly disclosed** in the literature.
- **Exposure vs. Target Affinity:** Clinical PET occupancy studies show optimal 65–80% striatal D2 occupancy occurs at total plasma concentrations of **`27–58 ng/mL` (`~72.5–155.8 nM`)**, with an apparent plasma **`EC50 = 14.5 ng/mL` (`~38.9 nM`)** (`PMID:40562708` / PET PK-PD analyses). Without an experimentally measured MAO-B `IC50`/`Ki` well below `~39 nM` (ideally `< 10 nM`), therapeutic MAO-B engagement cannot be achieved without substantial central D2 blockade and Kv7 activation.

---

## 5. Clinical & Preclinical Safety Profile
- **Preclinical Toxicology (`PMID:24105799`):** Chronic repeat-dose studies in Sprague-Dawley rats (6 months) and cynomolgus monkeys (9 months) revealed marked interspecies divergence: monkeys developed **severe EPS-like clinical signs** (abnormal posture, abnormal eye movements, hallucination-like behavior) at low exposures, leaving **no comfortable safety margin** vs. human therapeutic exposure. Rats showed prolactin-driven mammary changes.
- **Human Phase 2 Tolerability (`NCT00728195`, `PMID:22995972`):** Most frequent treatment-emergent adverse events were **insomnia (~17%)** and **akathisia (~13%)**, with dose-dependent EPS; prolactin elevation and metabolic weight gain were milder than olanzapine. No clinical black-box warning, DILI signal, or hERG arrest was reported, though Janssen discontinued antipsychotic development after Phase 2.
- **Aging Repurposing Risk:** Chronic daily D2 antagonism in older adults risks parkinsonism/akathisia and opposes dopaminergic tone that MAO-B inhibition is normally intended to preserve.

---

## 6. Commercial Availability & Next Steps
- **CAS & Supply:** CAS `935776-74-2` is verified and commercially available **only as a research reagent** (e.g., MedChemExpress); it is **not** FDA/EMA-approved or OTC.
- **Critical Gating Experiments:**
  1. Enzymatic human MAO-B (`CHEMBL2039`) vs. MAO-A `IC50`/`Ki` fluorometric assay (kynuramine/Amplex Red).
  2. Proceed only if MAO-B `IC50 < 10 nM` (>4–15× below D2 `EC50`/`Ki`), or use the scaffold as a medicinal chemistry starting point to abolish D2 (`CHEMBL217`) and Kv7 activity.
  3. Measure human plasma `fu`, Caco-2/hepatic intrinsic clearance (`%F` proxy), and brain `Kp,uu`.