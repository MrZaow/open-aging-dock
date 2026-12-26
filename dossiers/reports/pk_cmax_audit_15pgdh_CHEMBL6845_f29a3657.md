<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL6845 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `15pgdh_CHEMBL6845`

## 1. Compound Identification & Clinical Status
- **Candidate ID:** `15pgdh_CHEMBL6845`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Molecule:** `CHEMBL6845` / PubChem `CID 10521037` / BindingDB `BDBM50085953`
- **Chemical Name:** `2-[(E)-3-[3-(pyridin-2-ylmethoxy)phenyl]but-2-enyl]-1,2,4-oxadiazolidine-3,5-dione`
- **SMILES:** `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1`
- **Development Phase:** `Catalog` (`max_phase: None` in ChEMBL; no CAS number in PubChem; no FDA/EMA drug label)
- **In Silico Docking / MD:** Consensus `-9.914 kcal/mol` (`STABLE_BINDER`)

---

## 2. Human Dosing, Bioavailability (%F), Plasma Cmax & BBB Penetration
No FDA/EMA label or human clinical pharmacokinetic (PK) literature exists for `CHEMBL6845` (`pubmed_pk_safety: []`, `clinical_trials_count: 0`):

| PK Parameter | Verified Human Data | Notes / Preclinical Context |
| :--- | :--- | :--- |
| **Oral / Clinical Dosing Regimen** | **None / N/A** | Preclinical catalog compound only; never dosed in humans. |
| **Oral Bioavailability (`%F`)** | **N/A (not reported)** | No human or published preclinical `%F` measurements identified. |
| **Plasma Protein Binding (`fu`)** | **N/A (not reported)** | Acidic 1,2,4-oxadiazolidine-3,5-dione moiety is likely ionized at physiological pH and protein-bound, but `fu` is unmeasured. |
| **Peak Plasma `Cmax` (Total & Unbound)** | **N/A (not reported)** | No human plasma concentration data exist (`unbound Cmax = unestablished`). |
| **Half-Life (`t1/2`)** | **N/A (not reported)** | No human or animal PK `t1/2` reported in ChEMBL/PubMed. |
| **BBB Penetration** | **N/A (not reported)** | Physicochemical profile (`MW 339.35`, `XLogP 2.9`, `ALogP 2.21`, `PSA 90.12 Å²`, `HBD 1`, `HBA 6`, `0` Lipinski violations, `QED 0.74`) includes an acidic oxadiazolidinedione headgroup (`PSA > 90 Å²`), disfavoring passive CNS/BBB penetration. |

---

## 3. Target Potency Comparison & ClinicalTrials.gov Review
- **15-PGDH Potency:** **No experimental `15-PGDH` bioassay data exist** for `CHEMBL6845` in ChEMBL or PubMed (`pubmed_novelty: []`). Target engagement is purely computational (`-9.914 kcal/mol`, `STABLE_BINDER`).
- **Verified ChEMBL Bioactivities (Non-15-PGDH):**
  1. **PTP1B (`CHEMBL335`):** `IC50 = 9,000.0 nM` (`9.0 µM`, `pChEMBL = 5.05`, recombinant enzyme) and `5.0%` inhibition at `50 µM` in rat hepatic membranes (`CHEMBL2371`) — *J Med Chem* 2000 (**PMID: 10715163**, DOI: `10.1021/jm990476x`).
  2. **Tissue-type plasminogen activator / PAI-1 (`CHEMBL1873`):** `IC50 = 24,000.0 nM` (`24.0 µM`, `pChEMBL = 4.62`) — *Bioorg Med Chem Lett* 2004 (**PMID: 15177456**, DOI: `10.1016/j.bmcl.2004.04.058`).
- **PK-to-Potency Gap:** Because human `Cmax` and `fu` are completely absent (`0` human PK studies) and known experimental activities are weak micromolar (`9–24 µM`), no human unbound exposure margin over a plausible sub-micromolar `15-PGDH` `IC50` can be established.
- **ClinicalTrials.gov:** `0` registered trials (`clinical_trials_count = 0`; no aging or non-aging NCT identifiers exist).

---

## 4. Final Verdict: `PK_LOW_EXPOSURE`
`CHEMBL6845` (`CID 10521037`) is an uncharacterized `Catalog` preclinical compound with **zero human dosing, `%F`, `fu`, `Cmax`, or clinical trial data**, no experimental `15-PGDH` potency, and only weak micromolar (`9–24 µM`) off-target records (`PMID: 10715163`, `PMID: 15177456`). Because human unbound systemic exposure is completely unestablished and cannot support chronic or pulsed target coverage, the audit concludes **`PK_LOW_EXPOSURE`**.