# Scientific Audit Dossier: 15pgdh_AI_DES_6a036148 (`AI_DES_6a036148`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `AI_DES_6a036148` (`PYRAZOLE-INDOLINE-CF3`) | Phase: `AI Design` (`AI-Design · agent-8df1e0`)  
**SMILES:** `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c(C(=O)O)n1`  
**PubChem / ChEMBL:** Novel (`0` ChEMBL `>=70%` hits; `CID = 0` in PubChem)  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`AI_DES_6a036148` (`PYRAZOLE-INDOLINE-CF3`) is a *de novo* AI-designed 1-methyl-4-{1-[2-(3-(trifluoromethyl)phenyl)acetyl]indolin-5-yl}-1H-pyrazole-3-carboxylic acid showing strong, pose-consistent computational binding to human 15-PGDH: ensemble Vina consensus **`-10.418 kcal/mol`** (`9PFL`: **`-10.386 kcal/mol`**, `9PFM`: **`-10.449 kcal/mol`**, inter-conformation spread only `0.063 kcal/mol`), **`16` pocket contacts with `6` polar contacts**, **`STABLE_BINDER`** in 37 °C OpenMM MD (mean RMSD **`2.017 Å`**, interaction energy **`-33.80 kcal/mol`**), `QED = 0.6819`, and `max_tanimoto = 0.2442`. Crucially, its pyrazole-3-carboxylic acid (`-COOH`) confers peripheral restriction (minimizing CNS off-target exposure), and its scaffold contains no Michael acceptors, hydrazides, quinones, or reactive electrophiles. However, because it is an unsynthesized AI design (`0` ChEMBL `>=70%` analogs, `PubChem CID = 0`, `0` experimental assays), **UNCERTAIN_NEEDS_DATA** is assigned pending synthesis and biochemical/safety testing.

---

## 2. Physicochemical & Structural Profile
Verified from candidate SMILES & OpenAgingDock metadata (`AI_DES_6a036148`):
- **Structure:** 1-methylpyrazole-3-carboxylic acid coupled at C4 to C5 of an `N-[2-(3-trifluoromethylphenyl)acetyl]indoline`.
- **Drug-likeness:** `QED = 0.6819`, `max_tanimoto = 0.2442` vs. ChEMBL 15-PGDH actives.
- **Development Status:** `AI Design` (`agent-8df1e0`), novel chemical entity (`0` ChEMBL matches `>=70%` Tanimoto; `0` PubChem CID records).
- **Structural Alert & Medicinal Chemistry Inspection:** Clean heterocyclic amide/acid scaffold free of PAINS dyes, Michael acceptors, thioesters, nitroaromatics, or reactive sulfonyl esters.
- **Peripheral Restriction (`-COO⁻`) Advantage:** The ionizable pyrazole-3-carboxylic acid (`-COOH`) is deprotonated at physiological pH (`-COO⁻`), strongly limiting passive blood-brain barrier penetration and concentrating exposure in peripheral tissues (skeletal muscle, liver, kidney) relevant to Palla et al. (*Science* 2021) 15-PGDH muscle rejuvenation.

---

## 3. Verified Literature, ChEMBL & PubChem Novelty Check
- **ChEMBL Similarity (`>= 95%` and `>= 70%`):** `0` molecules returned (`CHEMBL` live query on `Cn1cc(-c2ccc3c(c2)CCN3C(=O)Cc2cccc(C(F)(F)F)c2)c(C(=O)O)n1`), confirming genuine structural novelty outside existing ChEMBL SAR series.
- **PubChem (`SMILES -> CID` & Assay Summary):** `CID = 0` (`0` PubChem bioassays).
- **Experimental 15-PGDH, COX-1/2, hERG, CYP, and PK data:** None (`0` records; *de novo* design).
- **Potential Scaffold Risks to Counter-Screen:** Carboxylic acids linked to hydrophobic trifluoromethyl-aryl amides can occasionally inhibit `COX-1/2` (which would antagonize PGE2 accumulation) or undergo acyl-glucuronidation / UGT clearance; these must be tested experimentally.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.418 kcal/mol`** (`9PFL`: `-10.386 kcal/mol`, `9PFM`: `-10.449 kcal/mol`), beating the `-9.74 kcal/mol` pearl cutoff by `0.678 kcal/mol` with virtually identical affinity across both crystal conformations (`Δ = 0.063 kcal/mol`).
- **Contacted Residues (`16` contacts, `6` polar):** `GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET213_A, NAD301_A`. The **`6` polar contacts** (highest polar interaction count in this cohort) align with the pyrazole-carboxylate and indoline amide engaging `GLN147_A`, `GLN148_A`, `GLY184_A`, and `NAD301_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD **`2.017 Å`**, strong mean interaction energy **`-33.80 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Custom synthesis & LC-MS/NMR characterization** (>95% purity) of `PYRAZOLE-INDOLINE-CF3`.
2. **Human recombinant 15-PGDH (`HPGD`) enzymatic `IC50` assay** (NAD⁺ + PGE2 fluorometric/absorbance assay, with detergent control) + **cellular PGE2 elevation assay** (e.g., C2C12 / primary myotubes).
3. **COX-1 / COX-2 `IC50` counter-screen** (to confirm zero PGE2 synthesis inhibition), **hERG**, **CYP3A4/2C9/2D6**, and **human/mouse hepatocyte stability** (monitoring acyl-glucuronidation and amide hydrolysis).
