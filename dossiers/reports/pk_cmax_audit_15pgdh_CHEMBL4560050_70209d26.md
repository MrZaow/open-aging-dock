<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4560050 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Clinical Exposure Audit: `15pgdh_CHEMBL4560050` (`CHEMBL4560050`)

- **Verdict**: `PK_LOW_EXPOSURE` (Target: `15pgdh`, Source phase: `Catalog`)
- **Identifiers**: ChEMBL `CHEMBL4560050` (parent `CHEMBL4560050`, linked IDs: `CHEMBL4560050`, `max_phase=None`), PubChem CID `2222580`
- **RDKit Physicochemical Profile**: MW=264.33 Da, ALogP=3.01, TPSA=43.6 A^2, HBD=0, HBA=3, RotB=3, Ro5_violations=0, QED=0.7301, PAINS=[None], Brenk=[None], InChIKey=FQOCUHONSPHDDT-UHFFFAOYSA-N
- **Human PK & Regulatory Status**: ClinicalTrials.gov v2 hits = `0` (CHEMBL4560050:0); OpenFDA drug label hits = `0` (CHEMBL4560050:status=404/total=0); EuropePMC literature search for `CHEMBL4560050` = `0` clinical hits; Human `Cmax = N/A (0 human PK studies)`, `fu = N/A`, `%F = N/A`.

#### Verified ChEMBL Bioactivities & Safety/PK Evidence
- **ChEMBL Bioactivity (`CHEMBL4483862`, `PMID:30523084`)**: All 6 ChEMBL records show no measurable activity up to the `12.5 uM` top tested concentration (`standard_relation = '>'`): human `HepG2-CD81` (`CHEMBL4543887`, `CHEMBL4483864`) `CC50 > 12.5 uM` and `CC90 > 12.5 uM`; *Plasmodium berghei* (`CHEMBL612653`, `CHEMBL4483863`) infection `IC50 > 12.5 uM`, `IC90 > 12.5 uM`, and expression control `IC50 > 12.5 uM`, `IC90 > 12.5 uM`.
- **PK & Exposure Interpretation**: No human clinical trials (`ClinicalTrials.gov = 0`), no FDA records (`OpenFDA = 404`), and no human PK parameters (`Cmax`, `fu`, `%F`, or `t1/2` all unknown/0). Unlike `CHEMBL4553599`, ChEMBL shows only censored `> 12.5 uM` bounds without observed cytotoxicity or potent off-target/RDKit alerts; classified `PK_LOW_EXPOSURE` due to complete absence of human PK/exposure data.
