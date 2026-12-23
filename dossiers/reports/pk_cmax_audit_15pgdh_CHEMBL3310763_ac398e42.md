<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310763 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL3310763 (CHEMBL3310763)

**Verdict:** `PK_SAFETY_BLOCK`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL3310763` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 118706782 (InChIKey `RBJSYIKURFYWRL-UHFFFAOYSA-N`, formula `C21H22FN3O`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 351.43 Da | **ALogP:** 4.23 | **TPSA:** 39.08 A2
- **HBD:** 1 | **HBA:** 3 | **RotB:** 6 | **Ro5 violations:** 0 | **QED:** 0.7224
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (3 records)
- `CHEMBL2564` (Metabotropic glutamate receptor 5): EC50 = 316.23 nM, pChEMBL=6.50 [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells
- `CHEMBL2564` (Metabotropic glutamate receptor 5): Activity = 69.0 % [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells relative to glutamate
- `CHEMBL2564` (Metabotropic glutamate receptor 5): EC50 = 316.0 nM, pChEMBL=6.50 [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells

## 4. PK Reachability & Safety Assessment
Preclinical catalog dihydropyrazolo[1,5-a]pyridine derivative with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F. ChEMBL documents potent sub-micromolar CNS off-target activity as a rat mGlu5 positive allosteric modulator (CHEMBL2564, EC50 = 316.0 nM and 316.23 nM, pChEMBL=6.50, 69.0% efficacy, CHEMBL3351812, PMID:24961642). Combined with low TPSA (39.08 A2) and high lipophilicity (ALogP=4.23) favoring CNS penetration, plus PMID:24961642 reporting problematic oxidative metabolism and in vivo clearance for this chemical series, this potent mGlu5 CNS off-target blocks systemic 15-PGDH repurposing (PK_SAFETY_BLOCK).
