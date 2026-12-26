<!-- task_key=deep_red_team:nnmt_BROAD_04483:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Review: Triflusal (`BROAD_04483`) for NNMT (`CHEMBL2346486`)

**Verdict:** `DOWNGRADE_RISK`  
**Candidate:** Triflusal (`CHEMBL1332032`, PubChem CID `9458`, CAS `322-79-2`, MW `248.15`, XLogP `2.1`, SMILES `CC(=O)Oc1cc(C(F)(F)F)ccc1C(=O)O`)  
**Target:** Nicotinamide N-methyltransferase (NNMT, `CHEMBL2346486`)  
**In Silico Prior:** Consensus `-9.5 kcal/mol`, MD `STABLE_BINDER` (Round 2)

---

## 1. Patent / Freedom-to-Operate (FTO) & PubMed Novelty
- **FTO & Patent Status:** **Clear.** Triflusal (historically marketed as *Disgren* in Europe and Latin America) is an off-patent generic antiplatelet salicylate derivative. Web and patent searches show **no composition-of-matter barrier** and **no active patent claims** validating triflusal as a direct small-molecule NNMT inhibitor (appearances alongside *NNMT* in patents are limited to broad gene-network/drug-repurposing compendia).
- **PubMed / EuropePMC Novelty:** **High.** EuropePMC query for `"triflusal"` with `"NNMT"` / `"nicotinamide N-methyltransferase"` returned only 2 indirect co-occurrence records (PMID `39408698` spatial transcriptomics; PMID `34948113` pharmacogenomics ADR review) and **zero experimental studies** testing triflusal or its metabolite as an NNMT inhibitor/modulator. Notably, ClinicalTrials.gov lists `NCT00162799` (Phase 2, completed: attenuation of insulin resistance in human obesity) and `NCT02904109` (Phase 2, completed: cognitive functions under chronic stress), reflecting metabolic/CNS exploration, though not linked to NNMT.

## 2. ChEMBL Potency, Selectivity & Close-Analog Audit (`>= 0.70` Tanimoto)
- **Target Validation Gap:** `CHEMBL2346486` (NNMT) has `593` ChEMBL bioactivity records, with **0 hits** for triflusal (`CHEMBL1332032`), its major metabolite HTB (`CHEMBL3244577`), or any structural analog at Tanimoto `>= 0.70` (ChEMBL similarity search returned only parent triflusal at 100% and HTB at 100% against its own SMILES).
- **Off-Target Activity Profile:** Among `55` ChEMBL bioactivity records for `CHEMBL1332032`, triflusal shows weak micromolar hits in HTS/panel assays:
  - `CHEMBL3622` (CYP2C19): Potency `3,981.1 nM`
  - `CHEMBL1293227` (USP2): Potency `5,011.9 nM`
  - `CHEMBL4159` (3-hydroxyacyl-CoA dehydrogenase type-2): Potency `12,589.3 nM`
  - `CHEMBL1293255` (15-PGDH): Potency `14,125.4 nM`
  - `CHEMBL1293226` (KDM4E) & `CHEMBL3577` (ALDH1A1): Potency `15,848.9 nM`
  - Inactive (`AC50 > 30,000 nM`) across monoamine transporters/receptors, `CHEMBL233` (MOR), `CHEMBL206` (ER), and `CHEMBL220` (AChE).
- **Primary-Target Counter-Screen Liability:** Triflusal is an **irreversible platelet COX-1 inhibitor** (and cAMP phosphodiesterase / NF-κB modulator). Any NNMT repurposing campaign must run a **platelet COX-1 / thromboxane B2 counter-screen** alongside NNMT enzymatic assays.

