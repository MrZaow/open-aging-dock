<!-- task_key=red_team_audit:hsd11b1_OTCC_3080612 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: 12-Ketolithocholic acid (`hsd11b1_OTCC_3080612`) vs. 11β-HSD1

## Verdict: `DOWNGRADE_RISK` (Halt Further GPU MD Compute)

### 1. Challenge to `prior_verdict` (`UNCERTAIN_NEEDS_DATA`)
The prior hold (`UNCERTAIN_NEEDS_DATA`) understates critical **metabolic, selectivity, PK, and regulatory/access** liabilities and risks wasting further GPU MD compute on a marginal binder (`md_rmsd_mean_A = 3.261` Å, `consensus_kcal = -10.7`). While the scaffold is a secondary oxo-bile acid (`CID 3080612`, `CAS 5130-29-0`, `CHEMBL1254076`), existing literature on bile acid–HSD11B interactions and gut/hepatic disposition points to **downgrade** rather than extended simulation.

---

### 2. Checklist Verification

#### A. PubMed Novelty & Target Precedent
- **Direct 12-KLCA–11β-HSD1 data:** **None.** Zero PubMed/EuropePMC publications or ChEMBL bioactivities (`CHEMBL1254076`, 8 total records) test 12-ketolithocholic acid against `HSD11B1`.
- **Bile acid class precedent:** Bile acids are *not* novel modulators of 11β-HSD enzymes, and positional oxo-bile acids behave unpredictably:
  - **Chenodeoxycholic acid (CDCA)** inhibits 11β-HSD1 in liver microsomes (reported $\text{IC}_{50} \approx 2.8\text{–}4.4\ \mu\text{M}$ in human liver microsomes; broader dehydrogenase/reductase ranges $0.2\text{–}200\ \mu\text{M}$; `PMID: 10664531`, `PMID: 15164334`), while **lithocholic acid (LCA)** is weak ($\text{IC}_{50} \approx 155\ \mu\text{M}$).
  - **11β-HSD2 off-target liability:** CDCA and **deoxycholic acid (DCA)** also inhibit **11β-HSD2**, causing cortisol-driven activation of the mineralocorticoid receptor (`PMID: 12015312`).
  - **Substrate vs. inhibitor ambiguity:** The positional isomer **7-oxolithocholic acid (7-KLCA)** is a *bona fide substrate* of 11β-HSD1 (`PMID: 23415904`, `PMID: 33450045`), raising the risk that oxo-bile acids act as competitive substrates or non-selective HSD modulators rather than clean inhibitors.
- **ClinicalTrials.gov clarification:** The single returned trial (`NCT07650123`, *7-Ketolithocholic Acid in Prediabetes*, `RECRUITING`) evaluates the **7-keto** isomer, not 12-ketolithocholic acid (`0` trials for 12-KLCA).

#### B. Oral Bioavailability, Gut/First-Pass Metabolism & PK/Dose Realism
- **Gut microbial reduction to DCA:** Orally administered 12-KLCA enters the intestinal lumen where bacterial **12α-hydroxysteroid dehydrogenase (12α-HSDH)** reduces its 12-oxo group to **deoxycholic acid (DCA)**, a secondary bile acid with known membrane detergent cytotoxicity and cholestatic/tumor-promoting liability at elevated exposure.
- **First-pass hepatic extraction:** Absorbed bile acids enter the portal circulation and undergo rapid hepatic uptake, phase II conjugation (glycine/taurine), and biliary recirculation. Consequently, healthy systemic unbound plasma $C_{\max}$ of minor secondary oxo-bile acids remains very low (sub-micromolar), far below the $\sim 2.8\text{–}155\ \mu\text{M}$ range where endogenous bile acids inhibit 11β-HSD1 in microsomal assays.
- **ChEMBL promiscuity:** `CHEMBL1254076` shows weak micromolar activity across 5 unrelated HTS targets (`12,589.3 nM` ERG, `19,952.6 nM` NS1, `39,810.7 nM` GNAS, `60,119.8 nM` PIN1, `89,125.1 nM` POLI; doc `CHEMBL1201862`), consistent with lipophilic steroid/bile-acid assay promiscuity (`XLogP 4.6`, `MW 390.6`).
- **Delivery note:** Standard oral dosing will achieve gut/portal exposure rather than sustained unbound systemic target coverage; lipid/enterically targeted or conjugated derivative design would be required, yet still cannot overcome gut-flora reduction to DCA or hepatic clearance without structural modification.

#### C. Regimen & Safety Fit
- **Classification:** **`INTERMITTENT_PULSE_ONLY` / Downgrade pending counter-screen** (insufficiently selective and metabolically labile for `CHRONIC_DAILY_CANDIDATE` systemic 11β-HSD1 therapy).
- **Primary & off-target liabilities:**
  - **11β-HSD2 inhibition (via parent or DCA metabolite):** Risk of apparent mineralocorticoid excess (hypertension, hypokalemia, sodium retention; `PMID: 12015312`).
  - **Nuclear receptor pleiotropy:** 12-KLCA is biologically active on **FXR**, **PXR**, and **VDR** (`PMID: 43153901`), creating metabolic, CYP-induction (PXR), and immune off-target effects unrelated to 11β-HSD1.
  - **Cholestatic/GI toxicity:** Conversion to DCA and bile acid detergent effects (`XLogP 4.6`) carry GI irritation and hepatobiliary risk at pharmacological oral doses.
  - **BBB:** Poor passive CNS penetration due to carboxylate anion (`pKa ~ 4–5`) and active hepatic/biliary clearance, limiting central 11β-HSD1 targeting.

#### D. Lab & OTC Access
- **CAS & identifiers:** Verified `CAS 5130-29-0`, PubChem `CID 3080612`, `CHEMBL1254076`.
- **OTC/Nutra status:** **Not OTC / Not a dietary supplement.** ChEMBL confirms `max_phase: None`, `oral: False`, `availability_type: -1`. Available strictly as a **RUO** analytical standard / biochemical reagent (e.g., Cayman Chemical, ApexBT), misclassified under `OTC/Nutra`.

---

### 3. Recommendation
Do **not** allocate additional GPU MD compute (`3.261` Å RMSD is already marginal). **Downgrade** `hsd11b1_OTCC_3080612`. If retained solely as an RUO tool scaffold, require wet-lab **11β-HSD1 vs. 11β-HSD2 $\text{IC}_{50}$ counter-screening**, substrate-turnover verification, and **FXR/PXR/VDR** selectivity profiling before any further computational investment.