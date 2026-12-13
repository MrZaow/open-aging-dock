<!-- task_key=deep_red_team:maob_CHEMBL118660 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `maob_CHEMBL118660` (`CID 2981363`)
- **Close-Analog & Off-Target Liability (`CHEMBL1129629`)**: `2-chloro-N-[4-(3,4-dihydro-2H-quinoline-1-carbonyl)phenyl]benzamide` is a sub-micromolar **Vasopressin `V2` antagonist (`IC50 = 420 nM`)** with `V1a = 1,600 nM`. Ring-expanded 93.6% neighbor **`CHEMBL118387`** reaches **`V2 = 29 nM` / `V1a = 45 nM`**, and `2-Me` `CHEMBL331164` hits `V2 = 200 nM`! Only `4-Cl` regioisomer `CHEMBL119551` attenuates `V2` to `1,900 nM`.
- **DMPK & Structural Gaps**: High lipophilicity (`ALogP = 5.19 > 5.0`, `1` Ro5 violation, `QED 0.67`) risks poor solubility and renal aquaporin (`V2`) polypharmacology; lacks OpenMM MD (`md = null`).
- **Conclusion (`DOWNGRADE_RISK`)**: Inferior to benzoxazine `CHEMBL116820` (`ALogP 4.29`, `V2 = 4,100 nM`); test side-by-side in `MAO-B` vs `V2` cAMP.