## 3. Oral Bioavailability, First-Pass Metabolism & PK/Dose Realism
- **Absorption & First-Pass Hydrolysis (Critical Prodrug Mismatch):** Oral absorption is high (`%F = 83–100%`; PMIDs `25546165`, `24105106`, `22098139`). However, triflusal undergoes **rapid, extensive first-pass deacetylation** in the intestinal wall and liver into **HTB** (`2-hydroxy-4-trifluoromethylbenzoic acid`, `CHEMBL3244577`).
  - **Parent Triflusal (900 mg oral dose):** $C_{\max} \approx 11.6\text{–}14.0\ \mu\text{g/mL}$ (~`47–56 µM` total), $T_{\max} \approx 0.88\text{ h}$, very short $t_{1/2} \approx 0.55\text{ h}$ (~33 min), and becomes undetectable past ~4 h.
  - **Active Metabolite HTB (900 mg oral dose):** $C_{\max} \approx 92.7\text{–}110.2\ \mu\text{g/mL}$, $T_{\max} \approx 4.96\text{ h}$, prolonged $t_{1/2} \approx 34.3\text{ h}$.
- **Unbound Plasma Exposure:** HTB is **>99% bound to human serum albumin (HSA)**, with an unbound fraction ($f_u$) of only **`0.27%–0.43%`** (`0.0027–0.0043`), yielding estimated unbound HTB $C_{\max}$ in the low micromolar range (~`1.2–2.3 µM` at 900 mg).
- **Docking/MD Risk:** In silico binding (`-9.5 kcal/mol`, `STABLE_BINDER`) was modeled on **parent triflusal**, which has fleeting systemic exposure. Unless HTB itself inhibits NNMT at low-to-sub-micromolar concentrations (or parent triflusal covalently acetylates NNMT during transient first-pass/peak exposure), oral efficacy is unlikely. Standard capsule/oral formulations already achieve 83–100% absorption, so phytosome/liposomal delivery does not fix esterase cleavage; **direct testing of HTB** (or non-hydrolyzable amide/bioisostere derivatives) is required.

## 4. Safety, AMES/hERG/DILI Flags & Regimen Fit
- **Genotoxicity / AMES:** Non-mutagenic in standard bacterial reverse mutation (AMES) evaluations; no classic DNA-reactive alerts.
- **hERG / QT:** No significant hERG channel blockade or QT/torsades liability reported.
- **DILI / Hepatotoxicity:** Low idiosyncratic DILI risk compared to withdrawn NSAIDs; routine liver monitoring is not generally required clinically.
- **Key Clinical Liabilities:**
  1. **Irreversible Antiplatelet / Hemorrhagic Risk:** Although bleeding incidence is lower than aspirin, irreversible platelet COX-1 inhibition persists for platelet lifespan (~7–10 days), posing GI/intracranial bleeding and perioperative risks in elderly cohorts (plus salicylate cross-hypersensitivity).
  2. **Phototoxicity / Photoallergy:** Clinically documented photosensitivity; UV irradiation ($\lambda \approx 300\text{ nm}$) drives covalent photobinding of HTB/triflusal to HSA (`Lys199`) and ubiquitin via nucleophilic attack on the `-CF3` moiety (PMIDs `31616294`, `27621705`).
- **Regimen Classification:** Conditional **`CHRONIC_DAILY_CANDIDATE`** (clinically approved for chronic daily stroke prevention at 300–900 mg/day without hERG/DILI/cytotoxicity), **NOT** suitable for indiscriminate OTC/geroprotective daily use due to irreversible COX-1 bleeding and phototoxicity; intermittent pulse dosing does not bypass irreversible platelet COX-1 recovery kinetics (~1 week).

## 5. Lab & OTC Access
- **CAS & Availability:** CAS `322-79-2` (PubChem CID `9458`). Widely available from research chemical vendors (e.g., MedChemExpress) for biochemical testing.
- **Clinical / OTC Status:** Available as a **low-cost prescription generic** (e.g., *Disgren* generics) in Europe, Latin America, and parts of Asia; **NOT available OTC** and not FDA-approved in the United States.

## 6. Go / No-Go Red-Team Recommendations
1. **Assay both parent triflusal and metabolite HTB (`CHEMBL3244577`)** in a recombinant human NNMT biochemical assay (`IC50` / $K_i$, +/- SAM/nicotinamide competition) and check for time-dependent covalent acetylation by parent triflusal.
2. **Verify selectivity** against platelet COX-1 (`TXB2` inhibition) and `CYP2C19` (`CHEMBL3622`).
3. If HTB is inactive on NNMT while parent triflusal is active, pivot to **hydrolysis-resistant analogs** (removing the labile O-acetyl ester and `-CF3` photobinding liability).