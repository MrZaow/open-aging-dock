## Primary Audit: LY2584702 (`BROAD_02605`) vs. ROCK2 (`CHEMBL2973`)

### Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective dosing due to clinical hepatotoxicity risk, toxic metabolite generation, pancreatitis, and thromboembolic/coagulation DLTs)*

---

### 1. Compound Identity & Availability
- **Name:** LY2584702 (free base; clinical salt: LY2584702 tosylate; code: LYS6K2)
- **CAS Number:** `1082949-67-4` (verified via PubChem CID `25118925`; InChIKey `FYXRSVDHGLUMHB-UHFFFAOYSA-N`; ChEMBL ID `CHEMBL3545076`)
- **Physicochemistry:** MW `445.4 Da` (`C21H19F4N7`), `XLogP = 3.6`, `TPSA = 75.5 Å²`, `HBD = 1`, `HBA = 9`, `RotatableBonds = 3`, `QED = 0.4763`.
- **Commercial / Regulatory Status:** Discontinued Eli Lilly Phase 1 oncology candidate (`max_phase = 1`). **Not FDA/EMA-approved and not available OTC**; sold strictly as a research reagent by chemical suppliers (e.g., Cayman Chemical, Selleckchem, MedChemExpress).

---

### 2. Target Novelty & Computational Docking (`ROCK2`)
- **Aging Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **PubMed Novelty:** **Novel target hypothesis** — `0` PubMed records co-mention `LY2584702` with `ROCK2`, `ROCK1`, or Rho kinase (`16` total PubMed records for LY2584702).
- **In Silico Docking & Structural Novelty:** Consensus docking score `-10.738 kcal/mol` (`conf1 = -10.63`, `conf2 = -10.845 kcal/mol`) with `18` contacts (`5` polar) across ATP-site residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LEU123_A`, `GLU170_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`) and low scaffold similarity to known ROCK2 ligands (`max_tanimoto = 0.2386`). No MD refinement has been performed (`md_verdict = null`).

---

### 3. Pharmacology, Off-Target Burden & Human PK vs. Predicted Affinity
- **Known Primary Pharmacology:** LY2584702 is a potent, ATP-competitive inhibitor of p70 S6 kinase-1 (`p70S6K` / `RPS6KB1`) with a biochemical `IC50 ~ 4 nM` (`0.004 uM`) and cellular p-S6 inhibition `IC50 = 0.1–0.24 uM` in HCT116 cells. No experimental `ROCK2` `IC50` or `Ki` is established in public literature.
- **Human Oral Bioavailability (`%F`) & PK (`PMID:24440085`, `PMID:24456794`, `NCT01372085`):**
  - Absolute human oral `%F` and unbound fraction (`fu`) are not reported in published clinical abstracts.
  - Orally absorbed in humans, but displays **non-dose-proportional, saturable absorption** (likely solubility-limited) and **high inter-patient PK variability** (`PMID:24440085`), with drug accumulation on twice-daily (`BID`) dosing reaching steady state by Day 8 (`PMID:24456794`).
- **Clinical Dose, `Cmax`, and Exposure-Margin Analysis:**
  - Phase 1 Maximum Tolerated Dose (MTD): **`100 mg QD`** or **`75 mg BID`** (`PMID:24440085`; `300 mg BID` was acutely toxic).
  - Day 1 mean total plasma `Cmax` was `~426 ng/mL` (`~0.96 uM`) at `25 mg QD`, `~970 ng/mL` (`~2.18 uM`) at `50 mg QD`, and `~446 ng/mL` (`~1.00 uM`) at `100 mg QD`.
  - Even before correcting for plasma protein binding, clinical `Cmax` (`~1–2 uM`) drives potent on-target `p70S6K` inhibition (`IC50 ~ 4 nM` biochemical; `100–240 nM` cellular) alongside severe dose-limiting toxicities—leaving **zero viable therapeutic window** for putative off-target `ROCK2` engagement in aging.

---

### 4. Clinical Safety & Disqualifiers
1. **Clinical Development Terminated for Hepatotoxicity Risk (`PMID:29178617`):** In healthy dyslipidemic volunteers (`PMID:29178617`), LY2584702 caused **dose-dependent decreases in clotting Factor V activity** (marker of hepatic synthetic impairment) and **ALT elevations** when combined with atorvastatin. Authors explicitly report that *"clinical investigation of LY2584702 has been terminated because of hepatotoxicity risk."*
2. **Formation of Hepatotoxic Metabolite `4-APP` (`PMID:29178617`, `PMID:28465372`):** Hepatic/metabolic *N,N*-dealkylation of the piperidine ring generates **4-aminopyrazolo[3,4-d]pyrimidine (`4-APP`)**, which concentrates in liver tissue over serum (`PMID:28465372`), inducing hepatic triglyceride accumulation (steatosis) in rats and suspected of driving Factor V depletion and hepatotoxicity in humans (`PMID:29178617`).
3. **Severe Phase 1 DLTs & Trial Terminations (`PMID:24440085`, `PMID:24456794`):**
   - `NCT01394003` (**TERMINATED**: *"The pharmacokinetic properties of the molecule do not allow for further dose escalation or development"*): Grade 3 DLTs in `7/34` patients included **pancreatitis**, **increased lipase**, **hypophosphatemia**, vomiting, nausea, and fatigue, with **0 objective responses** (`PMID:24440085`).
   - `NCT01115803` (**TERMINATED**; Phase 1b with erlotinib/everolimus): Arm A DLTs included Grade 3 **pulmonary embolism**, **decreased clotting Factor V**, hypophosphatemia, and vomiting (`PMID:24456794`).
4. **Anti-Regenerative Liability (`PMID:28853173`):** `p70S6K` inhibition by LY2584702 impairs bone marrow stromal cell self-renewal and osteogenic differentiation, which is counterproductive for longevity/aging indications.