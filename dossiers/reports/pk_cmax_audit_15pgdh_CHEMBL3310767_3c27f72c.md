<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310767 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: `15pgdh_CHEMBL3310767`

## 1. Candidate & Target Identity
- **Candidate**: `CHEMBL3310767` (PubChem CID `118706786`, BindingDB `BDBM50047377`, InChIKey `YIQPFUPYLOVAHI-UHFFFAOYSA-N`)
- **IUPAC Name**: `2-(phenoxymethyl)-N-(pyridin-4-ylmethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine`
- **SMILES**: `c1ccc(OCc2cc3n(n2)CCCC3NCc2ccncc2)cc1`
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `15pgdh`)
- **In Silico Docking / MD**: Consensus `-10.024 kcal/mol` (`STABLE_BINDER`); **0 experimental 15-PGDH assays** in ChEMBL/PubMed.
- **Physicochemical Profile**: `C20H22N4O`, MW `334.42` g/mol (`334.4` in PubChem), `ALogP` `3.48` (PubChem `XLogP` `2`), `PSA` `51.97` Å², `HBD` `1`, `HBA` `5`, `RotatableBonds` `6`, `QED` `0.75`, `0` Lipinski Ro5 violations. No CAS registry number in PubChem (`pubchem_cas: []`).

---

## 2. Human Dosing, Bioavailability (`%F`), and PK Parameters
- **Development Phase**: Preclinical / `Catalog` (`max_phase: null`, `dosed_ingredient: false`, `oral: false`, `first_approval: null`).
- **FDA/EMA Labels**: None. Compound is an unapproved medicinal-chemistry screening analog.
- **Human Oral Dose**: None established (`N/A`).
- **Oral Bioavailability (`%F`)**: Not determined in humans (`N/A`).
- **Plasma Protein Binding (`fu`) & Half-Life (`t1/2`)**: Not reported in humans (`N/A`).
- **Human Peak Plasma `Cmax` (Total & Unbound)**: None (`N/A`; no human clinical PK studies exist, `pubmed_pk_safety: []`).
- **BBB Penetration**: No experimental human or preclinical `Kp,uu` reported for `CHEMBL3310767`. Its physicochemical properties (`MW 334.42`, `PSA 51.97 Å²`, `HBD 1`) are consistent with passive CNS permeability and it originates from an mGlu5 CNS PAM series, but rapid clearance restricts sustained exposure.

---

## 3. Literature Pharmacology & Metabolic Liability
- **Primary Source**: **PMID `24961642`** (Turlington et al., *Bioorg. Med. Chem. Lett.*, 2014, 24(15), 3641–3646; DOI `10.1016/j.bmcl.2014.04.087`; ChEMBL document `CHEMBL3351812`).
- **Known Activity**: Positive allosteric modulator (PAM) of rat metabotropic glutamate receptor 5 (`CHEMBL2564`) expressed in HEK293 cells with `EC50 = 2570.4 nM` / `2573.0 nM` (`pEC50 = 5.59`) and `68.0%` maximal glutamate-relative activity.
- **Series PK Liability**: PMID `24961642` explicitly notes that across this 5,6-bicyclic dihydropyrazolo[1,5-a]pyridine/ketone series, *"oxidative metabolism and in vivo clearance remained problematic for the series."*

---

## 4. Potency vs. Unbound Cmax & ClinicalTrials.gov Check
- **Potency vs. Exposure Gap**: Neither human `Cmax,u` (`0 nM` / unestablished) nor experimental human `15-PGDH` `IC50` exists. Even referencing its only known bioactivity (`2.57 µM` rat mGlu5 PAM `EC50`), achieving micromolar unbound systemic exposure in humans is unsupported and contradicted by the series' high oxidative clearance liability.
- **ClinicalTrials.gov**: `0` trials registered for `CHEMBL3310767` or `YIQPFUPYLOVAHI-UHFFFAOYSA-N` (`clinical_trials_count: 0`). (Broad `15-PGDH` queries only return unrelated trials such as `NCT01403103` testing cholecalciferol on colorectal 15-PGDH expression, not `CHEMBL3310767`.)

---

## 5. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL3310767` (`CID 118706786`) is an unapproved preclinical `Catalog`-stage mGlu5 PAM screening hit (`PMID 24961642`, `EC50 = 2570.4 nM`) with **no human clinical dosing, no `%F`, no human `Cmax` (`0 nM` verified exposure), 0 ClinicalTrials.gov entries, no experimental 15-PGDH potency data, and documented oxidative metabolism / high in vivo clearance liability across its chemical series**. Chronic or pulsed human target engagement at 15-PGDH cannot be supported without medicinal chemistry optimization and preclinical/clinical PK characterization.