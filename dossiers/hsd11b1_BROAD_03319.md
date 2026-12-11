## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_03319` — **Perfluorodecalin (`C10F18`)**, `CHEMBL1371129`, PubChem CID `9386`, CAS `306-94-5`, `max_phase = 2.0`.
- **Docking Summary**: Ensemble Vina `-12.713 kcal/mol` (`conf1=-12.447`, `conf2=-12.979`), `max_tanimoto=0.0545`, QED `0.4169`, 12 contacts / 4 polar contacts.

## Physicochemical & Docking Artifact Diagnosis
- **Scoring Artifact**: Perfluorodecalin has **zero H-bond donors, zero H-bond acceptors, and zero polar functional groups**; Vina's `-12.71 kcal/mol` score and 4 'polar' contacts are classic desolvation/electrostatic force-field artifacts over 18 sp3 C-F bonds.
- **ChEMBL Bioactivities**: Only weak nonspecific high-uM hits (`TDP1 5.6 uM`, `MLL 12.6 uM`). PubChem assays: `0 / 740` active.

## PubMed Novelty & Clinical PK/Safety
- **PubMed Novelty**: `"perfluorodecalin" AND HSD11B1` returned **0 hits**.
- **PK & Route Disqualification**: Virtually **0% oral systemic absorption** (inert fluorous phase passes unabsorbed through GI tract; OECD oral LD50 > 2,000 mg/kg). Systemic use is restricted to IV emulsions or surgical retinal tamponade, where clearance occurs only via slow RES retention and pulmonary exhalation; subretinal/tissue retention toxicity is documented (PMIDs `9524033`, `29669355`).

## Regimen Classification & Verdict
- **Regimen Fit**: **`REJECTED_CLINICAL_SAFETY`** (non-druglike perfluorocarbon physical liquid with ~0% oral PK and RES/tissue accumulation risk). Do not advance to MD or wet-lab HSD11B1 screening.