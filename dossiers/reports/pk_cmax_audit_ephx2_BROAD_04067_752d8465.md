<!-- task_key=pk_cmax_audit:ephx2_BROAD_04067 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Sonidegib (`CHEMBL2105737`, Odomzo, `LDE225`; MW `485.51 g/mol`, `max_phase = 4.0`, `oral = True`, **`black_box_warning = 1`**, `withdrawn_flag = False`, first approved `2015`) is an FDA-approved oral Smoothened (`SMO`) antagonist (`CHEMBL5971`, `Ki = 6.0 nM`; `CHEMBL5387`, `IC50 = 5.5 nM`) indicated for locally advanced basal cell carcinoma (openFDA). Clinical dosing is **200 mg orally once daily** on an empty stomach (`>=1 h` before or `2 h` after meals). Oral absorption is very low: **less than 10% (`6–7%`)** of an oral dose is absorbed (`PMID:24817600`, openFDA), though a high-fat meal increases `AUCinf` and `Cmax` **7.4- to 7.8-fold** (openFDA).

### Plasma Cmax & Unbound Fraction vs Target Exposure
Per the FDA label (openFDA), sonidegib exhibits an extraordinarily long **population-PK `t1/2` of ~28 days** (`319 h` after single `[14C]` 800 mg fasted dose in `PMID:24817600`), accumulating **19-fold** over ~4 months to steady state. At `200 mg QD`, steady-state mean **`Cmax` is `1,030 ng/mL`** (`Cmin = 890 ng/mL`, `AUC0-24h = 22 ug*h/mL`, `Vz/F = 9,166 L`). At `MW = 485.51 g/mol`, total steady-state `Cmax` is **2.12 uM (`2,121 nM`)**. Because plasma protein binding is **>97%** (`fu < 0.03`, concentration-independent; openFDA), **steady-state unbound `Cmax` is `<63.6 nM`**. While `<63.6 nM` free drug engages `6 nM` SMO, ChEMBL and PubMed contain **zero experimental EPHX2/sEH bioactivity** (`0` PubMed hits; `-11.66 kcal/mol` docking, `STABLE_BINDER`).

### BBB Penetration & Tissue Distribution
With `MW = 485.51 Da`, `ALogP = 5.82`, and `PSA = 63.69 A^2`, sonidegib is not a P-gp, MRP2, or BCRP substrate (openFDA; inhibits BCRP in `PMID:43082733`) and produced complete/partial responses in 5/10 SHH-activated medulloblastoma patients at `800 mg/d` adults / `680 mg/m2/d` pediatric (`PMID:28605510`), confirming CNS activity despite no quantitative human CSF concentration being reported.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **52 trials** (**1** aging/liver query: `NCT02151864` Child-Pugh A/B7 cirrhosis HCC). **Hard safety disqualifiers**:
1. **FDA Boxed Warning**: Causes **embryo-fetal death and severe birth defects**; requires pregnancy testing, **>=20 months** post-dose contraception/no blood donation in females, and **>=8 months** condom use in males (openFDA).
2. **Musculoskeletal / Rhabdomyolysis Risk**: Requires baseline and periodic serum **creatine kinase (CK)** and creatinine monitoring (openFDA); severe delayed CK elevation (`11,944 U/L` with myoglobinemia) occurred after `200 mg/d` in cirrhosis (`PMID:43169892`), alongside frequent dysgeusia/alopecia/myalgia causing high long-term discontinuation (`PMID:30477683`, `PMID:41816662`).
3. **Developmental Toxicity**: Premature epiphyseal fusion / growth-plate changes (`PMID:28605510`, openFDA).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: FDA Boxed Warning for embryo-fetal lethality (`28-day` `t1/2`, `20-month` washout), severe CK/myopathy toxicity, and `<63.6 nM` unbound `Cmax` with zero EPHX2 validation disqualify chronic geroprotective use.