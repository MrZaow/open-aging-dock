## Tier 1 Primary Audit: SR-2640 (`BROAD_04102`) vs ROCK2 (`CHEMBL2973`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(contingent on biochemical ROCK2 IC50/Ki and human PK validation; not `CHRONIC_DAILY_CANDIDATE` due to hepatobiliary/enterohepatic accumulation and missing long-term safety; not `REJECTED_CLINICAL_SAFETY` given clean 6-week Phase 2 human tolerability)*

---

### 1. Compound Identity & Commercial / Regulatory Status
- **Name / IDs:** SR-2640 (`BROAD_04102`, `CHEMBL18132`, PubChem CID `128355`, InChIKey `LMPZHLXYBWGGNT-UHFFFAOYSA-N`)
- **CAS Number:** `105350-26-3` (verified via PubChem & commercial catalogs)
- **IUPAC / Scaffold:** `2-[3-(quinolin-2-ylmethoxy)anilino]benzoic acid` (anthranilic acid / quinolinylmethoxy-diphenylamine scaffold; `MW = 370.4 Da`, `XLogP = 5.3`, `TPSA = 71.5 Å²`, `HBD = 2`, `HBA = 5`, `6` rotatable bonds, `1` Lipinski Ro5 violation, `QED = 0.4846`).
- **Clinical & Commercial Availability:** Discontinued historical Phase 2 investigational candidate (Leo Pharmaceutical Products, ~1988–1992; `0` registered studies on ClinicalTrials.gov). **Not an approved prescription or OTC drug**; commercially available solely as a laboratory research reagent (Sigma-Aldrich, Cayman Chemical, Selleckchem, TargetMol; labeled *"not for human or veterinary use"*).

---

