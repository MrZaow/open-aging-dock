<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00202 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Adapalene (`CHEMBL1265`, Differin/Epiduo; MW 412.53 g/mol, `max_phase = 4.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is a third-generation synthetic retinoid (`RARbeta Ki = 34 nM`, `RARgamma Ki = 130 nM`, `RARalpha Ki = 1,100 nM` in ChEMBL) approved **strictly for topical cutaneous use** as 0.1% OTC or 0.3% prescription gel once daily (openFDA). There is no approved human oral formulation or oral `%F` data; systemic exposure relies entirely on negligible percutaneous absorption.

### Plasma Cmax & Unbound Fraction vs Target Exposure
Maximal-usage topical PK studies in the FDA labels (openFDA) confirm minimal systemic exposure:
- **0.1% gel** (2 g/day over 1,000 cm^2 for 30 days, `n = 10`): only 2/10 subjects exceeded `LOQ = 0.1 ng/mL`, with highest **`Cmax = 0.21 ng/mL`** (`0.51 nM` total) and `AUC0-24h = 1.99 ng*h/mL`.
- **0.3% gel** (mean 2.3 g/day over face/shoulders/chest/back for 4 weeks, `n = 26`): 16/26 exceeded `0.1 ng/mL`, with mean **`Cmax = 0.16 +/- 0.08 ng/mL`** (`0.39 nM` total) and maximum individual **`Cmax = 0.35 ng/mL`** (`0.85 nM` total; `AUC0-24h = 6.41 ng*h/mL`).
Similarly, long-term topical monitoring shows blood levels `<0.25 ug/L` (`<0.61 nM`; PMID:30000483). With extreme lipophilicity (`ALogP = 6.68`) and extensive plasma protein/lipoprotein binding, **unbound systemic plasma `Cmax` is sub-picomolar to low-picomolar (`<< 0.1 nM`)** — **>1,000–10,000-fold below** micromolar off-target NLRP3 modulation (`-10.114 kcal/mol` docking, `STABLE_BINDER`; no NLRP3 IC50 in ChEMBL).

### BBB Penetration & Tissue Distribution
Adapalene's systemic plasma exposure (`<=0.85 nM` total, biliary excretion) cannot achieve pharmacologically relevant concentrations in brain or visceral tissues; virtual screening studies similarly flag adapalene's PK/BBB and retinoid toxicity limits for CNS repurposing (PMID:41129723). Anti-inflammatory macrophage effects observed in mice required high experimental/oral dosing (PMID:41888273).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **121 trials** (`3` returned under inflammation query, all dermatologic/acne studies such as `NCT00719121` and `NCT02735421`). Topical 0.1% adapalene carries a teratogenicity margin of safety of 70 (PMID:34898146) and markedly lower systemic ADR disproportionality than oral isotretinoin in EudraVigilance (PMID:41599725), reflecting minimal systemic absorption.

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Clinical topical adapalene produces negligible systemic plasma concentrations (`Cmax = 0.16–0.35 ng/mL`, `0.39–0.85 nM` total, picomolar unbound), precluding systemic or CNS NLRP3 inflammasome engagement.