# Tier 1 Primary Audit: Zopolrestat (`BROAD_04790`) vs. NLRP3 (`CHEMBL1741208`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent pulse anti-aging repurposing)
- **Identity & Commercial Status:** Zopolrestat (`CHEMBL10372`, `PubChem CID:1613`, `CAS 110703-94-1`, MW `419.4` Da, `XLogP = 3.5`, `QED = 0.5453`). Discontinued Phase 2 investigational aldose reductase inhibitor; **not approved** in any jurisdiction and **not OTC-available** (commercialized solely as a research reagent).

## 1. Computational Binding & PubMed Novelty
- **In Silico Screen:** Consensus docking score of `-9.72 kcal/mol` (`conf1 = -9.719`, `conf2 = -9.721`; estimated $K_d \approx 75\text{ nM}$ at 298 K) with `15` contacts (`3` polar) across NACHT-pocket residues (`ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `GLY229_A`, `ILE411_A`, `LEU413_A`, `MET408_A`, `MET661_A`, `PHE575_A`), low structural similarity to known NLRP3 ligands (`max_tanimoto = 0.2717`), and MD stability (`STABLE_BINDER`, mean RMSD `2.941 A`, interaction energy `-30.61 kcal/mol`).
- **Literature Novelty:** EuropePMC Title/Abstract search for `zopolrestat AND (NLRP3 OR inflammasome)` yielded **0 hits** (with 13 indirect full-text review mentions linking polyol-pathway/aldose reductase flux to NF-kB and NLRP3 priming, e.g., `PMID:40016825`, `PMID:37800614`). Direct NLRP3 target engagement by zopolrestat is novel and unvalidated experimentally.

## 2. ChEMBL Pharmacology & Off-Target Liability
Zopolrestat (`CHEMBL10372`, ChEMBL `max_phase = 2.0`) exhibits sub-nanomolar to low-nanomolar potency on non-NLRP3 targets that strongly confound any putative inflammasome selectivity:
- **AKR1B1 / Aldose reductase (`CHEMBL1900`):** `IC50 = 3.1–36.4 nM` (`PMID:8234324`), its primary clinical target.
- **Lactoylglutathione lyase / Human Glyoxalase I (`CHEMBL2424`):** `Ki = 1.2 nM` (`PMID:23857942`). Potent inhibition of glyoxalase I impairs methylglyoxal detoxification and accelerates advanced glycation end-product (AGE) accumulation—directly counterproductive for aging biology.
- **Other AKR family off-targets:** `AKR1B7` (`CHEMBL3421523`, `IC50 = 49.0 nM`), `AKR1B10` (`CHEMBL5983`, `IC50 = 620–2360 nM`), and `AKR1A1` / aldehyde reductase (`CHEMBL2246`, `IC50 = 2.7–38.6 uM`, `PMID:18495158`).

## 3. Human Oral Pharmacokinetics vs. Predicted Affinity
- **Absorption & Exposure (`PMID:7929871`, `PMID:11847537`):** Orally absorbed in humans (`50–1200 mg/day` tested; food has no significant effect on absorption extent), with `t1/2 ~ 30.3 h` and `34–45%` excreted unchanged in urine (`PMID:7929871`). At steady state, `800 mg/day` and `1200 mg/day` produce total plasma `Cmax = 196 ug/mL` (`~467 uM`) and `281 ug/mL` (`~670 uM`), respectively.
- **Unbound Exposure Margin:** Zopolrestat is ~`99.7%` plasma-protein bound (`fu ~ 0.003`), yielding estimated unbound `Cmax,u ~ 1.4–2.0 uM` (`1400–2000 nM`) at `800–1200 mg/day`. While unbound `Cmax` exceeds the predicted `~75 nM` NLRP3 affinity, those high clinical doses simultaneously saturate `AKR1B1` (`IC50 = 3.1 nM`) and `Glyoxalase I` (`Ki = 1.2 nM`) by >300- to 1000-fold.

## 4. Clinical Safety & Discontinuation Assessment
- **Hepatotoxicity / Development Termination:** Like other first-generation carboxylic-acid ARIs, zopolrestat (`clinical_trials_count = 0` active/registered in ClinicalTrials.gov) was **discontinued** in clinical development due to **hepatotoxicity / dose-dependent liver transaminase (ALT/AST) elevations**, linked mechanistically to poor AKR selectivity and cross-inhibition of detoxifying aldehyde reductase (`AKR1A1`, `PMID:18495158`).
- **Hematologic Cytotoxicity:** Zopolrestat triggers Ca2+-mediated suicidal death (eryptosis) of human erythrocytes (`PMID:26512879`).
- **Conclusion:** Despite computational NLRP3 docking stability, confirmed clinical hepatotoxicity leading to trial termination, eryptosis (`PMID:26512879`), and `1.2 nM` Glyoxalase I inhibition (`PMID:23857942`) mandate **`REJECTED_CLINICAL_SAFETY`**.