<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124677 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL124677 (CHEMBL124677)

**Verdict:** `PK_SAFETY_BLOCK`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL124677` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 12902606 (InChIKey `WGSFJMNZSXPOLC-UHFFFAOYSA-N`, formula `C19H18N4OS`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 350.45 Da | **ALogP:** 2.9 | **TPSA:** 58.95 A2
- **HBD:** 2 | **HBA:** 3 | **RotB:** 5 | **Ro5 violations:** 0 | **QED:** 0.6931
- **Alerts:** PAINS: none (count=0); BRENK: Thiocarbonyl_group (count=1)

## 3. Verified ChEMBL Bioactivities (1 records)
- `CHEMBL376` (Rattus norvegicus): Inhibition = -3.4 % [CHEMBL1122344, PMID:6402597] — Gastric antisecretory activity at the dose of 100 mg/kg in pylorus lygated rats

## 4. PK Reachability & Safety Assessment
Preclinical catalog pyridazinone-thiourea derivative with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. RDKit flags BRENK structural alert Thiocarbonyl_group (thiourea reactive/toxicophore motif associated with metabolic bioactivation and thyroid/hepatotoxicity liabilities). ChEMBL contains only 1 negative rat gastric antisecretory record at 100 mg/kg (CHEMBL376, Inhibition = -3.4%, CHEMBL1122344, PMID:6402597). Thiocarbonyl toxicophore alert triggers PK_SAFETY_BLOCK.
