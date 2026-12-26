<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17809 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit — `15pgdh_CHEMBL17809`

## 1. Candidate Identity & Clinical Development Status
- **Candidate / ChEMBL ID**: `CHEMBL17809` (PubChem CID: `14548131`; InChIKey: `QYDVDPFQULSOPV-UHFFFAOYSA-N`)
- **IUPAC Name**: `1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide` (ChEMBL `compound_key` `17`: `C,C,C-Trifluoro-N-[3-(quinolin-3-ylmethoxy)-phenyl]-methanesulfonamide`)
- **SMILES**: `O=S(=O)(Nc1cccc(OCc2cnc3ccccc3c2)c1)C(F)(F)F`
- **Target**: 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`), docking consensus `-10.317 kcal/mol` (`STABLE_BINDER`)
- **Development Phase**: `Catalog` / Preclinical (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`, no CAS assigned in PubChem, no FDA/EMA drug label)
- **Physicochemical Profile**: MW `382.36` g/mol (`C17H13F3N2O3S`), XLogP `3.8` (ALogP `4.08`), PSA `68.29` Å² (PubChem TPSA `76.7` Å²), HBD `1`, HBA `4` (ChEMBL) / `8` (PubChem), rotatable bonds `5`, 0 Lipinski Ro5 violations, QED `0.72`.

## 2. Human Dosing, Bioavailability (`%F`), Plasma `Cmax`, & BBB Penetration
| PK Parameter | Verified Human Value | Evidence / Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **None / N/A** | No human dosing or regulatory label (`max_phase: null`, ChEMBL / PubChem) |
| **Oral Bioavailability (`%F`)** | **Unknown (No human data)** | 0 PK studies in PubMed / ChEMBL |
| **Plasma Protein Binding (`fu`)** | **Unknown (No human data)** | Unmeasured; lipophilic (`XLogP 3.8`) acidic trifluoromethanesulfonamide |
| **Peak Plasma `Cmax` (Total & Unbound)** | **N/A (0 nM verified)** | No human or preclinical plasma concentration data reported |
| **Half-Life (`t1/2`)** | **Unknown (No human data)** | 0 human or animal PK curves in ChEMBL/PubMed |
| **BBB Penetration** | **Unknown (No data)** | Unmeasured in vivo; TPSA `68.29–76.7` Å² with `1` HBD is compatible with passive permeability if unbound exposure existed, but acidic sulfonamide ionization and efflux are untested |

**Preclinical Literature Provenance**: The sole literature record linked to `CHEMBL17809` is Musser et al., *J. Med. Chem.* 1989; 32(6):1176–1183 (PMID `2498516`, DOI `10.1021/jm00126a006`, ChEMBL document `CHEMBL1124479`, PubChem BioAssay `AID 76252`). In that study, `CHEMBL17809` (compound `17`) was evaluated as a 3-quinolinylmethoxy regioisomer of the 2-quinolinylmethoxy leukotriene D4 (LTD4) antagonist Wy-48,252 (compound `16`). Administered intraduodenally at `25 mg/kg` in guinea pigs, `CHEMBL17809` produced `-3.0%` inhibition of LTD4-induced bronchoconstriction (inactive in that assay), and no plasma PK measurements were reported.

## 3. Potency Comparison & ClinicalTrials.gov Audit
- **Target Potency vs. Unbound `Cmax`**: ChEMBL contains `0` nM-scale activity records for `CHEMBL17809` and no experimental 15-PGDH biochemical `IC50`/`Ki` data. Even assuming sub-micromolar 15-PGDH potency from the `-10.317 kcal/mol` docking score, there is **no established human unbound `Cmax`** (N/A) to compare against a target `IC50`, leaving unbound `Cmax / IC50` undefined and unachievable in humans without full preclinical ADME/PK and IND-enabling development.
- **ClinicalTrials.gov Check**:
  - `0` trials found for `CHEMBL17809`, `CID 14548131`, or `Wy-48,252`.
  - Queries for `15-PGDH` on ClinicalTrials.gov identify indirect biomarker/nutritional/observational studies (e.g., `NCT01465113`, `NCT01403103`, `NCT01661764`, `NCT01127867`, `NCT07751263`, `NCT01425476`, `NCT01769625`), and `"15-PGDH AND aging"` returned `0` trials.

## 4. Conclusion & Verdict
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL17809` is an unadvanced 1989 catalog/preclinical compound with no FDA/EMA approval, no human dosing, unknown `%F`, unknown `fu`, and no human total or unbound `Cmax` data, plus `-3.0%` activity in its only reported in vivo guinea pig assay (`25 mg/kg` intraduodenal, PMID `2498516`). It cannot support chronic or pulsed clinical 15-PGDH engagement without de novo biochemical potency validation, PK/ADME characterization, and safety profiling.