<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03614 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Pruvanserin -> 15-PGDH (`15pgdh_BROAD_03614`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status**: Discontinued Phase 2 selective `5-HT2A` antagonist (`EMD-281014` / `LY2422347`), evaluated for primary insomnia (`NCT00259311`, completed without posted results; `PMID:18673166`, `PMID:23616706`). OpenFDA returns `404 Not Found`.
- **Dosing, %F, Cmax, and Protein Binding**: **Zero human clinical dose (`mg`), oral `%F`, plasma `Cmax`, `t1/2`, or human plasma protein binding (`fu`) data** are published in EuropePMC, PubMed, ChEMBL, or ClinicalTrials.gov. Preclinical primate/rodent studies used `0.01–0.1 mg/kg` to match "clinically relevant plasma levels" (`PMID:29969592`, `PMID:30298296`), consistent with low-dose exposure driven by sub-nanomolar `5-HT2A` potency, while its indole core shows poor aqueous solubility (`PMID:34745530`).
- **BBB Penetration**: Moderate lipophilicity (`ALogP 3.18`, `PSA 63.13 A^2`, `HBD 1`, `MW 376.44`) supports CNS penetration, corroborated by central slow-wave sleep modulation (`PMID:20732355`, `PMID:17059817`) and anti-dyskinetic/antipsychotic effects in MPTP marmosets (`PMID:29969592`, `PMID:30443669`, `PMID:34550406`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1215661`)**: `max_phase=2.0`, `oral=false` (metadata gap), `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.76`.
- **Targets vs. 15-PGDH**: Ultra-potent **`5-HT2A` receptor antagonist** (`CHEMBL224`, `Ki = 0.48 nM`, `pChEMBL = 9.32`; `~2,000-fold` selective over `5-HT2C`, `PMID:29969592`), with secondary affinity for `sigma-1` (`Ki = 178.4 nM`), `D4` (`181.2 nM`), `5-HT1D` (`588 nM`), `5-HT2C` (`645 nM`), `5-HT2B` (`1,040 nM`), and `SERT` (`1,100 nM`). Zero `15-PGDH` bioactivity in ChEMBL (`12` potent records); docking `-10.595 kcal/mol` (`STABLE_BINDER`, `1.441 A`).
- **Safety**: `5-HT2A` insomnia programs broadly failed to demonstrate a sufficient benefit-to-risk ratio to reach approval (`PMID:23616706`). Additionally, `EMD-281014` inhibits serotonin-enhanced platelet aggregation (`PS`, `P-selectin`, `GPIIb/IIIa`) and prolongs thrombosis/bleeding times comparably to clopidogrel in mice (`PMID:24466319`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` completed Phase 2 trial (`NCT00259311` as `LY2422347`; `0` under `pruvanserin`/`EMD 281014`; `0` aging trials).
- **Conclusion**: Complete absence of quantitative human `Cmax`, `%F`, `fu`, or clinical dose data—paired with halted development, sub-nanomolar `5-HT2A` (`0.48 nM`) target saturation, and antiplatelet bleeding liability—confirms `PK_LOW_EXPOSURE`.