<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_02 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `NNMT_W1_02` (Target: NNMT)

## 1. Candidate & Verification Summary
- **Candidate ID / Name**: `nnmt_NNMT_W1_02` / `NNMT_W1_02`
- **Target**: Nicotinamide N-methyltransferase (NNMT)
- **SMILES**: `NC(=O)c1c(CO)[nH]c2cc(Cl)ccc12` (6-chloro-2-(hydroxymethyl)-1H-indole-3-carboxamide; formula `C10H9ClN2O2`, MW ~224.64 g/mol)
- **Development Phase**: `AI Design` (Consensus docking score: `-9.397 kcal/mol`; `md_verdict`: `null`)
- **Registry Lookups**:
  - **PubChem**: Not found (`HTTP 404: PUGREST.NotFound` in pre-fetch; SMILES query returned `CID: [0]`).
  - **ChEMBL**: `0` compounds at >=70% Tanimoto similarity.
  - **FDA / EMA Labels**: None (unapproved de novo computational candidate; no IND or regulatory label).

---

## 2. Human Dosing, Oral Bioavailability (%F), Plasma Cmax & BBB Penetration

| PK Parameter | `NNMT_W1_02` Observed Value | Evidence Basis |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **N/A (Not established)** | No human dosing, OTC use, or IND exists (`AI Design` stage). |
| **Oral Bioavailability (`%F`)** | **N/A (Unmeasured)** | No human or preclinical rodent PK studies exist for this structure. |
| **Plasma Protein Binding (`fu`)** | **N/A (Unmeasured)** | No experimental PPB assay reported. |
| **Peak Plasma `Cmax` (Total & Unbound)** | **N/A (Unmeasured)** | No human plasma concentration-time data available. |
| **Terminal Half-Life (`t1/2`)** | **N/A (Unmeasured)** | No clinical or animal PK profiling available. |
| **BBB Penetration (`Kp,uu`)** | **N/A (Unmeasured)** | No CSF or brain-to-plasma partitioning data; contains primary carboxamide (`-CONH2`), hydroxymethyl (`-CH2OH`), and indole NH (4 donor hydrogens), which can constrain passive BBB permeability without optimization. |

### Class-Wide NNMT Inhibitor PK Context (PubMed)
Literature across the NNMT small-molecule inhibitor class confirms that **no human clinical PK parameters (`%F`, `Cmax`, `t1/2`) have been established** for selective NNMT inhibitors:
- **PMID `42067476`** (*Trends Pharmacol Sci*, Jun 2026): Reviews NNMT inhibitor clinical translation and notes that prior small-molecule NNMT inhibitors suffered from *"insufficient target engagement, reduced bioavailability, and unknown safety profiles"*, resulting in limited preclinical success across metabolic, fibrotic, and oncology indications.
- **PMID `34304009`** (*J Pharm Biomed Anal*, Sep 2021): Reports rat plasma/urine LC-MS/MS bioanalysis for preclinical probe 5-amino-1-methylquinolinium (5-AMQ) for preclinical PK/oral bioavailability studies, not human clinical PK.
- **PMID `36288465`** (*J Med Chem*, Nov 2022), **PMID `40209950`** (*J Biol Chem*, Jun 2025), and **PMID `41982718`** (*ACS Med Chem Lett*, Apr 2026): Describe preclinical uncompetitive azaindoline carboxamide probes, nicotinamide-analog turnover inhibitors, and non-SAM-mimetic bisubstrate inhibitors; all remain in preclinical medicinal chemistry or in vivo tool-probe characterization.

---

## 3. Unbound Cmax vs. Target Potency & ClinicalTrials.gov Audit
- **Potency vs. `Cmax,u` Comparison**: Neither a biochemical/cellular `IC50`/`Ki` nor a human unbound `Cmax` (`Cmax,u`) exists for `NNMT_W1_02`. The only available metric is an in silico consensus docking score (`-9.397 kcal/mol`) with `md_verdict: null`. Consequently, a `Cmax,u / IC50` target-engagement margin cannot be computed and remains experimentally unproven.
- **ClinicalTrials.gov Audit**:
  - Pre-fetched query returned `0` trials (`clinical_trials_count: 0`).
  - Direct ClinicalTrials.gov v2 search (`NNMT OR "nicotinamide N-methyltransferase" OR 5-amino-1MQ`) returned `2` unrelated records (`NCT04052464` — observational endometrial biopsy gene expression; `NCT01144169` — terminated hydroxychloroquine study in renal cell carcinoma).
  - **0 clinical trials** evaluate `NNMT_W1_02` or any selective NNMT inhibitor for aging or age-related indications.

---

## 4. Verdict: `PK_LOW_EXPOSURE`
`NNMT_W1_02` is classified as **`PK_LOW_EXPOSURE`** because it is an unvalidated de novo `AI Design` molecule with zero human or preclinical PK evidence (`%F`, `fu`, `Cmax`, `t1/2`, and BBB penetration are all unmeasured), zero biochemical/cellular `IC50` confirmation, zero clinical trials, and belongs to a target class historically constrained by low oral bioavailability and insufficient in vivo target engagement (PMID `42067476`). Before advancing, experimental ADME/PK (aqueous solubility, Caco-2/PAMPA, hepatocyte CLint, PPB `fu`, and mouse/rat PO `%F` and `Cmax,u`) alongside enzymatic/cellular NNMT `IC50` validation are required.