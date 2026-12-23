<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL104150 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL104150 (CHEMBL104150)

**Verdict:** `PK_SAFETY_BLOCK`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL104150` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 7524440 (InChIKey `SNTMETDIRCPREC-UKTHLTGXSA-N`, formula `C17H12Cl2O`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 303.19 Da | **ALogP:** 5.21 | **TPSA:** 17.07 A2
- **HBD:** 0 | **HBA:** 1 | **RotB:** 1 | **Ro5 violations:** 1 | **QED:** 0.6612
- **Alerts:** PAINS: none (count=0); BRENK: Michael_acceptor_1 (count=1)

## 3. Verified ChEMBL Bioactivities (4 records)
- `CHEMBL389` (P388): IC50 = 13100.0 nM, pChEMBL=4.88 [CHEMBL1135506, PMID:12086496] — Inhibitory activity against Murine P388 cells
- `CHEMBL386` (L1210): IC50 = 210000.0 nM [CHEMBL1135506, PMID:12086496] — Inhibitory activity against L1210 leukemia cells
- `CHEMBL3879801` (NON-PROTEIN TARGET): IC50 = 28600.0 nM, pChEMBL=4.54 [CHEMBL1135506, PMID:12086496] — Inhibitory concentration against proliferation of human Molt 4/C8 cells
- `CHEMBL382` (CCRF-CEM): IC50 = 9770.0 nM, pChEMBL=5.01 [CHEMBL1135506, PMID:12086496] — Inhibitory concentration against CEM T-lymphocytes

## 4. PK Reachability & Safety Assessment
Preclinical catalog 2-arylidenebenzocycloalkanone with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F. RDKit flags Ro5=1 (ALogP=5.21 > 5) and BRENK alert Michael_acceptor_1 (alpha,beta-unsaturated ketone). ChEMBL and PMID:12086496 (CHEMBL1135506) confirm broad mammalian cellular cytotoxicity across four assays: CCRF-CEM IC50 = 9770.0 nM (pChEMBL=5.01), P388 IC50 = 13100.0 nM (pChEMBL=4.88), Molt 4/C8 IC50 = 28600.0 nM (pChEMBL=4.54), and L1210 IC50 = 210000.0 nM. Potent cytotoxicity plus reactive Michael acceptor mandates PK_SAFETY_BLOCK.
