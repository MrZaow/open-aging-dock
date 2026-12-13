<!-- task_key=red_team_audit:15pgdh_AI_DES_5e025525 | type=red_team_audit | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `PIP-AMIDE-ACID` (`15pgdh_AI_DES_5e025525`)
- **Novelty & Drug-Likeness**: Live ChEMBL `>=70%` Tanimoto search returns **`0` hits** (`max_tanimoto = 0.355`), high drug-likeness (**`QED = 0.920`**), and clean N-acylated piperidine (`meta-benzonitrile` + `para-COOH` phenylacetyl) devoid of basic-amine hERG/D2/NR2B pharmacophores.
- **3D & MD Fit**: Consensus docking **`-10.959 kcal/mol`** (`NAD302_A`, `GLN148_A`, `ASN95_A`, `PHE185_A`/`GLY184_A`) with OpenMM `STABLE_BINDER` (`100%` persistence, mean `RMSD = 2.882 A`; slightly wider carboxylic tail breathing consistent with solvent-exposed acid).
- **Verdict (`CONFIRMED`)**: Advance to synthesis & human recombinant `15-PGDH` `IC50` assay (monitoring plasma protein binding & nitrile metabolic stability in microsomes).