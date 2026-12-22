# Tier 1 Primary Audit: SEPIMOSTAT (`CHEMBL114586`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(conditionally, pending ROCK2 biochemical validation and intact-parent human PK; unsuitable for chronic daily systemic use given discontinued clinical development, potent nM serine-protease off-targets, and esterase lability)*
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Compound:** Sepimostat (`FUT-187`; `CHEMBL114586`; PubChem `CID:108041`; CAS `103926-64-3` [free base], `103926-82-5` [dimethanesulfonate])

---

## 1. Novelty & Structural Rationale vs. ROCK2
- **Literature Novelty:** PubMed queries show **0 publications** linking sepimostat (`FUT-187`) to `ROCK2` or Rho-associated kinase signaling. Structurally, sepimostat exhibits low scaffold similarity to known ROCK2 ligands (`max_tanimoto = 0.2143`).
- **In Silico Docking:** Consensus docking indicates strong predicted binding (`-10.145 kcal/mol`; `conf1 = -10.145 kcal/mol`, `conf2 = -10.144 kcal/mol`) with `11` total contacts (`3` polar) engaging canonical ROCK2 ATP-pocket/hinge/P-loop residues (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA119_A`, `LYS121_A`, `GLU170_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`).
- **Key Gap:** No molecular dynamics (`md_verdict: null`) or biochemical `ROCK2` `IC50`/`Ki` assay data exist to confirm whether the positively charged amidino-naphthyl ester actually inhibits ROCK2 kinase activity.

---

## 2. Known Pharmacology & Off-Target Burden
Sepimostat is a synthetic amidine-containing serine protease inhibitor derived from nafamostat (`FUT-175`; `PMID:8448813`). Verified ChEMBL and literature activities show sub-micromolar to low-micromolar polypharmacology:
- **Potent Serine Protease Inhibition (`PMID:7738778`):**
  - Coagulation factor XIIa (`CHEMBL2821`): `Ki = 21.0 nM` (`pChEMBL = 7.68`, noncompetitive)
  - Pancreatic kallikrein: `Ki = 29 nM` (`0.029 uM`)
  - Trypsin (`CHEMBL2095204`): `Ki = 97.0 nM` (`pChEMBL = 7.01`)
  - Complement `C1s`: `Ki = 180 nM` (`0.18 uM`); Plasmin: `Ki = 570 nM` (`0.57 uM`); Plasma kallikrein: `Ki = 610 nM` (`0.61 uM`); Thrombin: `Ki = 2.5 uM`; `C1r`: `Ki = 6.4 uM`; Factor Xa: `Ki = 20.4 uM`
  - Oral administration (`10–30 mg/kg` PO in rats) enhanced plasma fibrinolytic amidolytic activity without prolonging APTT/PT (`PMID:11228342`).
- **Ion Channel & CNS Receptor Off-Targets:**
  - Acid-sensing ion channels (ASICs): `IC50 = 2.4 uM` (`PMID:36403685`)
  - Native hippocampal NMDA receptors: `IC50 = 3.5 uM` at `-80 mV`, with NR2B-mediated neuroprotection (`PMID:37958669`, `PMID:31892740`)
  - Calcium-permeable AMPA receptors (CP-AMPARs): `IC50 = 30–60 uM` (`PMID:39444609`)

---

## 3. Oral Bioavailability (%F), First-Pass Metabolism & Exposure Fit
- **Physicochemical & Metabolic Liability:** MW `373.42`, XLogP `2.2`, PSA `112.59 A^2`, HBD `4`, HBA `6`, `QED = 0.2431`. Crucially, sepimostat contains an **aryl ester linkage** (`6-amidino-2-naphthyl 4-[(4,5-dihydro-1H-imidazol-2-yl)amino]benzoate`) analogous to nafamostat, making it susceptible to rapid esterase cleavage into `6-amidino-2-naphthol` (AN) and `4-[(4,5-dihydro-1H-imidazol-2-yl)amino]benzoic acid` (IABA) (`PMID:1296027`).
- **Missing Human PK Data:** Although formulated for oral dosing in Japanese Phase 2 trials for postgastrectomy reflux esophagitis/gastritis (`200–400 mg/day` PO as `50–100 mg` QID; `PMID:7755385`, `PMID:8185343`, `PMID:8978806`), **clinical development was discontinued** (`clinical_trials_count = 0` on ClinicalTrials.gov) and **human oral `%F`, plasma half-life, and unbound `Cmax` of intact sepimostat are unpublished**. Efficacy in postgastrectomy reflux esophagitis relies substantially on **local luminal GI protease inhibition** rather than high systemic exposure. A >70-fold gap between preclinical oral vs. IV acute LD50 (`>3,000–6,000 mg/kg` PO vs. `15–42 mg/kg` IV) further suggests limited systemic oral bioavailability of intact parent drug, making unbound systemic exposure relative to putative ROCK2 affinity unquantifiable and likely inadequate for chronic systemic target engagement.

---

## 4. Clinical Safety & Preclinical Toxicology
- **Clinical Phase 2 Tolerability (`PMID:8185343`, `PMID:7755385`, `PMID:8978806`):** In small open-label Japanese cohorts (`n=13–40`) dosed at `200–400 mg/day` PO for 4–8 weeks, overall safety ratings were `89%` (`8/9`) at `300 mg/day` and `71%` (`22/31`) at `400 mg/day` (`PMID:8185343`). Adverse events were primarily GI (dose-related diarrhea, mild nausea/anorexia), with no clinical black-box warning, DILI, or hERG signal reported in those short-term studies. However, no Phase 3 safety database or modern hERG/DILI package exists.
- **Preclinical Toxicology:**
  - **13-week Beagle dog oral study (`PMID:1296028`):** Doses of `15`, `50`, and `150 mg/kg/day` produced vomiting, diarrhea, salivation, hypoactivity, and sedation; **`150 mg/kg/day` caused lethality/moribund sacrifice** (1 male died day 19; 2 females sacrificed days 55 and 67).
  - **Rat peri-/postnatal oral study (`PMID:1296026`):** Increased pancreas weight at **`>= 20 mg/kg/day`** (on-target exocrine pancreatic adaptation to protease inhibition) and maternal/offspring mortality at `720 mg/kg/day`.
  - **Embryofetal toxicity:** Rabbit abortions/fetal loss at `100 mg/kg/day` (NOAEL `30 mg/kg/day`; `PMID:1369755`); rat organogenesis fetal NOAEL `800 mg/kg/day` (`PMID:1369754`). Oral antigenicity was negative (`PMID:1296027`).

---

## 5. CAS & Commercial Availability
- **CAS:** `103926-64-3` (sepimostat free base; PubChem `CID:108041`), `103926-82-5` (dimethanesulfonate salt, `FUT-187`).
- **Status:** **Not clinically approved or OTC** anywhere globally (development discontinued after Phase 2). Commercially available strictly as a specialty research reagent from chemical suppliers (e.g., Sigma-Aldrich, MedChemExpress).

## Next-Step Gate Criteria
1. Biochemical `ROCK2` (`O75116`) `IC50`/`Ki` assay (vs. `FXIIa`/`trypsin` selectivity) and MD stability check.
2. Human/hepatocyte S9 & plasma esterase stability + intact parent `%F` / unbound `Cmax` measurement before considering any in vivo repurposing.