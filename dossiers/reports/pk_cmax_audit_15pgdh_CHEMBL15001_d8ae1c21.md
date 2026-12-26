<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL15001 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `15pgdh_CHEMBL15001`

## 1. Compound Identity & Regulatory Status
- **ChEMBL ID:** `CHEMBL15001` | **PubChem CID:** `54681225` | **InChIKey:** `WMSBSVNHGFBMSQ-UHFFFAOYSA-N`
- **Other Registry IDs:** `BDBM50287037`, `SCHEMBL6964536` (No CAS number in PubChem: `pubchem_cas: []`)
- **Chemical Name:** `3-(3-Methylbenzylthio)-4-hydroxy-6-phenylpyran-2-one` / `4-Hydroxy-3-[[(3-methylphenyl)methyl]thio]-6-phenyl-2H-pyran-2-one`
- **SMILES:** `Cc1cccc(CSc2c(O)cc(-c3ccccc3)oc2=O)c1`
- **Molecular Properties:** Formula `C19H16O3S`, MW `324.40 g/mol`, XLogP `4.4` (ChEMBL ALogP `4.61`), TPSA `50.44 Å²`, HBD `1`, HBA `4`, Rotatable Bonds `4`, Aromatic Rings `3`, Ro5 violations `0`, QED `0.71`.
- **Development Phase:** `Catalog` (`max_phase: null`, `dosed_ingredient: false`, `first_approval: null`). Not an FDA/EMA-approved drug, OTC product, or clinical candidate.

## 2. Human Dosing & Pharmacokinetic Parameters
A targeted search of FDA/EMA regulatory status, ChEMBL (`CHEMBL15001`), PubChem (`CID 54681225`), and PubMed confirms **zero human or in vivo pharmacokinetic data** for this molecule:

| PK Parameter | Value / Status | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | None established (preclinical catalog compound) | ChEMBL (`max_phase: null`) |
| **Oral Bioavailability (`%F`)** | Unknown / unmeasured in humans or animals | PubMed (`0` PK hits) |
| **Plasma Protein Binding (`fu`)** | Unknown / unmeasured (high lipophilicity, `XLogP 4.4`, predicts low `fu`) | PubChem / ChEMBL |
| **Total Human `Cmax`** | Unmeasured / N/A (never dosed in humans) | PubMed / ClinicalTrials (`0` hits) |
| **Unbound Human `Cmax`** | Unmeasured / N/A (effectively `0 nM` clinically) | PubMed / ClinicalTrials (`0` hits) |
| **Half-life (`t1/2`)** | Unknown / unmeasured | PubMed (`0` PK hits) |
| **BBB Penetration** | Unknown / unmeasured (TPSA `50.44 Å²`, MW `324.4`, `XLogP 4.4`) | PubChem / ChEMBL |

### Structural ADME Liabilities
Although `CHEMBL15001` satisfies Lipinski's Rule of 5 (`0` violations) with moderate polar surface area (`50.44 Å²`), the 4-hydroxy-2H-pyran-2-one (enol-lactone) scaffold with a lipophilic 3-methylbenzylthio substituent (`XLogP 4.4`) presents classic early-discovery ADME risks typical of non-peptidic pyran-2-one protease inhibitors: low aqueous solubility, high plasma protein binding, potential hydrolytic/lactonase instability of the pyranone ring, and rapid hepatic first-pass clearance (CYP/conjugation of the enolic hydroxyl).

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Experimental Bioactivity:** ChEMBL contains only **1** bioactivity record for `CHEMBL15001`: weak *in vitro* inhibition of **HIV-1 protease** (`CHEMBL243`, `IC50 = 8,540.0 nM` / `8.54 µM`, `pChEMBL = 5.07`), reported in a 1996 medicinal chemistry paper (Vara Prasad et al., *Bioorg Med Chem Lett* 1996, 6(10), 1133–1138; DOI `10.1016/0960-894X(96)00185-0`; ChEMBL document `CHEMBL1149949`).
- **15-PGDH Context:** Despite favorable in silico docking (`consensus_kcal = -10.479 kcal/mol`, `md_verdict = STABLE_BINDER`), no biochemical `IC50`/`Ki` against 15-PGDH has been measured. Even if sub-micromolar 15-PGDH potency were achieved, **no human dosing regimen or measured unbound `Cmax` exists** to support systemic target engagement.
- **ClinicalTrials.gov:** `0` trials (`clinical_trials_count: 0`, no aging or non-aging NCT records).

## 4. Verdict
**`PK_LOW_EXPOSURE`** — `CHEMBL15001` is an unapproved 1996 preclinical screening compound with zero human dosing, zero `%F`/PK data, unmeasured total and unbound `Cmax`, and zero clinical trials. Without preclinical ADME/PK profiling, formulation optimization, and IND-enabling toxicology, clinically achievable unbound exposure in humans is unverified and unavailable.