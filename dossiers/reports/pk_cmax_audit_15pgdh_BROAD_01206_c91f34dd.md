<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01206 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
The BroadHub entry `compound-w` (`BROAD_01206`) corresponds structurally by SMILES (`InChIKey: JOSXKPZXMVHRKU-UHFFFAOYSA-N`, PubChem `CID: 16760376`, CAS `173550-33-9`, `CHEMBL1553155`) to **3,5-bis(4-nitrophenoxy)benzoic acid** (`MW = 396.31 g/mol`, `max_phase = None`, `oral = False`). Note that name-based queries collide falsely with OTC salicylic acid wart remover ("Compound W" in openFDA) and unrelated fetal thyroid "W-compound" (`PMID:36843622`) or generic `"W-17"`/`"CW"` screening labels. Chemical-exact searches across ChEMBL, PubChem, ClinicalTrials.gov, and EuropePMC confirm **zero human dosing, zero FDA labels, zero clinical trials, and zero animal/human `%F` or PK studies**.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No human or preclinical `Cmax`, `AUC`, `t1/2`, or `%` PPB values exist for `CHEMBL1553155`. Its anionic carboxylic acid combined with high lipophilicity (`ALogP = 4.79`) and very high polar surface area (`PSA = 142.04 A^2`) predicts poor membrane permeability and high serum albumin binding. Across **68 PubChem bioassays** and ChEMBL records, `CHEMBL1553155` exhibits only weak, high-micromolar, inconclusive/promiscuous screening hits (`Menin-MLL Potency = 22.4 uM`, `KAT2A = 39.8 uM`, `VDR = 44.7 uM`), and was inactive against HDAC6 (`1.3-2.75%`) and SARS-CoV-2/3CL-Pro (`5.7%` at 20 uM). **No 15-PGDH enzymatic IC50 is verified** (`-10.172 kcal/mol` docking, `STABLE_BINDER 1.293 A`).

### BBB Penetration & Tissue Distribution
With `PSA = 142.04 A^2` (far above the ~90 A^2 CNS threshold) and an ionizable carboxylate at physiological pH (`ALogP = 4.79`), passive blood-brain barrier penetration and oral tissue exposure are expected to be negligible; no CSF or tissue distribution data exist.

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov has **0 trials** for `3,5-bis(4-nitrophenoxy)benzoic acid` (all 17 name-matched hits are unrelated `"Compound"`/`"Compound W"` formulations). **Safety flag**: The scaffold carries **two aromatic nitro (`-NO2`) groups**, a classical structural alert for nitroreductase-mediated mutagenicity (Ames liability) and hepatotoxicity, though no direct hERG or cytotoxicity assays are recorded in ChEMBL.

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Preclinical screening acid `CHEMBL1553155` lacks any human or animal PK data (`%F`/`Cmax`/`PPB` unmeasured), has `PSA = 142.04 A^2` unfavorable for oral/CNS absorption, shows only `22-45 uM` promiscuous qHTS hits with zero 15-PGDH validation, and carries a bis-nitroaromatic alert.