<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17818 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK Audit (`pk_cmax_audit`): `15pgdh_CHEMBL17818`

## 1. Compound Identity & Regulatory Status
* **Candidate / Target:** `CHEMBL17818` against **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / HPGD)**
* **Identifiers:** ChEMBL `CHEMBL17818` | PubChem `CID 13912279` | SureChEMBL `SCHEMBL10751084` | InChIKey `JJXHXICQNSSQHO-UHFFFAOYSA-N`
* **Chemical Name & Structure:** *N*-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide (`C19H19NO3S`, SMILES `CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1`)
* **Physicochemical Properties (ChEMBL / PubChem):** MW `341.43 g/mol`, ALogP `4.18` (XLogP `4`), TPSA `55.40 Å²`, HBD `1`, HBA `3`, Rotatable Bonds `6`, Aromatic Rings `3`, Ro5 violations `0`
* **Development Phase & Labels:** `Catalog` (`max_phase: null`, `pref_name: null`, `first_approval: null`, no CAS assigned in PubChem). **No FDA or EMA label exists.**
* **Origin / Literature:** Disclosed in 1980s Wyeth patents (`US4675405`, `EP-0232954-A2`, `JP-S62190159-A`) and a single medicinal chemistry paper (`CHEMBL1124479`, PMID `2498516`, *J. Med. Chem.* 1989) investigating *N*-[(arylmethoxy)phenyl] sulfonamides as leukotriene D4 (LTD4) antagonists.

---

## 2. Human Dosing & Clinical Pharmacokinetics
* **Human Oral/Clinical Regimen:** **None** (preclinical catalog compound; never tested in humans).
* **Oral Bioavailability (`%F`):** **Not established in humans or standard PK species.** The sole *in vivo* record (PubChem BioAssay AID `76253` / PMID `2498516`) reports **42.0% inhibition** of LTD4-induced bronchoconstriction in guinea pigs following a high **50 mg/kg intraduodenal (i.d.)** dose.
* **Peak Plasma `Cmax` (Total & Unbound):** **Not established (0 nM human exposure)**; `0` PubMed PK/safety records exist for `CHEMBL17818`.
* **Plasma Protein Binding (`fu`) & Half-Life (`t1/2`):** **No experimental data.** Given high lipophilicity (ALogP `4.18`) and 3 aromatic rings (naphthyl + phenyl sulfonamide), substantial albumin binding (low `fu`) is expected, though unmeasured.
* **BBB Penetration:** **Not measured.** While MW (`341.43`) and TPSA (`55.40 Å²`) fall in a CNS-permissive range, zero brain-to-plasma (`Kp,uu`) or CSF measurements exist, and systemic exposure itself is unestablished.

---

## 3. Target Potency vs. Unbound Exposure & ClinicalTrials.gov
* **15-PGDH Potency vs. `Cmax,u`:**
  * *In silico* docking (`consensus_kcal: -9.832`, `md_verdict: STABLE_BINDER`) suggests stable binding, **but `CHEMBL17818` has 0 biochemical 15-PGDH (`HPGD`) activity records in ChEMBL** (`chembl_total_nM_records: 0`).
  * Its only measured activity is weak preclinical LTD4 antagonism (42% inhibition at 50 mg/kg i.d. in guinea pig; PMID `2498516`); the lead analog from that series was the trifluoromethanesulfonamide quinoline derivative Wy-48,252, not `CHEMBL17818`.
  * With **no human dosing and no measured `Cmax,u`**, the `Cmax,u / IC50` ratio is **0 / undefined**, providing no viable clinical PK window for chronic 15-PGDH inhibition.
* **ClinicalTrials.gov Audit:**
  * Trials testing `CHEMBL17818`: **0** (`clinical_trials_count: 0`).
  * Trials referencing `15-PGDH OR HPGD` (e.g., `NCT01465113`, `NCT01661764`, `NCT06778538`, `NCT07751263`, `NCT01127867`) are observational/biomarker or nutritional (vitamin D, DHA, fish oil) studies—none evaluate `CHEMBL17818` or small-molecule 15-PGDH inhibitors for aging.

---

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL17818` is an unapproved, non-clinical catalog sulfonamide (`US4675405` / PMID `2498516`) with **zero human PK, zero `%F`, zero `Cmax,u` data, and no experimental 15-PGDH potency**. Without clinical dosing or measurable systemic unbound exposure in humans, it fails translational PK reachability for chronic aging/15-PGDH modulation and requires *de novo* preclinical ADME/PK profiling and biochemical IC50 validation before advancement.