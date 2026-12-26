# Tier 1 Primary Audit: Tecarfarin (CHEMBL2105664) vs. 15-PGDH (CHEMBL1293255)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is viable)
- **Candidate Summary:** Tecarfarin (`CHEMBL2105664`, ATI-5923, PubChem CID `54718618`, CAS `867257-26-9`) is an investigational Phase 3 oral vitamin K antagonist (VKA) anticoagulant. Although it displays favorable *in silico* docking (`-9.986 kcal/mol`) and MD stability (`0.893 Å` mean RMSD) against the gerozyme 15-hydroxyprostaglandin dehydrogenase (`15-PGDH`, *HPGD*, `CHEMBL1293255`, UniProt `P15428`), it carries unacceptable systemic hemorrhagic toxicity driven by potent on-target VKORC1 inhibition (`IC50 = 0.67 µM`) combined with a multi-day elimination half-life (`87–140 h`), zero biochemical evidence of 15-PGDH inhibition, and no regulatory approval or commercial/OTC availability.

---

## 1. Computational Binding & Target Novelty
- **Target Biology:** 15-PGDH (`CHEMBL1293255`, UniProt `P15428`) degrades prostaglandin E2 (PGE2) and increases with age, driving skeletal muscle atrophy/sarcopenia and impaired tissue regeneration; pharmacological 15-PGDH inhibition (e.g., SW033291) restores PGE2 signaling and muscle function in aged mice (`PMID:43017731`, `PMID:40479501`, `PMID:43176735`).
- **In Silico Docking & MD:** Tecarfarin scored `-9.986 kcal/mol` consensus (`-10.297 kcal/mol` conf1; `-9.676 kcal/mol` conf2) with `17` total contacts (`5` polar) across `LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `ILE210_A`, and cofactor `NAD302_A`. MD confirmed `STABLE_BINDER` (`0.893 Å` mean RMSD; `-41.11 kcal/mol` interaction energy).
- **PubMed & ChEMBL Novelty:** Literature queries (`pubmed_novelty = 0`) and ChEMBL bioactivity records (`chembl_total_nM_records = 0`) show **no experimental evidence** of tecarfarin binding or inhibiting 15-PGDH (`max_tanimoto = 0.1795` to known ligands).

---

## 2. ChEMBL Pharmacology & Off-Target Liability
- **Primary Mechanism:** ChEMBL mechanism annotations map `CHEMBL2105664` directly to **Vitamin K epoxide reductase complex subunit 1 isoform 1 (`CHEMBL1930`, VKORC1) inhibitor**.
- **Potency & Coagulopathy:** Tecarfarin inhibits human microsomal VKORC1 non-competitively with `IC50 = 0.67 µM` (`Ki = 0.49 µM` and `0.63 µM`). In human subjects, doses `>=10 mg/day` significantly deplete vitamin K-dependent coagulation factors II, VII, IX, and X and elevate INR (`PMID:28180234`).
- **Therapeutic Window Collision:** Because tecarfarin causes systemic anticoagulation at sub-micromolar VKORC1 potency, any systemic exposure capable of engaging an unvalidated off-target like 15-PGDH would occur squarely within or above its full anticoagulant range.

---

## 3. Human Pharmacokinetics, %F & Unbound Exposure
- **Absorption & Metabolism:** Tecarfarin (`MW 460.3 Da`, `XLogP 5.5`, `QED 0.332`) has high oral bioavailability (`%F ~80–90%`, `Tmax ~4–5 h`) and is metabolized primarily by carboxylesterases (e.g., CES2) into its inactive metabolite ATI-5900 rather than CYP2C9, avoiding CYP drug interactions and severe CKD accumulation (`PMID:28933798`).
- **Half-Life & Clinical Dosing:** Elimination `t1/2` is exceptionally long: `87–136 h` in SAD and `107–140 h` in MAD healthy volunteer trials (`PMID:28180234`). Steady-state therapeutic anticoagulation (INR `1.5–2.0`) required a mean dose of `13.9 mg/day` (range `10.0–25.5 mg/day`), while doses `<10 mg` had negligible INR effect (`PMID:28180234`).
- **Unbound Cmax vs. Affinity:** Exact total/unbound `Cmax` values and precise `%PPB` are not reported in open PubMed abstracts; however, coumarin VKAs exhibit high albumin binding (`>98–99%`, `fu ~0.01–0.02`), consistent with tecarfarin's high lipophilicity (`XLogP 5.5`). Thus, unbound plasma concentrations at tolerable sub-anticoagulant doses (`<10 mg`) cannot be assumed to reach micromolar 15-PGDH occupancy, and raising doses (`10–40 mg`) produces sustained systemic coagulopathy.

---

## 4. Clinical Safety, Regulatory & Commercial Availability
- **Bleeding & Clinical Safety:** Five registered trials (`NCT04627116`, `NCT02522221`, `NCT00431782`, `NCT00691470`, `NCT03652779`) evaluated tecarfarin for anticoagulation. In the Phase 1 MAD trial (`NCT04627116`, `10–40 mg` for 14 days), all subjects at `20–40 mg` required down-titration for INR elevation and one healthy volunteer in the `40 mg` cohort withdrew early due to treatment-related **hematochezia** (`PMID:36622539`). In the Phase 2/3 EMBRACE-AC trial (`NCT00691470`, `n = 607`), tecarfarin matched warfarin TTR (`72.3%` vs. `71.5%`, `p = 0.51`) with `~1.6%` major bleeding. As a VKA, it carries inherent hemorrhage risk, narrow therapeutic index requiring INR monitoring, vitamin K1/FFP reversal requirements, and class-wide teratogenicity—incompatible with unmonitored geriatric aging/sarcopenia regimens even on an intermittent pulse schedule (`t1/2 ~4.5–6 days` prevents rapid washout).
- **CAS & Availability:** CAS `867257-26-9` is verified. Tecarfarin is **not FDA- or EMA-approved** (investigational Phase 3, Orphan Drug / Fast Track designations for ESKD/AFib and LVADs) and is **not commercially or OTC available** (research reagent supply only).