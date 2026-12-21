<!-- task_key=pk_cmax_audit:rock2_CHEMBL35493 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Adozelesin -> ROCK2 (`rock2_CHEMBL35493`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Route, and Human Exposure
- **Clinical Route & Regimen**: Administered **intravenously only** (no oral formulation; `oral=False` in ChEMBL, OpenFDA `404`, `0` CT.gov trials). Phase 1/2 IV schedules:
  - Single `10-min` IV infusion q3–6w: `MTD = 180–188 µg/m²`, `RP2D = 150 µg/m²` (`PMID:8186423`, `PMID:9300573`).
  - `24-h` continuous IV infusion q6w: `RP2D = 100 µg/m²` (`PMID:8308929`).
  - `10-min` IV daily ×5 q4–6w: `MTD = 30 µg/m²/day`, `RP2D = 25 µg/m²/day` (`PMID:8824350`).
- **%F, Plasma Cmax & BBB**: Oral `%F`, human plasma `Cmax`, and `fu` were not reported in retrieved abstracts; microgram/m² IV doses imply picomolar-to-low-nanomolar plasma concentrations matching its `0.025 ng/mL` (`~50 pM`) in vitro A2780 `IC90` (`PMID:1394193`). High `MW` (`502.53`) and `PSA` (`111.20 Å²`) restrict passive BBB penetration.

## 2. ChEMBL Properties, Mechanism, and Severe Toxicity
- **ChEMBL (`CHEMBL35493`)**: `max_phase=2.0`, `MW 502.53`, `ALogP 5.30`, `PSA 111.20`, `HBD 3`, `2` Ro5 violations, `QED 0.31`, `0` ChEMBL bioactivity records (zero ROCK2 data; docking `-12.052 kcal/mol`).
- **Cytotoxic Mechanism**: Synthetic duocarmycin/CC-1065 analog that covalently alkylates adenine-N3 in the DNA minor groove at AT-rich sites (`PMID:7731958`, `PMID:39409913`), causing `70 pM` cytotoxicity (`PMID:16597469`) and irreversible G2/M arrest (`PMID:12883038`).
- **Clinical Safety Blockers**:
  1. **Prolonged Myelosuppression (DLT)**: Dose-limiting cumulative thrombocytopenia, leukopenia, and granulocytopenia requiring 4–6 week recovery intervals across all schedules (`PMID:8186423`, `PMID:8308929`, `PMID:8824350`, `PMID:9300573`).
  2. **Hypersensitivity & Fatal Pulmonary Toxicity**: Anaphylactoid/hypersensitivity reactions (`16%` in `PMID:8186423`; `2/33` in `PMID:8824350`) and `1` pulmonary fatality in a halted Phase 2 breast cancer trial (`PMID:9840723`).

## 3. Audit Rationale
- **Conclusion**: Picomolar covalent DNA alkylation, IV-only microgram dosing, severe prolonged myelosuppression, and pulmonary fatality trigger an unequivocal `PK_SAFETY_BLOCK`.