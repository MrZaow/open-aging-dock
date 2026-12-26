<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4543468 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL4543468` (`15pgdh_CHEMBL4543468`)

## 1. Candidate & Regulatory Status
- **Identifier:** `CHEMBL4543468` (PubChem CID `155510636`; IUPAC: *N*-[2-(2-chlorophenyl)ethyl]-2-phenyl-1,3-thiazole-4-carboxamide)
- **SMILES:** `O=C(NCCc1ccccc1Cl)c1csc(-c2ccccc2)n1`
- **Target Evaluated:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`), computational docking `consensus_kcal = -10.035 kcal/mol`, `md_verdict = STABLE_BINDER`
- **Development Phase:** `Catalog` / early preclinical research compound (`max_phase = null`, `dosed_ingredient = false`, `first_approval = null`, no CAS registry entry in PubChem, no FDA or EMA drug label).

## 2. Human Oral Dosing, Bioavailability (%F), & Plasma PK Parameters
A direct query of ChEMBL, PubChem, Europe PMC, and ClinicalTrials.gov confirms that **`CHEMBL4543468` has never been administered to humans** and has **no published *in vivo* or clinical PK data**:
- **Human Oral / Clinical Dosing Regimen:** Not established (`N/A`; preclinical/catalog status only).
- **Oral Bioavailability (`%F`):** Unknown (not measured in humans or reported in preclinical literature).
- **Plasma Protein Binding (`fu`) & Half-Life (`t1/2`):** Unknown (no empirical `fu` or clearance data).
- **Human Peak Plasma `Cmax` (Total & Unbound):** Not established (`N/A` / `0 nM` documented human exposure).
- **BBB Penetration:** Not experimentally measured. From computed descriptors (ChEMBL / PubChem CID `155510636`: MW `342.85 g/mol`, `XLogP = 4.8` / `alogp = 4.44`, `PSA = 41.99 Å²`, `HBD = 1`, `HBA = 3`, `RotatableBondCount = 5`, `QED = 0.74`, 0 Lipinski Ro5 violations), the low PSA and low molecular weight are compatible with passive membrane/BBB permeation, but high lipophilicity (`XLogP 4.8`) predicts low unbound fraction (`fu`) and potential hepatic first-pass liability.

## 3. Potency Comparison & Literature / ClinicalTrials.gov Audit
- **ChEMBL Bioactivity (`CHEMBL4543468`):** `0` nM-potency records against `15-PGDH` (`chembl_total_nM_records = 0`). The single ChEMBL activity record (`activity_id: 19054070`, `assay_chembl_id: CHEMBL4356096`, `document_chembl_id: CHEMBL4354811`, PMID `31556611`, Liu et al., *J. Med. Chem.* 2019;62(20):9299–9314, DOI `10.1021/acs.jmedchem.9b01313`) tested this molecule solely in an *in vitro* HRE-dependent dual-luciferase reporter assay for HIF-1α transcriptional inhibition in human HCCLM3 cells (`54.1%` inhibition at `10 µM`). In that publication, a different analog (`30m`) was advanced as the lead, not `CHEMBL4543468`.
- **Unbound Human `Cmax` vs. Target Potency:** With no human dosing (`Cmax,u` unavailable) and no experimental `15-PGDH` IC50/Ki (only *in silico* `-10.035 kcal/mol` consensus docking), achieving a therapeutic unbound `Cmax` for `15-PGDH` inhibition in humans is completely unsubstantiated.
- **ClinicalTrials.gov Audit:** `0` clinical trials exist for `CHEMBL4543468` or `2-phenylthiazole-4-carboxamide` (including aging or age-related indications). A target-level search for `15-PGDH` returns only unrelated biomarker/supplement/repurposing trials (e.g., `NCT01403103`, `NCT01465113`, `NCT01647776`, `NCT00923949`, `NCT01661764` studying vitamin D, pioglitazone, or fish oil), none evaluating `CHEMBL4543468`.

## 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL4543468` is an uncharacterized preclinical aryl carboxamide with no FDA/EMA label, no clinical trials, no experimental `15-PGDH` bioactivity, and zero documented human oral dosing, bioavailability (`%F`), or plasma `Cmax` exposure. It fails the clinical PK reachability gate for `15-PGDH` under `PK_LOW_EXPOSURE`.