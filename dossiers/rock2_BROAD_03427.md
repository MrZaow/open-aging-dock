# OpenAgingLab Tier 1 Primary Audit: Pibenzimol vs. ROCK2

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict**: `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit**: `REJECTED_CLINICAL_SAFETY` (Disqualified from both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)
- **Target**: Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`)
- **Candidate**: Pibenzimol / Hoechst 33258 / NSC 322921 (`BROAD_03427`, PubChem CID `2392`, CAS `23491-44-3`, ChEMBL `CHEMBL301735` / `CHEMBL1429218`)

Pibenzimol (Hoechst 33258) is a synthetic bisbenzimidazole fluorescent DNA minor-groove binder used ubiquitously as a laboratory nuclear stain. Despite a favorable in silico docking score against ROCK2 (`consensus_kcal = -10.527 kcal/mol`, 9 contacts, 2 polar interactions; MD unperformed), it is disqualified for aging/ROCK2 repurposing due to intrinsic DNA-binding cytotoxicity, genotoxicity, lack of oral bioavailability, and dose-limiting pancreatic toxicity (Grade 3 hyperglycemia) observed in Phase I/II human oncology trials.

---

## 2. Target Novelty & In Silico Binding Profile
- **PubMed Novelty (`ROCK2` / Aging)**: Zero published studies link pibenzimol or Hoechst 33258 to ROCK2 (`CHEMBL2973`, UniProt `O75116`) inhibition or geroprotective efficacy. PubMed hits pairing Hoechst 33258 with senescence or aging (e.g., `PMID:35647205`, `PMID:32186020`, `PMID:40288561`) exclusively employ the molecule as a fluorescent DNA/apoptosis imaging dye.
- **Docking Summary**: `consensus_kcal = -10.527 kcal/mol` (`conf1 = -10.609`, `conf2 = -10.446`), `max_tanimoto = 0.2857`, `QED = 0.4037`, engaging 10 listed pocket residues (`ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `LEU221_A`, `LYS121_A`, `MET169_A`, `MET172_A`). Molecular dynamics (`md_verdict`) has not been run.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Neither `CHEMBL301735` (194 bioactivities) nor `CHEMBL1429218` (55 bioactivities) has any reported binding or functional activity against ROCK2 (`CHEMBL2973`). Instead, ChEMBL documents promiscuous cellular assay interference/potency and direct cytotoxicity:
- **Cytotoxicity (`CHEMBL301735`)**: Murine P388 leukemia (`CHEMBL389`) `IC50 = 1200 nM` (`1.2 uM`); human ovarian carcinoma A2780cisR (`CHEMBL614023`) `IC50 = 9500 nM` (`9.5 uM`), A2780 (`CHEMBL614004`) `IC50 = 12000 nM` (`12.0 uM`), CH1 (`CHEMBL614455`) `IC50 = 26500 nM` (`26.5 uM`).
- **Promiscuous Screening Hits (`CHEMBL1429218`)**: microRNA 21 (`CHEMBL1615322`, Potency `207.5 nM`), Rab-9A (`CHEMBL1293294`, `631.0 nM`), NPC1 (`CHEMBL1293277`, `1258.9 nM`), NRF2 (`CHEMBL1075094`, `2310.9 nM`), Luciferin 4-monooxygenase (`CHEMBL5567`, `EC50 = 2113 nM`), and p53 (`CHEMBL4096`, `10000–12589 nM`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F) & Exposure vs. Affinity
- **Commercial / Regulatory Status**: CAS `23491-44-3` is commercially available strictly as a research reagent/fluorophore (Hoechst 33258), not as an approved or OTC drug (`first_approval: null`; ClinicalTrials.gov count: `0`; ChEMBL `oral: false`, `parenteral: false`).
- **Oral Bioavailability (%F) & Human Cmax**: No human oral bioavailability (%F) or oral Cmax data exist. Hoechst 33258 is an ionic, weakly membrane-permeable compound (`PMID:25937122`; `MW = 424.5`, `XLogP = 4`) whose cellular entry in intact cells is limited without P2Y receptor activation or prolonged exposure. All human trials used **continuous or daily 5-day intravenous (IV) infusion** (`6–28 mg/m2/day`, `PMID:1709152`, `PMID:1709154`).
- **Preclinical PK (`PMID:2410440`)**: Rapid plasma clearance after IV dosing in rabbits (24-h urinary recovery 10–20%) with extensive plasma protein binding and severe non-specific adsorption to glass/plastic/membranes, preventing reliable unbound fraction (`fu`) determination. Unbound human plasma Cmax after realistic oral dosing cannot be established and is expected to be negligible or unachievable without parenteral dosing.

---

## 5. Clinical Safety & Toxicology Disqualifiers
1. **DNA Minor Groove Binding, Cell-Cycle Arrest & Mutagenicity**: Pibenzimol binds A-T-rich double-stranded DNA minor grooves, inhibits DNA replication, causes G2/late-S arrest, and triggers apoptosis (`PMID:1709152`, `PMID:25937122`). It exhibits weak mutagenicity in *Salmonella* assays (`PMID:7539521`) and clastogenic/genotoxic risk inherent to DNA minor-groove ligands (`PMID:10751621`).
2. **Human Pancreatic Toxicity & Grade 3 Hyperglycemia**: Because of selective pancreatic tissue accumulation, Phase I/II oncology trials of IV pibenzimol hydrochloride (NSC 322921) in advanced pancreatic carcinoma demonstrated **no objective antitumor responses** (`0` responses) alongside dose-limiting **pancreatic toxicity**: self-limited hyperglycemia in the Phase I–II trial (`n = 26`, `PMID:1709152`) and **Grade 3 hyperglycemia in 11 of 23 patients (48%)** in the Southwest Oncology Group Phase II study (`PMID:1709154`).

**Conclusion**: Pibenzimol is an IV-only discontinued experimental cytotoxin and fluorescent DNA stain with proven human pancreatic toxicity (Grade 3 hyperglycemia), DNA-binding genotoxicity, and no oral PK profile. Rejected (`REJECTED_CLINICAL_SAFETY`).