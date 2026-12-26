<!-- task_key=pk_cmax_audit:ephx2_CHEMBL117669 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL117669` (`ephx2_CHEMBL117669`)

## 1. Compound Identification & Development Stage
- **Candidate ID:** `ephx2_CHEMBL117669`
- **Target Evaluated:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `consensus_kcal = -11.181`, `md_verdict = null`)
- **Primary Identifiers:**
  - **ChEMBL:** `CHEMBL117669` (`pref_name: null`, `max_phase: null`, `phase: Catalog`)
  - **PubChem:** `CID 44343631` (no CAS registry number listed in PubChem)
  - **BindingDB:** `BDBM50148364`
  - **InChIKey:** `LVOGMNHMHJMCPC-AATRIKPKSA-N`
  - **IUPAC Name:** `2-{(E)-1-Methyl-3-[4-(3-trifluoromethyl-benzyloxy)-phenyl]-allyl}-[1,2,4]oxadiazolidine-3,5-dione`
  - **SMILES:** `CC(/C=C/c1ccc(OCc2cccc(C(F)(F)F)c2)cc1)n1oc(=O)[nH]c1=O`
- **Origin Literature:** Preclinical medicinal-chemistry SAR compound reported by Wyeth Research in *Bioorg. Med. Chem. Lett.* 2004;14(13):3477–3480 (`CHEMBL1147467`, PMID `15177456`, DOI `10.1016/j.bmcl.2004.04.058`, Gopalsamy et al., *"Design and synthesis of oxadiazolidinediones as inhibitors of plasminogen activator inhibitor-1"*).

---

## 2. Human Dosing & Clinical Pharmacokinetics Audit
No FDA/EMA drug label, regulatory filing, or human PK publication exists for `CHEMBL117669`.

| PK Parameter | Verified Status for `CHEMBL117669` | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **None** (never tested in humans; preclinical catalog compound) | ChEMBL (`max_phase: null`), ClinicalTrials.gov |
| **Oral Bioavailability (`%F`)** | **Unknown** (no human or published PK study found) | EuropePMC / PubMed / PubChem |
| **Plasma Protein Binding (`fu`)** | **Unknown** (unmeasured; XLogP `4.6` + acidic oxadiazolidinedione NH suggests high protein binding risk) | PubChem / ChEMBL |
| **Peak Plasma `Cmax` (Total)** | **None / Uncharacterized in humans** | EuropePMC / PubMed / ClinicalTrials.gov |
| **Peak Plasma `Cmax` (Unbound)** | **None / Uncharacterized in humans** | EuropePMC / PubMed / ClinicalTrials.gov |
| **Elimination Half-Life (`t1/2`)** | **Unknown** | EuropePMC / PubMed |
| **BBB Penetration** | **Unmeasured in humans** (TPSA `77.23 Å²`, MW `406.36`, XLogP `4.6`, HBD `1`, HBA `5`, 0 Ro5 violations) | PubChem / ChEMBL |

---

## 3. Potency vs. Unbound Human Exposure & Clinical Trials
- **EPHX2 (sEH) Experimental Potency:** **0 bioactivity records** exist for `CHEMBL117669` against `EPHX2` in ChEMBL or PubChem BioAssay; its pairing with EPHX2 rests solely on computational docking (`consensus_kcal = -11.181`).
- **Known Experimental Bioactivity:** Only 1 ChEMBL activity record (`CHEMBL812494` / PubChem `AID 210738`, PMID `15177456`) exists, showing weak micromolar activity in an assay against tissue-type plasminogen activator (`CHEMBL1873`, UniProt `P00750`) for PAI-1 inhibition: `IC50 = 5800 nM` (`5.8 µM`, `pChEMBL = 5.24`).
- **Unbound `Cmax` vs. Potency:** Because no human dosing or systemic PK exposure has ever been established (`Cmax,u` = uncharacterized / 0 in humans), achievable unbound plasma and CNS exposures cannot support target engagement at `EPHX2` or even at its weak `5.8 µM` catalog assay potency.
- **ClinicalTrials.gov Audit:** **0 clinical trials** found (`clinical_trials_count = 0`; confirmed `0` studies via ClinicalTrials.gov API v2 queries for `CHEMBL117669`, `LVOGMNHMHJMCPC-AATRIKPKSA-N`, and `oxadiazolidinedione`).

---

## 4. Final Verdict: `PK_LOW_EXPOSURE`
`CHEMBL117669` is an early preclinical screening/SAR oxadiazolidinedione (`max_phase: null`, 0 clinical trials) with **no human dosing, no `%F`, no `fu`, no `Cmax`, and no BBB PK data**, plus **no experimental EPHX2 activity**. Without any established human systemic or tissue exposure (and only weak `5.8 µM` activity on `CHEMBL1873`), chronic or target-relevant exposure in humans is unsubstantiated.