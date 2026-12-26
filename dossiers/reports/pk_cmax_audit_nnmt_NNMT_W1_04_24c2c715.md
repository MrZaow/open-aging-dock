<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_04 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit (`pk_cmax_audit`): `NNMT_W1_04`

## 1. Candidate & Regulatory Identity
- **Candidate ID:** `nnmt_NNMT_W1_04` (`NNMT_W1_04`)
- **Target:** Nicotinamide N-methyltransferase (NNMT)
- **Phase / Discovery Status:** `AI Design` (Consensus docking score: `-8.736 kcal/mol`; `md_verdict`: `null`)
- **SMILES:** `COc1ccc2c(C(=O)N)c(C)[nH]c2c1`
- **IUPAC Name:** 6-methoxy-2-methyl-1H-indole-3-carboxamide (Formula: C11H12N2O2; MW: 204.23 g/mol)
- **Public Repository Verification:**
  - **PubChem:** Not indexed (`PUGREST.NotFound` by name; `CID: [0]` by SMILES).
  - **ChEMBL:** `0` exact matches and `0` analogs at >=80% Tanimoto similarity (at >=60% similarity, only distantly related 3-aroylindoles such as `CHEMBL363063` appear).
  - **FDA / EMA Labels:** None. `NNMT_W1_04` is an unapproved, pre-IND AI-designed chemical entity.

---

## 2. Human Pharmacokinetic & BBB Parameter Audit

| PK Parameter | Verified Human Value | Evidence Source / Status |
| :--- | :--- | :--- |
| **Oral / Clinical Dosing Regimen** | None established (no human dosing) | No FDA/EMA label; `0` trials |
| **Oral Bioavailability (`%F`)** | Unknown (unmeasured) | No PubMed/EuropePMC PK data |
| **Plasma Protein Binding (`fu`)** | Unknown (unmeasured) | No in vitro PPB or ADME records |
| **Peak Plasma `Cmax` (Total)** | Unknown / Not achieved in humans | `pubmed_pk_safety: []` |
| **Peak Plasma `Cmax` (Unbound)** | Unknown / Not achieved in humans | No `Cmax` or `fu` available |
| **Elimination Half-Life (`t1/2`)** | Unknown (unmeasured) | No human or animal PK literature |
| **BBB Penetration (`Kp,uu` / CSF)** | Unknown (unmeasured) | No CNS distribution studies |

**Structural & Preclinical Context:** `NNMT_W1_04` is a compact, fragment-like indole-3-carboxamide (MW 204.23 Da) bearing a 6-methoxy substituent and 2-methylindole core. While bicyclic/nicotinamide-mimetic scaffolds have been explored for NNMT inhibition (e.g., 6-methoxynicotinamide `JBSNF-000088` in PMID `29483571`, tricyclic `JBSNF-000028` in PMID `36104373`, and non-SAM-mimetic bisubstrate inhibitors in PMID `41982718`), `NNMT_W1_04` itself has zero published in vitro ADME, microsomal stability, Caco-2 permeability, or in vivo PK characterization.

---

## 3. Potency vs. Unbound Exposure & ClinicalTrials.gov Check
- **Potency vs. Unbound `Cmax`:** No biochemical or cellular NNMT `IC50` or `Ki` has been measured for `NNMT_W1_04` (only an in silico consensus docking score of `-8.736 kcal/mol`). Because human `Cmax` and `fu` are completely absent (`0` clinical data), unbound human target coverage (`Cmax,u / IC50`) cannot be demonstrated and defaults to unestablished/insufficient exposure.
- **ClinicalTrials.gov Audit:**
  - Candidate-specific trials (`NNMT_W1_04` / `6-methoxy-2-methyl-1H-indole-3-carboxamide`): **`0` studies**.
  - Broad target query (`NNMT OR "nicotinamide N-methyltransferase" OR 5-amino-1MQ OR JBSNF-000088`): returned only **`2` unrelated studies** (`NCT04052464`, observational endometrial biopsy gene-expression study; `NCT01144169`, terminated hydroxychloroquine trial in renal cell carcinoma) and **`0` interventional aging or NNMT-inhibitor clinical trials**.

---

## 4. Conclusion & Verdict
**Verdict: `PK_LOW_EXPOSURE`**

`NNMT_W1_04` has no FDA/EMA label, no PubChem/ChEMBL/PubMed PK record, and no clinical trials. Because human oral dosing, bioavailability (`%F`), plasma protein binding (`fu`), and unbound `Cmax` are completely unestablished, clinically reachable unbound exposure against NNMT cannot be supported without foundational preclinical ADME, potency (`IC50`), and PK studies.