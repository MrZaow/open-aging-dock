<!-- task_key=red_team_audit:15pgdh_CHEMBL14262 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `15pgdh_CHEMBL14262` (`CHEMBL14262` / CID `54681367`)

### Verdict: `DOWNGRADE_RISK`
The prior `PROMISING_NOVEL` rating (`-10.531 kcal/mol`, `1.393 Å` MD RMSD, `QED 0.71`, `0` Ro5, `0` ChEMBL structural alerts) overstates translational readiness and warrants halting additional GPU MD until core mechanistic, PK, and sourcing blockers are resolved.

---

### 1. Chemical Identity & PubMed/EuropePMC Novelty
- **Structure & Identifiers:** `3-(4-Methylbenzylthio)-4-hydroxy-6-phenylpyran-2-one` (`4-hydroxy-3-[(4-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one`, SMILES `Cc1ccc(CSc2c(O)cc(-c3ccccc3)oc2=O)cc1`, InChIKey `PTTRVYOYJOLXDP-UHFFFAOYSA-N`, `C19H16O3S`, MW `324.40`).
- **Novelty for 15-PGDH:** EuropePMC returns `0` hits for `CHEMBL14262` and `0` hits for `"4-hydroxy-6-phenyl-2-pyrone" OR "4-hydroxy-6-phenylpyran-2-one"`. A broader query (`"15-PGDH" AND ("pyrone" OR "pyran-2-one" OR "coumarin")`) returns `9` hits (e.g., PMIDs `34194517`, `39273990`, `23738712`, `36473459`), none involving synthetic 3-benzylthio-4-hydroxy-2-pyrones. Target novelty against 15-PGDH is therefore genuine.
- **Legacy Literature Footprint:** In ChEMBL, `CHEMBL14262` originates from a single 1996 medicinal chemistry paper (`CHEMBL1149949`, *Bioorg Med Chem Lett* 1996, DOI `10.1016/0960-894X(96)00185-0`) reporting non-peptidic HIV-1 protease inhibitors (`CHEMBL243`, `IC50 = 4,580 nM`, `pChEMBL = 5.34`, assay `CHEMBL763239`). Similarity expansion in ChEMBL (`≥55%` Tanimoto, `26` compounds, `20` IC50 records) shows **100% exclusive annotation on HIV-1 protease** (e.g., `CHEMBL15246` `2,040 nM`, `CHEMBL278942` `5,370 nM`, `CHEMBL14931` `12,260 nM`), with zero selectivity profiling against any human protein.

---

### 2. Critical Challenge to `prior_reason`

#### A. `NAD302_A` Cofactor-Site Vulnerability (Major Structural/Kinetic Risk)
- `prior_reason` highlights binding **"onto `NAD302_A`"**, which corresponds to the **NAD+ cofactor site** in PDB `2GDZ` (human 15-PGDH complexed with NAD+).
- 15-PGDH strictly requires NAD+ to oxidize the 15-hydroxyl group of prostaglandins (e.g., PGE2). Importantly, potent validated 15-PGDH inhibitors such as **SW033291** (`Ki,app ≈ 0.1 nM`) stabilize a non-productive ternary complex **with NAD+ bound** (occupying the adjacent substrate pocket near Ser138, Tyr151, and Gln148) rather than displacing NAD+.
- If `CHEMBL14262` is cofactor-competitive at `NAD302_A`, **high intracellular NAD+ (typically hundreds of micromolar)** will severely right-shift cellular `IC50` relative to biochemical `Ki`, likely abolishing cellular target engagement. Moreover, occupying a Rossmann-fold NAD+ pocket carries substantial off-target liability across human NAD(P)+-dependent dehydrogenases/oxidoreductases, none of which have been screened.

#### B. Unproven Target Potency vs. Confirmed `4.58 µM` Off-Target
- Dismissing `4,580 nM` HIV-1 PR activity as *"only weak off-target"* is premature when 15-PGDH potency is purely computational (`-10.531 kcal/mol`). Computational docking/MD RMSD (`1.393 Å`) does not guarantee sub-micromolar biochemical potency; `CHEMBL14262` could easily be equipotent or weaker on 15-PGDH than on HIV-1 PR.

