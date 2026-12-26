<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL263193 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — nlrp3_CHEMBL263193 (`CHEMBL263193`)

**Verdict**: `PK_SAFETY_BLOCK`

### 1. Human Clinical & PK Evidence
- **ChEMBL Development Phase**: `max_phase = None` (`withdrawn_flag = False`, preclinical catalog molecule).
- **ClinicalTrials.gov v2**: `0` registered human trials.
- **OpenFDA**: `0` drug labels, `0` FAERS events.
- **Human PK Parameters**: 0 clinical PK records; `Cmax` = not reported (0 human data), `fu` = not reported, `%F` = not reported.

### 2. RDKit Physicochemical & Structural Alert Profile
- **Formula / InChIKey**: `C24H25NO3` / `QNHDUDVKCSJIOJ-UHFFFAOYSA-N`
- **Descriptors**: `MW = 375.47 Da`, `ALogP = 5.38`, `TPSA = 59.3 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 2`, `Ro5 violations = 1`, `QED = 0.6543`
- **Structural Alerts**: PAINS: None; BRENK: None; NIH: None

### 3. Preclinical Off-Target / Safety & PK Block Assessment
- **Primary ChEMBL Bioactivities**: Differentiation-inducing activity in human HL-60 promyelocytic leukemia cells with `ED50 = 6.5E-8 M` (`65 nM`, `CHEMBL688868`) and `Relative activity = 2.6` vs retinoic acid (`CHEMBL695899`, `CHEMBL1124350`, `PMID:2795600`).
- **PK / Safety Rationale**: Potent nanomolar retinoid agonism (`ED50 = 65 nM`, 2.6-fold retinoic acid potency) imposes severe class teratogenic, mucocutaneous, and hepatic retinoid toxicities; high lipophilicity (`ALogP = 5.38`, 1 Ro5 violation) further degrades chronic PK margin.

### 4. Verified Sources
- ChEMBL `CHEMBL263193` (`CHEMBL1124350`); PubChem CID `44313199`; EuropePMC `PMID:2795600`.