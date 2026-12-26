# OpenAgingLab Tier 1 Primary Audit: Zaldaride (`BROAD_04748`) vs. ROCK2 (`CHEMBL2973`)

## 1. Compound & Target Identity
- **Candidate:** Zaldaride (`BROAD_04748`, `CHEMBL1474352`, PubChem CID `65909`, aliases `CGS 9343B`, `KW-5617`)
- **CAS & Availability:** Free base CAS `109826-26-8`; maleate salt CAS `109826-27-9`. **Discontinued / unapproved** drug (`max_phase: 2.0` in ChEMBL, `oral: False`, `clinical_trials_count: 0` on ClinicalTrials.gov). Not commercially available as an approved or OTC medicine; sold solely as a research reagent (e.g., Sigma-Aldrich `C1619`, Cayman Chemical `32844`).
- **Physicochemical Profile:** MW `428.5 g/mol`, `XLogP 2.9`, 3 rotatable bonds, `QED 0.5321`.
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **In Silico Docking & MD:** Consensus score `-11.029 kcal/mol` (`conf1: -10.986`, `conf2: -11.071`), `max_tanimoto 0.1702`, 12 contacts (1 polar; `ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU123_A`), `STABLE_BINDER` (`md_rmsd_mean_A = 1.288 Å`, `md_interaction_kcal = -36.4 kcal/mol`).

## 2. PubMed Novelty & ChEMBL Pharmacology
- **Target/Aging Novelty:** **0 PubMed records** linking zaldaride/`CGS 9343B`/`KW-5617` to `ROCK2`, Rho-kinase, aging, senescence, or longevity. Novelty is strictly computational; no biochemical `ROCK2` (`IC50`/`Ki`/`Kd`) activity is recorded in ChEMBL (`CHEMBL1474352`).
- **Known Mechanism:** Selective **calmodulin (CaM) antagonist** developed for acute secretory/travelers' diarrhea (`PMID:8440431`, `PMID:10771288`), inhibiting intestinal ion transport (`IC50 ~3–4 uM` in rat colonic mucosa, `PMID:10784416`).
- **ChEMBL Off-Targets (`CHEMBL1474352`):** Primarily weak micromolar qHTS hits (`12.6–63.1 uM` across `CHEMBL2007624` PMP22, `CHEMBL364` *P. falciparum*, `CHEMBL1781865` BiP/ERSR, `CHEMBL1075138` TDP1, `CHEMBL6032` EHMT2, `CHEMBL2457` ALOX15B), `794.3 nM` (`AC50`) in an Ebola entry qHTS, and a `1.7 nM` potency flag in an unchecked hMSC cell proliferation bioassay (`CHEMBL612545`).

## 3. Human Oral Bioavailability & Plasma Exposure vs. Target Engagement
- **Gut-Restricted PK (`%F ~0.04–0.1%`):** Zaldaride was explicitly designed to act locally in the gut lumen without systemic absorption. Human pharmacokinetic data indicate absolute oral bioavailability of **~0.1% or less** (~`0.041 ± 0.062`), with `<0.01%` recovered in urine and `~87%` excreted unabsorbed in feces.
- **Clinical Doses & Systemic `Cmax`:** Tested in humans at `5–20 mg` q.i.d. for 48 hours (`PMID:8440431`), yielding negligible/undetectable systemic plasma concentrations. Even in rats at `30 mg/kg` PO, total plasma `Cmax` was ~`378 ng/mL` (~`0.88 uM` total, `AUC0-12 ~1650 ng·h/mL`), and IV/SC dosing failed to reproduce oral antidiarrheal activity (`PMID:10669047`), confirming local intestinal action.
- **Exposure Gap:** Because oral zaldaride is minimally absorbed (`%F <= 0.1%`), realistic human oral dosing cannot achieve meaningful unbound systemic `Cmax` in peripheral tissues to engage intracellular `ROCK2`.

## 4. Clinical Safety & Systemic Toxicity Liabilities
- **Short-Term Clinical Profile:** In acute 48-hour travelers' diarrhea trials (`PMID:8440431`), mild adverse events (GI discomfort, headache, dizziness) matched placebo largely due to lack of systemic absorption.
- **Systemic Cardiovascular & Ion-Channel Risk:** `CGS 9343B` directly blocks coronary arterial voltage-dependent `K+` (`Kv`) channels with **`IC50 = 0.81 uM`** (`PMID:25796172`), shifting inactivation negatively and slowing recovery, alongside high-concentration in vitro **hERG (`KCNH2`)** and CYP3A4/CYP2D6 Tox21/ToxCast flags—posing serious cardiac/vascular repolarization risk if systemic exposure were achieved.
- **Endocrine & Metabolic Toxicity:** `CGS 9343B` disrupts calmodulin stabilization of the estrogen receptor (ER), triggering ER ubiquitination/proteasomal degradation and blocking ER transcriptional activation (`PMID:16314411`, `PMID:12419798`). It also depletes glycolytic intermediates and cellular ATP, reducing viability (`PMID:8911923`), and impairs NCAM-mediated neurite outgrowth (`PMID:20702708`) and mechanotransducer currents (`PMID:10844093`).

## 5. Regimen Fit & Final Verdict
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **Conclusion:** Despite favorable in silico `ROCK2` (`O75116`) docking/MD (`-11.029 kcal/mol`, `1.288 Å`) and zero prior `ROCK2`/aging literature, zaldaride is a **discontinued, gut-restricted calmodulin antagonist** (`%F ~0.04–0.1%`) incapable of systemic `ROCK2` engagement orally, while carrying severe systemic off-target liabilities (`Kv` blockade `IC50 = 0.81 uM`, hERG flag, ER endocrine degradation, ATP depletion, and ubiquitous CaM inhibition) if formulated for systemic exposure.