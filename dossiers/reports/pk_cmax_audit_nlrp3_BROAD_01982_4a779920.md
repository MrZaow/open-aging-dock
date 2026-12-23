<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01982 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
GNF-7 (`CHEMBL1214141`, `InChIKey: SZNYUUZOQHNEKB-UHFFFAOYSA-N`, PubChem CID `11478363`, MW `547.54 g/mol`, `max_phase = None`, `oral = False`) is a preclinical type-II multi-targeted kinase inhibitor (`PMID:20604564` / `PMC4134510`) with **zero human clinical trials, zero FDA labels, and zero human PK**. In mice receiving a single **`20 mg/kg PO`** dose (`PMC4134510`), GNF-7 showed **oral bioavailability `F = 36%`**, **`Cmax = 3.6 uM`**, `AUC = 26,656 h*nM`, and **`t1/2 = 3.2 h`** (also dosed `15 mg/kg PO QD` in AML PDX models; `PMID:38037057` / `PMC10691066`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
No human `Cmax` or `%` PPB values exist; high `MW = 547.54 g/mol`, **`ALogP = 6.08`**, and **`Ro5 = 2` violations** predict very high plasma protein binding and poor solubility. Critically, GNF-7 has **picomolar-to-low-nanomolar cytotoxic and antiproliferative potency** in ChEMBL (`CHEMBL1214141`), while having **zero verified NLRP3 IC50** (and **`md_verdict = null`** for its `-10.974 kcal/mol` NLRP3 docking pose):
- **Leukemia/cancer cell killing**: **`KU812 IC50 = 0.08 nM`**, **`K562 = 0.44 nM`**, **`SW-620 = 1.0 nM`**, **`COLO 205 = 5.0 nM`**, **`Ba/F3 (Bcr-Abl/TrkC/FGFR3/PDGFR/FLT3-ITD) IC50 = 3.15-12.0 nM`**
- **Broad kinase inhibition**: **`Bcr-Abl T315I IC50 = 0.97 nM`**, **`BMX = 8.0 nM`**, **`GCK = 8.0 nM`**, **`RIPK1/RIPK3 = 18.9 nM`** (`PMID:32247850`), **`ACK1 = 25 nM`**, plus **`FGFR4`**, **`LRRK2`**, **`BRAF`**, **`p38/Lyn/CSK/EphA2`**, and allosteric **`GCN2` activation** inducing senolytic death (`PMID:40805174`, `PMID:34864570`).

### BBB Penetration & Tissue Distribution
With `MW = 547.54 Da`, `ALogP = 6.08`, and **`PSA = 103.35 A^2`**, GNF-7 violates CNS-MPO/Ro5 criteria and has no brain PK measurements.

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). **Critical safety flag**: `PMID:30153003` (2018) explicitly reports **"the prominent level of toxicity found with GNF-7"** in mice, necessitating medicinal-chemistry redesign (`10k`), consistent with sub-nanomolar pan-kinase/antiproliferative cytotoxicity (`0.08-25 nM`) far below any `3.6 uM` mouse oral `Cmax`.

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: GNF-7 (`CHEMBL1214141`) is a **sub-nanomolar cytotoxic pan-oncokinase inhibitor** (`0.08-25 nM` across Bcr-Abl, FLT3, RIPK1/3, ACK1, GCK, FGFR4) with documented **in vivo mouse toxicity (`PMID:30153003`)**, `Ro5 = 2` (`ALogP = 6.08`), unvalidated MD (`null`), and zero NLRP3 potency.