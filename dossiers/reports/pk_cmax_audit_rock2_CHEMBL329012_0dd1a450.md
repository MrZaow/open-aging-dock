<!-- task_key=pk_cmax_audit:rock2_CHEMBL329012 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Icopezil Maleate -> ROCK2 (`rock2_CHEMBL329012`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Historical Phase 2 Alzheimer's candidate (`CP-118,954`, `OpenFDA` `404`, `0` FAERS, **`0` ClinicalTrials.gov trials**, `0` ChEMBL clinical indications). Discontinued prior to late-stage trials.
- **PK Parameters (%F, Cmax, Unbound Fraction)**: **Zero human dosing, `%F`, plasma `Cmax`, `AUC`, `t1/2`, or `fu` data** exist across all `23` EuropePMC hits for `icopezil` / `CP-118,954`. Published literature consists solely of preclinical pharmacology, canine aging cognition (`PMID:15795058`), PET radioligand imaging (`[18F]2-fluoro-CP-118,954`, `PMID:21531291`, `PMID:15721764`, `PMID:28818531`), and use of icopezil as an analytical LC-MS/MS internal standard (`PMID:39240870`).
- **BBB Penetration**: Physicochemically CNS-favorable (`MW 375.47`, `ALogP 4.17`, `PSA 58.37 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.73`). Preclinically brain-penetrant: `0.4 mg/kg` increased rat brain extracellular ACh by `200%` (`PMID:7636841`), and `[18F]` analogs showed high striatal uptake in mice (`5.1 %ID/g`, `PMID:21531291`), though zero human CSF/PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL329012`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `2` total bioactivities.
- **On-Target Potency vs. ROCK2**: Sub-nanomolar **Acetylcholinesterase (AChE)** (`CHEMBL220`) inhibitor (**`IC50 = 0.33 nM`**, `pChEMBL = 9.48`; `>10,000-fold` selective over BuChE `CHEMBL1914` `IC50 = 7,200 nM`, `PMID:7636841`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-9.949 kcal/mol`.
- **Cholinergic Exposure Ceiling**: Because icopezil inhibits AChE at `0.33 nM`, pushing systemic concentrations toward micromolar levels required for an unvalidated docking hit would trigger severe cholinergic toxicity (in rats, peripheral salivation `ED50 = 26 mg/kg` and `1 h` lethality `LD50 = 42 mg/kg`, `PMID:7636841`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` CT.gov trials.
- **Conclusion**: Complete absence of human clinical PK (`%F`, `Cmax`, `fu`, human dose), `0.33 nM` AChE potency capping tolerable free exposure, and zero `ROCK2` experimental bioactivity dictate `PK_LOW_EXPOSURE`.