---

### 3. Oral `%F`, Unbound Plasma `Cmax` vs. `IC50`, & ADME/PK Realism
- **Lipophilic Weak Acid (`Cmax,u` Compression):** `CHEMBL14262` combines high lipophilicity (`ALogP = 4.61` in ChEMBL, `XLogP = 4.4` in PubChem, `3` aromatic rings, `PSA = 50.44 Å²`) with a **4-hydroxy-2-pyrone enol** (a vinylogous carboxylic acid, typically ionized at physiological pH 7.4). Lipophilic anionic heterocycles characteristically exhibit **very high plasma protein binding (PPB)**, driving down the unbound fraction (`fu,p`) and capping unbound plasma `Cmax` well below total plasma concentrations—a critical barrier if 15-PGDH `IC50` is high-nanomolar to micromolar and further shifted by intracellular NAD+.
- **Metabolic Soft Spots:** The C3 **4-methylbenzyl thioether** (`-S-CH2-C6H4-CH3`) presents multiple Phase I/II liabilities: CYP-mediated benzylic methyl oxidation, thioether S-oxidation (sulfoxide/sulfone formation), and UGT glucuronidation of the 4-hydroxy enol, which can limit oral exposure (`%F`) and half-life.
- **BBB Penetration:** Despite favorable neutral descriptors (`MW 324.4`, `PSA 50.44 Å²`, `HBD 1`), ionization of the 4-hydroxy-2-pyrone at pH 7.4 plus high albumin binding will generally restrict passive unbound CNS exposure (`Kp,uu`), which is acceptable or even preferable if peripheral tissue regeneration is targeted (avoiding central PGE2-driven pyrexia/neuroinflammation).

---

### 4. Safety, Off-Target, & Chronic vs. Pulse Regimen Risks
- **On-Target Primary Pharmacology (Tumor Promotion):** 15-PGDH acts as a **tumor suppressor** in colon, breast, and liver tissues by degrading PGE2. While short-term/pulsed inhibition (e.g., 1-week preclinical SW033291 regimens) aids bone marrow, liver, and epithelial regeneration without overt acute toxicity, **chronic systemic 15-PGDH inhibition elevates PGE2**, promoting colon cancer cell migration, EMT, metastasis, and progression of occult GI polyps/malignancies. **Chronic continuous dosing is unsafe**; any advancement must target a **pulsed/intermittent regimen** with GI malignancy screening.
- **Chemical-Class Off-Targets & Organ Toxicity:**
  - **DILI & Reactive Metabolites:** Thioether bioactivation + lipophilic acidic load (`XLogP 4.4`) requires hepatocyte cytotoxicity/GSH-trapping evaluation.
  - **VKOR / Coagulation & CYP2C9:** 4-Hydroxy-2-pyrones share pharmacophoric similarity with 4-hydroxycoumarins (warfarin class) and should be counter-screened against VKORC1 and CYP2C9.
  - **hERG:** Anionic ionization at pH 7.4 mitigates classical basic-amine hERG binding, though `ALogP 4.61` with 3 aromatic rings still warrants a manual/automated patch-clamp check.

---

### 5. CAS & Vendor Access
- `pubchem_cas = []` and `clinical_trials_count = 0`. Despite `"phase": "Catalog"`, no CAS registry number is recorded in PubChem and commercial stock availability could not be verified (PubChem `sids`/`xrefs` endpoints returned HTTP 429; patent cross-references exist in PubChem). Custom synthesis or direct vendor quote verification is required before wet-lab planning.

---

### Recommended Gating Actions (Before More GPU Compute)
1. **Verify vendor availability / synthesis cost** (confirm purity and tautomer identity; no CAS listed).
2. **Run biochemical 15-PGDH enzymatic `IC50` assay with NAD+ titration** (test at low vs. physiological `0.5 mM` NAD+ to determine whether binding is NAD+-competitive or ternary-complex stabilizing like SW033291).
3. **Counter-screen panel if `IC50 < 1 µM`:** human SDR/NAD+-dependent dehydrogenase selectivity panel, plasma protein binding (`fu,p`), human hepatocyte stability/DILI, VKORC1/CYP2C9, and hERG.