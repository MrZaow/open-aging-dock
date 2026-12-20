<!-- task_key=pk_cmax_audit:cd38_BROAD_00938 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CB-5083 -> CD38 (`cd38_BROAD_00938`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Trial Status**: Evaluated orally in `2` Phase 1 oncology trials (`NCT02243917` in advanced solid tumors; `NCT02223598` in lymphoid malignancies/multiple myeloma), **both TERMINATED** (`whyStopped: "MTD determined"`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu) & BBB**: Quantitative human oral `%F`, `Cmax` (`ng/mL`), `fu`, and human BBB/CSF concentrations were **not published** in retrieved EuropePMC/PubMed abstracts (`PMID:41008789`, `PMID:36640759`). Mouse studies used `15 mg/kg` chronic or `30+ mg/kg` oncology dosing (`PMID:34998409`, `PMID:36456548`), and `MW 413.48`, `ALogP 3.51`, `PSA 95.06 A^2`, `HBD 2` (`0` Ro5) indicates moderate permeability, with clinical development halted in Phase 1 before Phase 2 progression.

## 2. ChEMBL Properties, Potency, and Disqualifying Safety Profile
- **ChEMBL (`CHEMBL3747513`)**: `max_phase=1.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.52`.
- **Targets vs. CD38**: Potent ATP-competitive **VCP/p97 ATPase inhibitor** (`CHEMBL1075145`, `IC50 = 11.0 nM`, `Ki = 26.1 nM`) and **DNA-PKcs (`IC50 = 500 nM`)** inhibitor, showing broad cytotoxicity (`U-87 MG IC50 = 75.2 nM`, `MIA PaCa-2 EC50 = 146 nM`, `A549 680 nM`, `RPMI-8226 800 nM`). Zero `CD38` bioactivity (`17` potent ChEMBL records); docking `-11.411 kcal/mol` (`STABLE_BINDER`, `1.546 A`).
- **Clinical & Mechanistic Safety Blockers**:
  1. **Retinal PDE6 Ocular Toxicity**: Phase 1 cancer trials were terminated due to **photophobia and dyschromatopsia** driven by potent off-target inhibition of **retinal photoreceptor `PDE6`** (ex vivo ERG **`Ki = 80 nM`**, `7-fold` more potent than sildenafil; `PMID:33931547`, `PMID:42329166`).
  2. **Proteostasis / Skeletal Muscle / Immune Toxicity**: VCP inhibition triggers lethal unfolded protein response (UPR) apoptosis (`PMID:35385564`), **skeletal muscle poly-ubiquitinated aggregates with elevated serum LDH/creatine kinase and impaired viral clearance** in mice (`PMID:36456548`), and **augments NLRP3 inflammasome / IL-1beta activation** via lysosomal membrane permeabilization (`PMID:38563877`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` terminated Phase 1 oncology trials (`NCT02243917`, `NCT02223598`); zero aging or `CD38` trials.
- **Conclusion**: Terminated Phase 1 program, `80 nM` PDE6 retinal toxicity, `11 nM` VCP proteotoxic cytotoxicity, skeletal muscle injury, and absent human PK safety margins enforce `PK_SAFETY_BLOCK`.