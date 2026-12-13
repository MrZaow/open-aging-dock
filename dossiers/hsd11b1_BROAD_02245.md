## Target & Candidate Overview
- **Target**: `hsd11b1` (`CHEMBL4235`) | **Candidate**: `indirubin` (`BROAD_02245`, ChEMBL `CHEMBL35349`, PubChem CID `10177`, CAS `479-41-4`)
- **Atlas Metrics**: Phase `Phase 2/Phase 3`, Consensus Docking `-10.361 kcal/mol`, QED `0.7175`, MD `MARGINAL_BINDER (RMSD 3.556 A, int -27.43 kcal/mol)`.

## Verified ChEMBL Pharmacology & Safety
- **Regulatory Metadata**: `bbw=0`, `withdrawn_flag=False`, `oral=False`, `first_approval=None`
- **Evidence**: Indirubin (`CHEMBL35349`, `CAS 479-41-4`, `CID 10177`, `oral=False`, `PSA 65.45 A^2`) is a poorly soluble bis-indole `CDK`/`GSK-3` inhibitor and potent Aryl hydrocarbon receptor (`AhR`) agonist (`PMID 42312138`, `42385421`) triggering `CYP1A1/1B1` induction and GI/hematologic toxicity alongside `MARGINAL_BINDER` instability (`3.556 A`).

## Clinical PK & Delivery Assessment
Evaluated against human oral bioavailability, primary mechanism selectivity, and chronic geroprotective safety window.

## Verdict
**REJECTED_CLINICAL_SAFETY**: Multi-kinase CDK/GSK-3 & AhR agonist (oral=False, MARGINAL_BINDER 3.556 A) causing CYP1A1 bioactivation and GI/hematologic toxicity.