<!-- task_key=pk_cmax_audit:cd38_CHEMBL94661 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — cd38_CHEMBL94661 (CHEMBL94661)

- **Target**: `cd38` | **Verdict**: `PK_SAFETY_BLOCK`
- **Clinical & Regulatory Status**: Preclinical catalog molecule (`max_phase=None`, `oral=False`, PubChem CID `44326578`). ClinicalTrials.gov v2 returned 0 studies (`CHEMBL94661`); OpenFDA returned 404; EuropePMC returned 0 hits for `"CHEMBL94661"` and `"CHEMBL1202891"`.
- **Human PK Parameters**: 0 human PK data (`Cmax`: none, `fu`: none, `%F`: none).
- **RDKit Physicochemical & Alert Profile**: MW 328.46 Da, ALogP 4.63, TPSA 24.06 A^2, HBD 2, HBA 2, RotB 2, Ro5 violations 0, QED 0.7165, PAINS [none], Brenk [none].
- **ChEMBL Bioactivity & Off-Target Liability**: `CHEMBL94661` has 0 direct ChEMBL activities, but PubChem CID `44326578` (`InChIKey UBWSICCCWLIMEQ-UHFFFAOYSA-N`) maps directly to ChEMBL synonym `CHEMBL1202891`, which in `CHEMBL1129044` (`PMID:8709108`) exhibits potent serotonergic activity: `5-HT2B` (`CHEMBL323`, `-Log KB = 9.75`), `5-HT2C` (`CHEMBL324`, `Ki = 2.089 nM`), and `5-HT2A` (`CHEMBL322`, `Ki = 3.548 nM`, `-Log KB = 8.07`).
- **PK/Safety Rationale**: Low TPSA (`24.06 A^2`) and high lipophilicity (`ALogP 4.63`) favor BBB penetration, creating severe CNS and cardiac valvulopathy/serotonergic off-target liability without human PK.