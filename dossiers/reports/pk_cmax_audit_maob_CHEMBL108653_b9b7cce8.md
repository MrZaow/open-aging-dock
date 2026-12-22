<!-- task_key=pk_cmax_audit:maob_CHEMBL108653 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `maob_CHEMBL108653` (`CHEMBL108653`, target `maob`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 359.21 Da | **ALogP**: 4.22 | **TPSA**: 58.2 A^2
- **HBD / HBA / RotB**: 2 / 2 / 2 | **Ro5 violations**: 0
- **QED**: 0.6734 | **Fsp3**: 0.0 | **Rings (Aromatic)**: 3 (3)
- **PAINS**: None (0) | **BRENK**: Oxygen-nitrogen_single_bond
- **InChIKey**: `COKBNZWCZJDMSP-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `258824`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL108653`, 7 records)**:
  - HIV-1 integrase (`CHEMBL3471`): 3'-processing and strand-transfer `IC50 > 100000.0 nM` (`>100 uM`, `PMID:9703465`, *J Med Chem* 1998; active salicylhydrazine analogues in this series showed considerable cytotoxicity in CEM cells, whereas O-hydroxyl removal abolished integrase inhibition).
  - PubChem BioAssay dataset (`CHEMBL1201862`, 5 qHTS hits): `Potency = 1584.9 nM` (`1.5849 uM`) in AMA1-RON antimalarial primary screen (`CHEMBL612545`), `22387.2 nM` FMDV antiviral (`CHEMBL612545`), `31622.8 nM` HCV (`CHEMBL612545`), `79432.8 nM` PTHR (`CHEMBL1793`), and `89125.1 nM` human DNA polymerase iota (`CHEMBL5391`).
- **PubChem (`CID 258824`, `NSC88167`, `MLS002694809`, 418 bioassays)**: 410 Inactive (including cytotoxicity/viability counterscreens `AID 504648`, `AID 588856`, `AID 602141`, `AID 624418`, `AID 651635`), 1 Active (`AID 686964`, MBD2 TR-FRET primary HTS), 2 Inconclusive, 5 Unspecified. No MAO-B, MAO-A, or hERG data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: despite acceptable Ro5 properties (MW 359.21, ALogP 4.22, TPSA 58.2, Ro5=0, QED 0.6734) and 410 inactive PubChem assays, the N,N'-diacylhydrazine scaffold triggers an RDKit BRENK structural alert (`Oxygen-nitrogen_single_bond` on the hydrazine N-N bond), exhibits frequent-hitter behavior across 5 ChEMBL qHTS screens (`1.58-89.1 uM`) plus `AID 686964`, and lacks human PK, MAO-B/A selectivity, Ames, and hERG clearance required for chronic dosing.
