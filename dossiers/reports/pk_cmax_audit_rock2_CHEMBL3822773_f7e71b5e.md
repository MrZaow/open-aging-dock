<!-- task_key=pk_cmax_audit:rock2_CHEMBL3822773 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PX-102 (PX-20606 / PX-104) -> ROCK2 (`rock2_CHEMBL3822773`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Tested solely as an oral drinking solution in two Phase 1 healthy volunteer trials (`NCT01998659` single ascending dose, `N=54`; `NCT01998672` multiple ascending dose at `0.5`, `1.0`, and `1.5 mg/kg`, `N=42`; `OpenFDA` not found).
- **PK & Physicochemical Profile**: Quantitative human `Cmax`, `%F`, `t1/2`, `PPB%` (`fu`), and CSF/BBB data are completely unpublished. Physicochemical properties in ChEMBL are severely suboptimal: `MW = 554.86`, extreme **`ALogP = 8.73`** (`2` Ro5 violations), **`QED = 0.24`**, `PSA = 72.56 Å²`, `oral=false`, implying extremely poor aqueous solubility and very high nonspecific plasma/tissue binding.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3822773`)**: Phase `2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Potent non-steroidal **Bile acid receptor (FXR) agonist (`EC50 = 4.0 nM`, `pChEMBL = 8.40`, `CHEMBL2047`)**. Zero `ROCK2` or `hERG` bioactivity in ChEMBL (`6` records).
- **Safety Blockers (`PMID:38409114`, `PMID:35267068`)**: Clinical development of PX-102 was abandoned in favor of intestinally-biased analog cilofexor specifically because **PX-102 caused a 2-fold increase in alanine aminotransferase (ALT) activity and adverse cholesterol changes in healthy human volunteers** (`PMID:38409114`). Mechanistic hepatotoxicity studies (`PMID:35267068`) further demonstrated that PX-102 reduces hepatocyte mitochondrial membrane potential and ATP and triggers **hepatocellular apoptosis** and liver injury (`5–15 mg/kg` in HFD mice) via FXR/SHP signaling.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` completed Phase 1 SAD/MAD studies (`NCT01998659`, `NCT01998672`), `0` aging trials.
- **Conclusion**: Clinical human ALT elevation (`2-fold`), FXR/SHP-mediated hepatocellular apoptosis, discontinued status, and `ALogP 8.73` / `QED 0.24` liabilities enforce `PK_SAFETY_BLOCK`.