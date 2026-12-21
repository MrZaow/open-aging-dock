<!-- task_key=pk_cmax_audit:rock2_CHEMBL2104049 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Cinprazole (`NSC289751`) -> ROCK2 (`rock2_CHEMBL2104049`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `CINPRAZOLE` (`CHEMBL2104049`, PubChem CID `5945828`, `NSC289751`) is an unapproved legacy benzimidazole-cinnamylpiperazine compound annotated as `max_phase=2.0` (`oral=false`, `parenteral=false`, `first_approval=None`) in ChEMBL with `0` `drug_indication` or `mechanism` entries.
- **OpenFDA & ClinicalTrials.gov**: OpenFDA label search returned `not_found_or_404`. ClinicalTrials.gov queries for `CINPRAZOLE` and `NSC289751` returned **`0` studies** (`0` aging trials).
- **EuropePMC & PK Gaps**: EuropePMC searches for `CINPRAZOLE`, `Cinprazol`, and `NSC289751` returned **zero clinical, pharmacokinetic, or pharmacology publications** (the only `5` hits are 2006–2007 Chinese patent abstracts on cinepazide maleate/salts mistranslating cinepazide as "cinprazole"). Consequently, **human clinical dose, `%F`, total and unbound `Cmax`, `fu`, `t1/2`, and CSF/BBB PK are completely absent**.
- **Physicochemical Profile**: `MW = 464.61`, **`ALogP = 5.14`** (`1` Ro5 violation), `PSA = 41.37 Å²`, `HBD = 0`, `HBA = 5`, and low drug-likeness **`QED = 0.32`**.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2104049`)**: `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, **`0` experimental bioactivity records** (`0` `ROCK2` potency, `0` `hERG` data; docking `-10.445 kcal/mol`, `md_verdict: null`).
- **Safety Gaps**: No human clinical safety, tolerability, or QT data exist in any queried public API.

## 3. Audit Conclusion
- With zero OpenFDA records, zero ClinicalTrials.gov trials, zero published human dosing or `Cmax`/`%F`/`fu` PK metrics, and zero verified ROCK2 potency, systemic exposure in humans cannot be established (`PK_LOW_EXPOSURE`).