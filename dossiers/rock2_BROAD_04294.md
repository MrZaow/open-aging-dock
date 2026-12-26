# OpenAgingLab Tier 1 Primary Audit: Tegobuvir vs. ROCK2 (`rock2_BROAD_04294`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging indications).
- **Summary:** Although tegobuvir (`CHEMBL1957287`, GS-9190) scores strongly in silico against human Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, `UniProt:O75116`; consensus `-11.409 kcal/mol`, MD `STABLE_BINDER`, `RMSD = 2.485 Å`), it is a **discontinued Phase 2** investigational HCV antiviral with **sub-micromolar hERG (`KCNH2`) inhibition (`IC50 = 794.33 nM`)**, **clinical dose-dependent QT prolongation**, a **CYP1A-dependent reactive-metabolite/glutathione-conjugate bioactivation mechanism (`PMID:22720059`)**, and a **September 2011 FDA-consulted trial dosing halt due to serious adverse events (SAEs)**.

---

## 1. Compound Identity, Regulatory Status & Availability
- **Name / Synonyms:** Tegobuvir, GS-9190, GS-333126 (`CHEMBL1957287`, PubChem `CID 23649154`)
- **CAS Numbers:** `1000787-75-6` (primary); `100078-77-1` (secondary PubChem entry)
- **Physicochemical Profile:** MW `517.4 g/mol`, `XLogP = 4.7`, `RotatableBondCount = 4`, low drug-likeness (`QED = 0.2482`).
- **Clinical Development & Commercial/OTC Availability:** Task metadata lists `Phase 3`, but ChEMBL (`max_phase = 2.0`) and ClinicalTrials.gov confirm **only Phase 2 trials** (`NCT01371578`, `NCT01225380`, `NCT00743795`, `NCT01271790`, `NCT01353248`, `NCT01435226`, `NCT01072695`, `NCT01434498`) plus sequence/SVR registries (`NCT01457768`, `NCT01457755`). Tegobuvir was **never FDA/EMA-approved**, its clinical program was discontinued, and it has **no commercial therapeutic or OTC availability** (available solely as a research-grade reagent from suppliers such as Cayman Chemical / Sigma-Aldrich).

---

## 2. Target Validation & PubMed Novelty (`ROCK2` / `UniProt:O75116`)
- **In Silico Docking & MD:** Consensus score `-11.409 kcal/mol` (`conf1 = -11.812`, `conf2 = -11.005`), `max_tanimoto = 0.1562` (structurally novel relative to known ROCK2 ligands), `14` contacts (`3` polar) engaging ATP-binding/hinge residues (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA119_A`, `LYS121_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`), and MD `STABLE_BINDER` (`RMSD = 2.485 Å`, interaction energy `-35.06 kcal/mol`).
- **PubMed Novelty:** **Novel (0 hits)**—PubMed queries for `(tegobuvir OR GS-9190) AND (ROCK2 OR Rho-associated OR aging OR senescence)` returned zero publications.
- **Experimental Pharmacology Gap:** ChEMBL (`CHEMBL1957287`) contains **zero** experimental bioactivity data for tegobuvir on `ROCK2` (`CHEMBL2973`) or any human protein kinase. Its confirmed biochemical target is viral **HCV NS5B RNA-directed RNA polymerase** (`CHEMBL4296320`, replicon `EC50 = 2.9 nM`; `CHEMBL379`, `EC50 = 0.7–5.0 nM`, genotype 1 `<16 nM` vs. non-GT1 `>100 nM` in `PMID:22543048`, `PMID:21746939`). In ChEMBL human screens, tegobuvir was inactive on `HDAC6` (`CHEMBL1865`, `-7.89%` to `24.72%` inhibition), but showed potent off-target inhibition of **`KCNH2` (hERG)**.

---

## 3. Human Pharmacokinetics & Exposure vs. Affinity
- **Clinical Oral Dosing:** Investigated orally at `40–480 mg` in early SAD/MAD studies and dosed at **`30 mg BID`** (`PMID:24501005`) or **`40 mg BID`** (`PMID:22006408`) in Phase 2 combination trials.
- **PK Parameters:** Multiple-dose terminal half-life `t1/2 ~ 10–13 h` with dose-proportional exposure (`Cmax`, `AUC`) from `40–120 mg` and predominantly biliary elimination.
- **PK Data Gap & Exposure Risk:** Exact human absolute oral bioavailability (`%F`) and unbound plasma `Cmax` (`nM`) are not reported in public Phase 1/2 abstracts. Critically, even at therapeutic antiviral exposures (where replicon `EC50` is `0.7–16 nM`), clinical dosing produced systemic exposures sufficient to trigger dose-dependent cardiac QTc effects consistent with its sub-micromolar hERG potency (`IC50 = 794.33 nM`).

---

## 4. Clinical Safety & Mechanistic Liabilities
1. **hERG Blockade & Clinical QT Prolongation (Disqualifying):** ChEMBL records direct **`KCNH2` (hERG, `CHEMBL240`) inhibition at `IC50 = 794.33 nM` (`0.79 µM`)** (`PMID:24224729`, `PMID:29681484`). In Phase 1/2 human SAD/MAD studies, tegobuvir caused **dose-dependent QT interval prolongation**, necessitating dedicated TQT evaluation and dose restriction.
2. **CYP1A Bioactivation & Covalent Glutathione Adducts:** `PMID:22720059` established that tegobuvir lacks direct cell-free enzymatic inhibition (`PMID:23305851`) and instead undergoes **CYP1A-mediated intracellular metabolic activation** to an electrophilic species that forms a **glutathione conjugate** and covalently modifies target protein—a major reactive-metabolite/idiosyncratic toxicity and GSH-depletion liability for chronic use.
3. **Clinical Trial SAEs & Hepatobiliary Signals:** In **September 2011**, Gilead (in consultation with the US FDA) halted tegobuvir dosing in four-drug combination arms due to **serious adverse events (SAEs)**. Transient **serum bilirubin elevations** were also observed across all tegobuvir-containing arms in `PMID:22006408`.

## 5. Final Recommendation
Reject tegobuvir (`rock2_BROAD_04294`) for aging/geroprotective repurposing (`REJECTED_CLINICAL_SAFETY`). Even intermittent pulsing is unjustified given sub-micromolar hERG inhibition (`IC50 = 794.33 nM`), confirmed human QT prolongation, CYP1A reactive-metabolite formation, and no experimental evidence of ROCK2 engagement.