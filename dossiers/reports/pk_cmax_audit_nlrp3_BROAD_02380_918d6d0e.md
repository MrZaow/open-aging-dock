<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02380 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
KB-SRC-4 (`CHEMBL2408776`, `InChIKey: UHIZYQVRKSWIFO-UHFFFAOYSA-N`, PubChem CID `73349077`, CAS `1380088-03-8`, MW `555.05 g/mol`, `max_phase = None`, `oral = False`) is a preclinical P-loop-targeting c-Src kinase probe (`PMID:22594480` / `PMC3423592`) with **zero human clinical trials, zero FDA labels, and zero human or animal PK (`%F`, `Cmax`, `PPB`, `t1/2` NR)**.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No in vivo `Cmax` or `%` PPB measurements exist. Its physicochemical profile (**`MW = 555.05 g/mol`**, **`ALogP = 6.69`**, **`PSA = 100.33 A^2`**, **`Ro5 = 2` violations**) predicts poor aqueous solubility, poor oral absorption, and extreme plasma protein binding. In ChEMBL (`CHEMBL2408776`), KB-SRC-4 inhibits **`c-Src` (`Ki = 44.0 nM`)**, **`Lck` (`Ki = 44.0 nM`, `Kd = 86-160 nM`)**, **`Fgr` (`Kd = 240 nM`)**, and **`Yes` (`Kd = 720 nM`)** while sparing `c-Abl` (`Ki > 125 uM`; `PMID:22594480`), with **zero verified NLRP3 IC50** (`-11.012 kcal/mol` docking, `STABLE_BINDER 1.404 A`). Crucially, ChEMBL and PubChem (`AID 760518-760520`) document **unselective cytotoxicity to normal human mammary epithelial cells (`HMEC GI50 = 4.3 uM`) equal to tumor cells (`SK-BR-3 GI50 = 4.8 uM`; therapeutic index `RatioGI50 = 0.9`)**, corroborated by `0.112-0.794 uM` antiproliferative hits in PubChem `AID 1345084`.

### BBB Penetration & Tissue Distribution
With `MW = 555.05 Da`, `ALogP = 6.69`, and `PSA = 100.33 A^2`, passive BBB penetration is negligible; no tissue or brain distribution data exist.

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). Direct cytotoxicity in non-malignant `HMEC` (`GI50 = 4.3 uM`, `TI = 0.9`), sub-uM qHTS antiproliferative hits (`0.11 uM`), and `44 nM` Lck/c-Src immunomodulatory kinase inhibition block chronic repurposing.

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Preclinical `c-Src`/`Lck` inhibitor KB-SRC-4 (`CHEMBL2408776`) is **cytotoxic to normal human HMEC (`GI50 = 4.3 uM`, `TI = 0.9`)** with `0.11 uM` qHTS antiproliferative activity, `Ro5 = 2` (`ALogP = 6.69`), zero in vivo PK, and zero NLRP3 potency.