### 2. Novelty & Structural Rationale Against ROCK2
- **PubMed & ChEMBL Novelty:** Zero PubMed publications (`pubmed_novelty = 0`) and zero ChEMBL bioactivity records link SR-2640 (`CHEMBL18132`) to Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`) or to aging/senescence pathways. Structural similarity to known ROCK2 ligands is low (`max_tanimoto = 0.2192`).
- **Docking & Binding Site Mapping (UniProt `O75116`):** Consensus docking yields `-10.384 kcal/mol` (`conf1 = -10.59 kcal/mol`, `conf2 = -10.178 kcal/mol`) with `10` contacts and `3` polar interactions engaging canonical ROCK2 kinase domain (`92–354`) ATP-pocket residues verified on UniProt `O75116`:
  - **ATP-binding P-loop (`98–106`):** `ARG100`, `GLY101`, `PHE103`, `VAL106`
  - **Catalytic ATP-binding lysine & β-strand:** `LYS121`, `LEU123`, `PHE136`
  - **Hinge-adjacent β-strand (`162–169`) & DFG region:** `MET169`, `LEU221` (`220–222`), `ASP232`
- **Critical Gap:** No molecular dynamics (`md_verdict: null`) and no biochemical `ROCK2` `IC50`/`Ki` assay exist to confirm whether the carboxylate/quinoline-ether scaffold truly engages the ROCK2 hinge/catalytic lysine or represents a false-positive docking score.

---

### 3. Known Pharmacology & Off-Target Profile (`CHEMBL18132`)
- **Primary Pharmacology:** Potent, competitive cysteinyl leukotriene receptor 1 (`CysLT1` / `LTD4`/`LTE4`; `CHEMBL1798`, `CHEMBL5645`) antagonist (`[3H]LTD4` binding `IC50 = 23.0 nM` in guinea-pig lung membranes; tracheal `pA2 = 8.7` / `pKB = 8.7`; functional ileum contraction `IC50 = 3.0 nM`, `PMID:2854067`).
- **Secondary Enzymes & Screening Off-Targets (`CHEMBL1201862`):**
  - Weak inhibition of cyclooxygenase (`CHEMBL2095157`, `IC50 = 2,000 nM` / `2.0 uM`) and 5-lipoxygenase (`CHEMBL312`, `IC50 = 10,000 nM` / `10 uM`).
  - Micromolar CYP450 liabilities: `CYP3A4` (`CHEMBL340`, `1,584.9 nM` / `1.58 uM`), `CYP2C19` (`CHEMBL3622`, `5,011.9 nM` / `5.01 uM`), `CYP2C9` (`CHEMBL3397`, `7,943.3–31,622.8 nM`), and `CYP2D6` (`CHEMBL289`, `7,943.3 nM`).
  - Other weak hits (`1.3–50 uM`): `PMP22` (`CHEMBL1293298`, `1,345.9 nM`), `MAPT` (`CHEMBL1293224`, `8.9–20.0 uM`), `MAPK1` (`CHEMBL4040`, `31.6 uM`). No sub-micromolar kinase off-targets are recorded.

---

### 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Formulation-Dependent Oral Absorption (`%F`):** In `PMID:2161166`, oral absorption of the **potassium salt** was `90%` in rat and `~50%` in dog, versus only `7%` for the free zwitterion in dog; in humans, *"high oral bioavailability was indicated"* for the potassium salt, though exact numeric human `%F` is unpublished.
- **First-Pass Metabolism & Enterohepatic Circulation (`PMID:2161166`):** Whole-body autoradiography in rats showed predominant localization in **liver, bile, and intestinal lumen**, with negligible renal excretion in rat, dog, and man. SR-2640 undergoes extensive hepatic conjugation to an **O-ester beta-glucuronide** with biliary excretion and **pronounced enterohepatic circulation** across rat, dog, and man.
- **Human Clinical Dosing & Unbound `Cmax` Gap:** Oral `250 mg t.i.d.` (`750 mg/day`) for 6 weeks in ulcerative colitis (`n = 8`, `PMID:1677467`) achieved systemic pharmacodynamic `CysLT1` blockade on peripheral blood neutrophils (and oral dosing in `n = 9` asthmatics shifted `LTD4` bronchoconstriction by `48%`, `95% CI: 11–137%`, `PMID:1928658`). However, **exact human `Cmax` and plasma protein binding (`fu`) are unreported**, and ulcerative colitis patients exhibited lower serum/fecal concentrations than healthy volunteers (`PMID:1677467`). Given its lipophilic anthranilic carboxylate structure (`XLogP = 5.3`), high plasma protein binding likely restricts unbound systemic `Cmax`, making exposure margin vs predicted ROCK2 affinity (`-10.384 kcal/mol`) unquantifiable without experimental `ROCK2` `IC50` and human `Cmax,u`.

---

### 5. Clinical Safety & Regimen Assessment
- **Observed Human Tolerability:** Well tolerated by all `8` patients at `250 mg t.i.d.` for 6 weeks (`PMID:1677467`) and safely administered in the double-blind placebo-controlled crossover asthma trial (`PMID:1928658`), with no clinical DILI, black-box, hERG, or cytotoxicity flags in published literature.
- **Safety Caveats Supporting `INTERMITTENT_PULSE_ONLY`:** (1) High lipophilicity (`XLogP = 5.3`), hepatobiliary retention, O-ester (acyl) beta-glucuronide formation, and enterohepatic recycling (`PMID:2161166`) create theoretical acyl-glucuronide / DILI and DDI (`CYP3A4` `1.58 uM`) risks under chronic daily dosing; (2) no safety data exist beyond 6 weeks; (3) potent `CysLT1` antagonism (`IC50 = 23 nM`) will dominate pharmacology at nanomolar concentrations.

---

### Recommended Next Steps
1. Run an in vitro biochemical `ROCK2` (`CHEMBL2973`, UniProt `O75116`) kinase `IC50`/`Ki` assay (alongside `ROCK1` selectivity) and MD simulation (`>=100 ns`) to verify hinge/P-loop binding stability.
2. Quantify hepatocyte metabolic stability / acyl-glucuronide reactivity, hERG `IC50`, and plasma protein binding (`fu`) before considering in vivo repurposing.