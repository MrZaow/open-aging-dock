# Tier 1 Primary Audit: SR-2640 (`BROAD_04102`) for Monoamine Oxidase B (`CHEMBL2039`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`CHRONIC_DAILY_CANDIDATE`** *(provisional — contingent on wet-lab MAO-B IC50/Ki confirmation, CNS/BBB exposure profiling, and acyl-glucuronide DILI clearance; not `REJECTED_CLINICAL_SAFETY` given 6-week human tolerability and clean hERG/HepG2 screens, and not `INTERMITTENT_PULSE_ONLY` as MAO-B inhibition for aging/neurodegeneration requires sustained target coverage).*
- **Identity & Availability:** **SR-2640** (QMPB; 2-[3-(2-quinolylmethoxy)phenylamino]benzoic acid), **PubChem CID:128355**, **CHEMBL18132** (HCl salt **CHEMBL5483041**), **CAS `105350-26-3`** (free acid; HCl salt `146662-42-2`). Discontinued legacy Phase 2 clinical candidate (Leo Pharmaceutical); **not FDA-approved and not available OTC**. Commercially supplied strictly as a research-use-only tool compound (e.g., Cayman Chemical, Tocris-1804, Sigma-Aldrich Lopac-S-7690).

---

## 2. Target & Structural Rationale (MAO-B)
- **Target:** Human Monoamine oxidase B (MAO-B), **`CHEMBL2039`** (**UniProt `P27338`**).
- **Computational Binding Evidence:**
  - Consensus docking score: **-12.014 kcal/mol** (`conf1_kcal`: -11.819, `conf2_kcal`: -12.209).
  - Structural novelty: `max_tanimoto` = **0.3143** vs. known MAO-B ligands; QED = **0.4846** (MW 370.4 Da, XLogP 5.3, 6 rotatable bonds).
  - Binding pocket interactions: 11 contacts (3 polar) spanning canonical MAO-B substrate/entrance cavity residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE343_A`, `PRO102_A`, `TYR326_A`, `TYR398_A`), engaging the gating residue `ILE199` and aromatic cage (`TYR326`/`TYR398`).
  - Molecular dynamics: **`STABLE_BINDER`** (`md_rmsd_mean_A` = **1.104 A**, `md_interaction_kcal` = **-47.8 kcal/mol**).

---

## 3. Literature Novelty (PubMed / EuropePMC)
- Across **46 EuropePMC records** matching `"SR 2640" OR "SR-2640" OR "SR2640" OR "105350-26-3"`, prior literature is focused exclusively on cysteinyl leukotriene (`LTD4`/`LTE4`) receptor antagonism in smooth muscle, neutrophils, asthma, and ulcerative colitis (`PMID:2854067`, `PMID:2158223`, `PMID:2160189`, `PMID:1677467`, `PMID:1928658`, `PMID:2161166`).
- **Zero experimental or mechanistic publications** link SR-2640 to **MAO-B (`P27338`)**, monoamine oxidase inhibition, aging, Parkinson's disease, or neurodegeneration (the 6 raw keyword co-occurrences in EuropePMC were general GPCR pharmacology guides or unrelated screening compendia). **Target-disease repurposing novelty is high.**

---

## 4. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL18132`)
- **Primary Known Pharmacology:** Potent, competitive **Cysteinyl leukotriene receptor 1 (`CysLT1`)** antagonist (`CHEMBL1798`, `CHEMBL5645` **IC50 = 23.0 nM**; PubChem `AID:54898`, `AID:54906`, `AID:101444` at 0.023 uM; guinea pig `CHEMBL369` **pKB = 8.7**, **IC50 = 3.0 nM**).
- **MAO-B Gap:** **No experimental MAO-B (`CHEMBL2039`) or MAO-A `IC50`/`Ki` data** exist in ChEMBL (97 activity records) or PubChem (978 bioassays).
- **Known Off-Targets & Polypharmacology:**
  - **Eicosanoid enzymes:** Cyclooxygenase (`CHEMBL2095157`, **IC50 = 2000 nM** / 2 uM); 5-lipoxygenase (`CHEMBL312`, **IC50 = 10000 nM** / 10 uM).
  - **Cytochrome P450 inhibition (DDI risk):** **CYP1A2** (`CHEMBL3356`, **AC50 = 1000 nM**; active in `AID:410`), **CYP3A4** (`CHEMBL340`, **AC50 = 1584.9 nM**), **CYP2C19** (`CHEMBL3622`, **AC50 = 5011.9 nM**), **CYP2C9** (`CHEMBL3397`, **AC50 = 7943.3 nM**), and **CYP2D6** (`CHEMBL289`, **AC50 = 7943.3 nM**).
  - **Weak micromolar qHTS hits:** Microtubule-associated protein tau (`CHEMBL1293224`, potency 8.9–20.0 uM), D1A dopamine receptor (`CHEMBL2056`, 12.6 uM), ALDH1A1 (`CHEMBL3577`, 25.1 uM), HIF-1alpha (`CHEMBL4261`, 31.6 uM).
  - **Aging-adjacent screen signal:** Active in PubChem `AID:1645843` (rescuing cell viability in mitochondrial Complex I-mutant cybrid cells).

