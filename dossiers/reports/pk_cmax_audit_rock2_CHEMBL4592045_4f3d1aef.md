<!-- task_key=pk_cmax_audit:rock2_CHEMBL4592045 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Navacaprant (NMRA-335140 / BTRX-335140) -> ROCK2 (`rock2_CHEMBL4592045`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human/Preclinical Exposure
- **Clinical Dosing & Program Termination**: Investigational oral selective kappa-opioid receptor (KOR) antagonist dosed at **`80 mg` once daily** in Phase 2 (`NCT04221230`, `NCT06429722`) and Phase 3 MDD (`NCT06058013`, `NCT06058039`, `NCT06029426`; OpenFDA `not_found_or_404`). Notably, open-label extension **`NCT06029439` was TERMINATED** (*"NMRA-335140 did not achieve the primary endpoint across three randomized controlled trials. Program discontinued due to lack of efficacy in MDD."*).
- **PK & Exposure Gaps**: In Phase 2 (`PMID:40199329` / `PMC12105956`), `80 mg QD` was predicted from Phase 1 MAD and PET occupancy data to achieve **`~90%` central KOR receptor occupancy**. However, **numerical human `Cmax`, `%F`, `t1/2`, and plasma protein binding (`fu`) were not published** in retrieved EuropePMC/CT.gov records. In Rhesus macaques (`0.06–1.0 mg/kg` IM, `PMID:36532373` / `PMC9755019`), `Cmax` was `2.88–44.2 ng/mL` with short IM `t1/2 = 2.11–2.25 h`.
- **BBB Penetration**: Readily crosses the BBB in rodents and non-human primates with no active human P-gp efflux in vitro (`PMC9755019`; `MW 453.56`, `ALogP 4.34`, `PSA 76.31 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.62`), consistent with central KOR occupancy.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4592045`)**: `max_phase=3.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`.
- **Potent hERG & KOR Off-Targets vs. ROCK2**:
  - **Voltage-gated potassium channel `KCNH2` (`hERG`, `CHEMBL240`): `IC50 = 1.0 nM` (`pChEMBL = 9.00`)** in ChEMBL!
  - **Kappa-type opioid receptor (`CHEMBL237`): `IC50 = 0.8 nM`, `Ki = 1.5 nM`** (`pChEMBL = 8.82–9.10`); **Mu-type opioid receptor (`CHEMBL233`): `IC50 = 110.0 nM`**.
  - Zero experimental `ROCK2` bioactivity across `45` ChEMBL records (docking `-9.913 kcal/mol`).
- **Clinical & Preclinical Safety**: Although `80 mg QD` x8 weeks had `0/102` SAEs in `NCT04221230` (`PMID:40199329`; mild exertional rhabdomyolysis in `1/102`), the protocol required amendments for **skin and ocular toxicity observed in pigmented rats**, mandating corneal specular microscopy and skin/eye AESI monitoring.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` total MDD/bipolar trials (`0` aging-filtered), program discontinued.
- **Conclusion**: Extreme **`1.0 nM` hERG (`KCNH2`) inhibition**, `0.8 nM` KOR blockade, pigmented-rat ocular/skin toxicity, unpublished human `Cmax`/`%F`/`fu`, and Phase 3 discontinuation require `PK_SAFETY_BLOCK`.