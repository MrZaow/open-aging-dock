## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_03585` — **Progesterone**, `CHEMBL103`, PubChem CID `5994`, CAS `57-83-0`, Launched (`max_phase = 4.0`).
- **Docking Summary**: Ensemble Vina `-11.163 kcal/mol`, `max_tanimoto=0.2073`, QED `0.7013`, 16 contacts / 1 polar contact.

## PubMed Novelty, Oral Bioavailability & Safety Audit
- **PubMed Overlap**: **117 PubMed hits** linking progesterone and 11beta-HSD1/HSD11B2 (e.g., PMIDs `38361932`, `38805506`, `31600723`).
- **Oral Bioavailability Failure**: Non-micronized oral progesterone has **<10% oral `%F`** due to massive gut/hepatic `5alpha/5beta`-reductase & CYP3A4 first-pass metabolism; even 200 mg micronized oral progesterone yields only `Cmax ~ 10–17 ng/mL` (`32–54 nM` total).
- **FDA Black Box Warning (`black_box_warning = 1`) & Off-Targets (`58/95 < 100 nM`)**: ChEMBL flags **cardiotoxicity, vascular toxicity, and neurotoxicity**; `Mineralocorticoid receptor Kd = 0.39 nM`, `PR EC50 = 0.9 nM`, `ER Kd = 3.9 nM`.

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`**.