---

## 5. Human PK, Bioavailability (%F) & Unbound Cmax vs. Affinity
- **Oral Absorption & Salt Dependence (`PMID:2161166`):** In cross-species PK (rat, dog, guinea pig, human), oral absorption of the **potassium salt** was rapid and ~90% in rats and ~50% in dogs, with **high oral bioavailability indicated in humans**. Conversely, the **zwitterion form** showed poor absorption (7% in dogs).
- **Metabolism & Elimination (`PMID:2161166`):** Distributed predominantly to liver, bile, and intestinal lumen. Major metabolite is the **O-ester (acyl) beta-glucuronide**; renal excretion is negligible, with **pronounced biliary excretion and enterohepatic circulation** in rat, dog, and man.
- **Clinical Dose vs. Exposure Gap:**
  - In an open ulcerative colitis trial (`PMID:1677467`), oral **250 mg t.i.d.** (750 mg/day) for 6 weeks achieved systemic `LTD4` antagonism (blocking `LTD4` inhibition of neutrophil chemotaxis), implying unbound plasma concentrations exceeded the CysLT1 `IC50` (23 nM), though serum levels were lower in colitis patients than in healthy volunteers.
  - In a double-blind crossover asthma study (`PMID:1928658`), oral SR-2640 produced only a weak rightward shift (48%) of inhaled `LTD4` bronchoconstriction.
  - **Critical Missing Data:** Exact numerical human `%F`, quantitative plasma `Cmax`, plasma protein binding (`fu`, likely high given carboxylic acid + XLogP 5.3), and CNS/BBB penetration (`Kp,uu`) are **unpublished**, and `clinical_trials_count = 0` on ClinicalTrials.gov. Without human unbound brain `Cmax` and experimental MAO-B `IC50`/`Ki`, target engagement margin cannot be calculated.

---

## 6. Clinical Safety Assessment
- **Human & In Vitro Positives:** Well tolerated across all 8 ulcerative colitis patients at **250 mg t.i.d. for 6 weeks** (`PMID:1677467`) and in 9 asthmatics (`PMID:1928658`). Clean in PubChem high-throughput safety panels: **hERG channel inactive** (`AID:588834`), non-cytotoxic in **HepG2** (`AID:1347168`), **HEK293** (`AID:504861`), **Vero** (`AID:1347167`), **LCL** (`AID:504882`), and SNCA viability counterscreen (`AID:1671193`). No FDA black-box warning (unapproved).
- **Safety Liabilities / Uncertainties:**
  1. **Acyl beta-glucuronide formation & hepatobiliary cycling** (`PMID:2161166`) with high lipophilicity (XLogP 5.3) present potential **idiosyncratic DILI** risk during chronic daily administration.
  2. **Multi-CYP inhibition** (CYP1A2/CYP3A4 at 1.0–1.6 uM) creates polypharmacy DDI risk in older populations.
  3. **No ICH chronic toxicology, genotoxicity, or carcinogenicity dossier** is publicly available.

## 7. Recommended Next Steps
1. Run recombinant human **MAO-B (`P27338`) and MAO-A biochemical `IC50`/`Ki` assays** (plus reversibility check) for SR-2640 (`CHEMBL18132`).
2. Measure **MDR1-MDCK BBB permeability / brain-to-plasma `Kp,uu`**, hepatocyte **acyl-glucuronide covalent binding / DILI risk**, and human plasma `fu` before advancing to chronic in vivo aging models.