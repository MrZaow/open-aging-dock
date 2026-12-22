<!-- task_key=pk_cmax_audit:cd38_BROAD_01278 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CW-008 -> CD38 (`cd38_BROAD_01278`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Preclinical PK and Exposure Gaps
- **Clinical Status**: Strictly preclinical pyrazolo[3,4-b]pyridine/pyrazolo[1,5-a]pyridine tool compound (`CW008`; `CHEMBL4303707`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human or animal plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** parameters are published in EuropePMC, PubMed, or ChEMBL (`2` Title/Abstract PubMed papers total: `PMID:22886506`, `PMID:33784946`). Although tested in ovariectomized mice for osteogenesis (`PMID:22886506`), systemic pharmacokinetics and exposure margins were not reported. Physicochemical properties (`MW 420.38`, `ALogP 3.81`, `PSA 97.20 A^2`, `HBD 2`, `0` Ro5, `QED 0.46`) show borderline `PSA` (`>90 A^2`) for CNS entry.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4303707`)**: `6` total bioactivity records and **`0` potent (`pChEMBL >= 5.0`) target records** (`hERG`: none; drug warnings: none). Tested screens were inactive/weak: `SARS-CoV-2 3CL-Pro` (`27.8%` inhibition at `20 uM`), `SARS-CoV-2` Caco-2 (`8.27%` at `10 uM`), `VERO-6` (`-0.08%` at `10 uM`), and `HDAC6` (`1.3–8.5%`). Zero experimental `CD38` bioactivity; docking `-10.846 kcal/mol` (`STABLE_BINDER`, `1.63 A`).
- **Pharmacology & Safety**: Identified phenotypically as a **cAMP/PKA/CREB pathway activator** promoting human MSC osteogenesis and suppressing leptin (`PMID:22886506`), and used as a positive control enhancing gap-junction intercellular communication in placental `HTR-8/SVneo` cells (`PMID:33784946`). No specific cytotoxicity or hERG block was identified in available literature/ChEMBL, though direct molecular target potency and therapeutic window remain uncharacterized.

## 3. Audit Rationale
- **Conclusion**: Preclinical status with zero human or animal PK (`%F`, `Cmax`, `fu`), zero potent ChEMBL target potency (`0` `pChEMBL >= 5` records), and unvalidated `CD38` activity establishes `PK_LOW_EXPOSURE`.