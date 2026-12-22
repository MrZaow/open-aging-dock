<!-- task_key=pk_cmax_audit:cd38_CHEMBL108653 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: cd38_CHEMBL108653 (`CHEMBL108653`)

- **Target:** `cd38`
- **Verdict:** `PK_SAFETY_BLOCK`
- **Clinical / Regulatory Status:** `max_phase = None`, `oral = False`, ClinicalTrials.gov v2 = `0` studies, OpenFDA drug labels = `0`, PubChem PUG-View Pharmacokinetics = `None`.
- **Human PK Parameters:** `0` human PK studies, `Cmax = N/A (0 data)`, `fu = N/A (0 data)`, `%F = N/A (0 data)`.

### 1. Physicochemical & Structural Alert Profile (RDKit)
| Metric | Value |
| :--- | :--- |
| MW | 359.21 Da |
| ALogP | 4.22 |
| TPSA | 58.2 A^2 |
| HBD / HBA / RotB | 2 / 2 / 2 |
| Ro5 Violations | 0 |
| QED | 0.6734 |
| PAINS Alerts | None (0) |
| BRENK Alerts | Oxygen-nitrogen_single_bond |

### 2. ChEMBL & PubChem Bioactivity Evidence
- **PubChem:** `CID:258824` (`assays total = 418`, `active = 1`).
- **Human immunodeficiency virus type 1 integrase** (Human immunodeficiency virus 1, `CHEMBL3471`): `IC50 > 100000.0 nM` | `CHEMBL1131060` (PMID:9703465) — Inhibition of HIV-1 integrase enzyme at 3`- processing stage of DNA integration
- **Human immunodeficiency virus type 1 integrase** (Human immunodeficiency virus 1, `CHEMBL3471`): `IC50 > 100000.0 nM` | `CHEMBL1131060` (PMID:9703465) — Inhibitory concentration as 50% inhibition of HIV-1 integrase enzyme at strand transfer stage of DNA integration.
- **DNA polymerase iota** (Homo sapiens, `CHEMBL5391`): `Potency  89125.1 nM` | `CHEMBL1201862` (PMID:None) — PUBCHEM_BIOASSAY: qHTS for Inhibitors of Polymerase Iota. (Class of assay: confirmatory) [Related pubchem assays (depositor defined):AID588623]
- **Unchecked** (None, `CHEMBL612545`): `Potency  31622.8 nM` | `CHEMBL1201862` (PMID:None) — PubChem BioAssay. qHTS Assay for Inhibitors of Hepatitis C Virus (HCV). (Class of assay: confirmatory) 
- **Parathyroid hormone/parathyroid hormone-related peptide receptor** (Homo sapiens, `CHEMBL1793`): `Potency  79432.8 nM` | `CHEMBL1201862` (PMID:None) — PubChem BioAssay. qHTS of PTHR Inhibitors: Primary Screen.   (Class of assay: confirmatory) 
- **Unchecked** (None, `CHEMBL612545`): `Potency  1584.9 nM` | `CHEMBL1201862` (PMID:None) — PubChem BioAssay. qHTS for Inhibitors of AMA1-RON; Towards Development of Antimalarial Drug Lead: Primary Screen.   (Class of assay: confirmatory) 
- **Unchecked** (None, `CHEMBL612545`): `Potency  22387.2 nM` | `CHEMBL1201862` (PMID:None) — PubChem BioAssay. High Throughput Screening for Foot and Mouth Disease Virus Antivirals.   (Class of assay: confirmatory) 

### 3. Literature & Clinical Cross-Check (EuropePMC / CT.gov / OpenFDA)
- **EuropePMC direct ID search (`"CHEMBL108653"`):** `0` hits.
- `PMID:9703465` (1998): Salicylhydrazine-containing inhibitors of HIV-1 integrase: implication for a selective chelation in the integrase active site.

### 4. Verdict Rationale
Carries RDKit BRENK toxicophore alert (`Oxygen-nitrogen_single_bond` matching the N-N diacylhydrazine/carbohydrazide linkage in N'-(3,4-dichlorobenzoyl)naphthalene-1-carbohydrazide, CID:258824 / NSC88167). Screened across 418 PubChem assays (active in AID:686964 TRFRET MBD2 screen) with micromolar qHTS activity in ChEMBL (CHEMBL1201862: 1584.9 nM AMA1-RON, 22387.2 nM FMDV, 31622.8 nM HCV, 79432.8 nM PTHR CHEMBL1793, 89125.1 nM Pol iota CHEMBL5391) and HIV-1 IN IC50 > 100000.0 nM (PMID:9703465); 0 human PK.