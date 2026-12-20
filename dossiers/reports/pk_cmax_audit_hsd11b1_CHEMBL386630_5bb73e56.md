<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL386630 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Testosterone -> 11β-HSD1 (`hsd11b1_CHEMBL386630`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Route & Bioavailability (%F)**: Unmodified testosterone has poor oral bioavailability due to rapid hepatic first-pass inactivation (`t1/2 = 10–100 min`, OpenFDA; `oral=false`, `parenteral=true`, `topical=true` in ChEMBL), while historical 17α-alkylated oral androgens caused hepatotoxicity (PMID:41562957). Lymphatic-absorbed oral **testosterone undecanoate** (`Tlando 225 mg BID`, `Kyzatrex 200–400 mg BID` with food) and transdermal `1.62%` gel or SC pellets (`Testopel 150–450 mg q3–6mo`) restore eugonadal serum levels (`300–1,000 ng/dL`, OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**: Oral TU achieves mean total **`Cmax = 852.4 ng/dL` (`29.55 nM`, `Kyzatrex`) to `979–989 ng/dL` (`33.9–34.3 nM`, `Tlando`)** and `Cavg = 393–476 ng/dL` (`13.6–16.5 nM` at MW `288.43`). Circulating testosterone is **`~98%` bound** (`40%` SHBG, `~58%` albumin, **`2%` unbound**), giving **unbound `Cmax ≈ 0.59–0.69 nM`** (`~0.3 nM` `Cavg,u`).
- **BBB Penetration**: Lipophilic (`ALogP 3.88`, `PSA 37.30 Å²`); passively crosses the BBB, though human CSF PK of exogenous dosing is limited.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL386630`)**: Phase `4`, `oral=false`, **`black_box_warning=1`**, `withdrawn_flag=false`, approved `1972`, `MW 288.43`, `ALogP 3.88`, `PSA 37.30`, `0` Ro5 violations, `QED 0.73`.
- **Targets vs. 11β-HSD1**: Ultra-potent **Androgen receptor** agonist (`Kd = 0.4 nM`, `EC50 = 1.1–1.9 nM`, `pChEMBL = 8.72–9.40`) and `SHBG` ligand (`Kd = 0.631 nM`). Zero experimental `HSD11B1` activity in ChEMBL (`49` records); docking `-10.823 kcal/mol` (`STABLE_BINDER`, `RMSD 2.235 Å`).
- **Safety Blockers**: **FDA Boxed Warning** on transdermal gels for secondary virilization in children; **Contraindicated** in male breast/prostate carcinoma and pregnancy (fetal virilization); **Warnings** for polycythemia, **venous thromboembolism (DVT/PE)**, hypertension, BPH progression, peliosis hepatis/hepatic neoplasms, and elderly CVD signals in FAERS (`PMID:42224169`, `PMID:42723557`, OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1,045` total (`260` aging/hypogonadism/postmenopause: `NCT02679274` terminated, `NCT00123110`, `NCT06689085`); zero `HSD11B1` trials.
- **Conclusion**: Boxed warning, VTE/carcinoma/endocrine contraindications, and sub-nanomolar free exposure (`0.59–0.69 nM`) saturating `AR` (`0.4 nM`) compel `PK_SAFETY_BLOCK`.