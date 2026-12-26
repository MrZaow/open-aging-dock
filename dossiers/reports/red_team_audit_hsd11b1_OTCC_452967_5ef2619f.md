<!-- task_key=red_team_audit:hsd11b1_OTCC_452967 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Steviol (`OTCC_452967`) vs. 11β-HSD1 (`hsd11b1`)

**Recommended Verdict:** `DOWNGRADE_RISK` (halt further GPU MD compute on unmodified free steviol unless enzymatic IC50 and non-first-pass delivery or glucuronide activity are established).

---

### 1. Challenge to Prior Verdict & PubMed Novelty
- **Prior Assessment (`UNCERTAIN_NEEDS_DATA`):** Cited clean EFSA safety (ADI 4 mg/kg/day), lack of experimental IC50/Ki, and near-complete first-pass glucuronidation (`PMID:18555578`).
- **Literature / ChEMBL / PubChem Verification:**
  - **No direct HSD11B1 potency data:** Steviol (`CHEMBL463996`, PubChem `CID 452967`) has **0** bioactivity records against human 11β-HSD1 or 11β-HSD2 in ChEMBL and across 241 PubChem bioassays.
  - **Negative human/clinical precursor precedent (`PMID:24589773`):** Corcuff & Brossaud (*Clin Chim Acta*, 2014) specifically evaluated **rebaudioside A** (the oral dietary precursor of steviol/steviol glucuronide) for effects on **11β-HSD1 and 11β-HSD2** cortisol/cortisone metabolism and reported **no significant effect** on either isoform.
  - **Negative high-dose human metabolic PD (`PMID:36057030` / `NCT03510624`):** In a placebo-controlled crossover trial in 30 T2DM patients given a massive **3 g oral dose of rebaudioside A**, steviol and steviol glucuronide peaked at 19.5 h, yet produced **no effect** on OGTT glucose $\text{AUC}_{0\text{–}2\text{h}}$ ($P = 0.95$), insulin, or C-peptide—arguing against meaningful systemic 11β-HSD1 inhibition in humans via oral glycoside dosing.

---

### 2. Oral Bioavailability, First-Pass Metabolism & PK/PD Realism
- **Colonic hydrolysis & rapid first-pass glucuronidation:** Oral steviol glycosides are poorly absorbed intact, hydrolyzed by colonic microbiota to free steviol, and rapidly glucuronidated in the liver to **steviol glucuronide (SVG)**.
- **Undetectable free steviol in human plasma (`PMID:18555578`):** In Wheeler et al. (2008), following single oral doses of rebaudioside A or stevioside in healthy men:
  - **Free steviol** was **below the LOQ (100 ng/mL ≈ 314 nM)** in **14/16 subjects**, and hovered just above LOD in the remaining 2/16.
  - **Steviol glucuronide (SVG)** was the dominant circulating species ($C_{\max} = 1{,}472\text{ ng/mL}$ for Reb A, $T_{\max} = 12.0\text{ h}$; $1{,}886\text{ ng/mL}$ for stevioside, $T_{\max} = 8.0\text{ h}$; $t_{1/2} \approx 14\text{ h}$; 59–62% urinary excretion over 72 h).
- **Target engagement realism:** While docking predicts `-10.683 kcal/mol` (stable MD RMSD `2.011 Å`), **unconjugated free steviol** achieves near-zero systemic unbound $C_{\max}$ after oral dosing, and **SVG** introduces a bulky hydrophilic glucuronide onto the aglycone that was not docked/simulated. Overcoming this PK bottleneck requires **non-oral / first-pass-bypass delivery** (e.g., sublingual, transdermal, or liposomal/phytosome formulation of pure steviol) or experimental confirmation that SVG itself inhibits HSD11B1.

---

### 3. Regimen, Safety & Mandatory Counter-Screens
- **Regimen Classification:** **REJECTED for oral chronic daily HSD11B1 repurposing as OTC glycoside** due to exposure failure; if pursued via bypass delivery or synthetic analog, **requires wet-lab counter-screening** before regimen assignment (`INTERMITTENT_PULSE_ONLY` vs. `CHRONIC_DAILY_CANDIDATE`).
- **Safety & Off-Target Signals:**
  - **EFSA ADI:** 4 mg/kg/day (expressed as steviol equivalents) for dietary steviol glycosides; EFSA/JECFA concluded no *in vivo* genotoxicity despite a historical *in vitro* bacterial mutagenicity flag in PubChem CCRIS (`AID 1259407`).
  - **hERG / DILI:** No clinical DILI or hERG block identified in ChEMBL/PubChem; weak *in vitro* cytotoxicity in Huh-7 (`TC50 = 474.5 µM`, `IC50 = 10 µM` across several cancer lines in ChEMBL).
  - **Renal transporter inhibition:** Steviol inhibits human renal organic anion transporters **hOAT1/hOAT3** ($IC_{50} \approx 36.5\text{ }\mu\text{M}$ for hOAT3), creating potential drug–drug interaction risk for renally cleared anionic drugs if high free systemic levels were ever achieved.
  - **Mandatory Counter-Screens if Wet-Lab Tested:**
    1. **11β-HSD2 selectivity:** Terpenoid carboxylic acids (cf. glycyrrhetinic acid) risk 11β-HSD2 inhibition, causing pseudohyperaldosteronism (hypertension, hypokalemia).
    2. **Glucocorticoid Receptor (`NR3C1` / `P04150`):** Tested in RAW264.7 reporter assay at $10\text{ }\mu\text{M}$ (`AID 379153`, `PMID:17067160`); must rule out direct GR agonism/antagonism.
    3. **Steviol glucuronide (SVG)** activity on HSD11B1 and **BBB permeability** (lipophilic free steviol `XLogP 3.8` vs. polar SVG).

---

### 4. Lab & OTC Access
- **CAS Number:** `471-80-7` (Steviol aglycone).
- **Commercial / OTC Status:** Pure steviol aglycone (`471-80-7`) is **not** sold as an OTC supplement; it is commercially available only as an analytical/research standard from **Sigma-Aldrich**, **Cayman Chemical**, and **MedChemExpress (MCE)**. Cheap OTC products contain **steviol glycosides** (stevioside/rebaudioside A), which fail to deliver free steviol systemically.