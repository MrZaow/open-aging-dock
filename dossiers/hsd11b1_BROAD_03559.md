## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_03559` — **Pregnenolone**, `CHEMBL253363`, PubChem CID `8955`, CAS `145-13-1`, OTC supplement / endogenous prohormone.
- **Docking Summary**: Ensemble Vina `-11.279 kcal/mol`, `max_tanimoto=0.1786`, QED `0.7224`, 12 contacts / 1 polar contact.

## Oral Bioavailability, PubMed Overlap & Endocrine Audit
- **PubMed Overlap**: **10 PubMed hits** linking pregnenolone and HSD11B1 steroidogenesis pathways (PMIDs `38361932`, `33024080`, `23435015`, `15241728`, `31630306`).
- **Oral Bioavailability & First-Pass Metabolism**: `oral = False` in ChEMBL; exhibits **low and variable oral `%F`** due to heavy gut-wall and hepatic first-pass metabolism via HSDs/CYPs. Typical `10–50 mg` OTC doses give modest plasma spikes; `300–500 mg/day` micronized/oil-softgel regimens are needed for sustained systemic exposure.
- **Endocrine Confounder**: Endogenous precursor to **cortisol, aldosterone, progesterone, DHEA, testosterone, and estrogens** (`SHBG Kd = 70.8 nM`, `CBG Ki = 5.89 uM`, `0 / 2,250` active PubChem assays). High chronic OTC dosing can cause acne, hirsutism, anxiety/irritability, and unpredictable HPA/steroid axis shifts that could paradoxically **increase** rather than decrease tissue glucocorticoids.

## Regimen Classification & Verdict
- **Regimen Fit**: **`EXCLUDED_ENDOCRINE_PROHORMONE`** -> **`REJECTED_CLINICAL_SAFETY`**.
- **Exclusion Rationale (Boltz-2 `80.1%`, MD `1.355 A`)**: High Boltz-2 score confirms the 3D/MD pipeline accurately detects the steroidal binding pocket of `11beta-HSD1`, but **pregnenolone is intentionally excluded from clinical repurposing**. As the upstream endogenous "mother" steroid prohormone, oral pregnenolone converts rapidly into **progesterone, allopregnanolone, DHEA, testosterone, estrogens, and cortisol** — risking paradoxical glucocorticoid elevation, PMDD exacerbation via allopregnanolone GABA-A swings, and HPA/gonadal negative-feedback suppression when taken chronically. Priority on `HSD11B1` is restricted to **non-steroidal** inhibitors.