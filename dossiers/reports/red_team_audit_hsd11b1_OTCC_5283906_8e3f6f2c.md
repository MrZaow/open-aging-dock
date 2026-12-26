<!-- task_key=red_team_audit:hsd11b1_OTCC_5283906 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: 3-Oxolithocholic Acid (`hsd11b1_OTCC_5283906`)

## 1. Executive Verdict & Challenge to Prior Assessment
**Audit Verdict:** `DOWNGRADE_RISK`  
**Prior Verdict Challenged:** `UNCERTAIN_NEEDS_DATA` (*provisional `INTERMITTENT_PULSE_ONLY`*, tagged phase `OTC/Nutra`).

While molecular docking (`-10.699 kcal/mol`) and MD (`STABLE_BINDER`, mean RMSD `2.001 Å`) show sterically plausible binding of the rigid tetracyclic bile-acid scaffold in the 11β-HSD1 (`HSD11B1`) pocket, **additional GPU MD compute is not justified**. The `prior_reason` understates both the **regulatory/PK non-viability** and the **multi-receptor polypharmacology** of 3-oxolithocholic acid (3-oxoLCA / dehydrolithocholic acid / 3-ketolithocholic acid; PubChem CID `5283906`, ChEMBL `CHEMBL410893`, CAS `1553-56-6`). Specifically:
1. **Misclassified Phase (`OTC/Nutra`)**: `CHEMBL410893` has `max_phase: None` and `0` clinical trials; it is a research-only reagent, not an OTC supplement or approved generic.
2. **Unflagged Nuclear/Immune Receptor Off-Targets**: Beyond `270 nM` TGR5 agonism, 3-oxoLCA directly engages **VDR**, **FXR**, and **RORγt**, creating high risk of systemic endocrine/immune perturbation.
3. **Unchecked HSD11B2 Selectivity & LCA Interconversion**: Steroid/keto-bile acid scaffolds require **HSD11B2** counter-screening (mineralocorticoid excess risk), and *in vivo* 3α-HSDH reduction regenerates hepatotoxic/cholestatic **lithocholic acid (LCA)**.

---

## 2. Audit Checklist Findings

### A. PubMed Novelty (Target Validation Gap)
- **Pre-fetched & live PubMed checks (`pubmed_novelty: []`, `PM_hsd11b: []`)**: **Zero** published biochemical IC50, Ki, or cellular efficacy evidence links 3-oxolithocholic acid to **HSD11B1** inhibition.
- **Literature confusion trap**: Peer-reviewed literature documents **7-oxolithocholic acid** (not 3-oxoLCA) as an endogenous 11β-HSD1 substrate/competitor. By contrast, 3-oxoLCA is physiologically interconverted in the gut and liver by **3α/3β-hydroxysteroid dehydrogenases (3α/3β-HSDHs)** and **CYP3A4** (`PMID 15708356`).

### B. Oral Bioavailability, Metabolism & Delivery Check
- **Physicochemical profile**: MW `374.6 g/mol`, `XLogP = 5.8` (>5 Lipinski threshold; poor aqueous solubility), `RotatableBondCount = 4`.
- **Enterohepatic trapping & first-pass metabolism**: Oral or gut-derived 3-oxoLCA is rapidly modified in the gut lumen and liver via microbial/hepatic 3α/3β-HSDH reduction (forming LCA, isoLCA, and isoalloLCA), CYP3A4 oxidation (`PMID 15708356`), and Phase II conjugation (taurine/glycine amidation, sulfation, glucuronidation).
- **Systemic delivery gap**: Pharmacological activity in mouse models (e.g., `~20 mg/kg p.o.` in colitis/DKD, `PMID 40761666`) acts predominantly within the **gut-liver enterohepatic axis**, not via sustained free systemic exposure to peripheral HSD11B1 (adipose, muscle, CNS). No human `%F` or formulation data exist; non-conjugated systemic delivery would likely require prodrug/conjugate masking or targeted formulation, which itself risks altering bile-acid toxicity.

### C. Clinical PK / Dose Realism vs. Predicted Affinity
- **ClinicalTrials.gov**: `0` registered trials (`clinical_trials_count: 0`).
- **Human Cmax**: **Unknown** (no human PK or unbound plasma $C_{\max}$ reported).
- Because unbound human plasma $C_{\max}$ is uncharacterized and expected to be nanomolar-to-sub-micromolar (and heavily protein-bound given `XLogP = 5.8`), any unverified micromolar HSD11B1 inhibition would be **pharmacologically outcompeted by TGR5 agonism (`EC50 = 270 nM`)** long before systemic HSD11B1 engagement occurs.

### D. Regimen & Safety Fit (`REJECTED_FOR_ADVANCEMENT` / Downgrade from `INTERMITTENT_PULSE_ONLY`)
- **Potent TGR5 (GPBAR1) Full Agonism**: ChEMBL (`CHEMBL1144009`) confirms `EC50 = 270.0 nM` with `106.0%` efficacy (also `PMID 38514730`, `PMID 40761666`). Systemic TGR5 agonism carries well-known liabilities: gallbladder over-relaxation/biliary stasis, pruritus, and GI/metabolic hormone perturbation.
- **Broad Nuclear & Immune Receptor Polypharmacology**:
  - **VDR**: Active in ChEMBL (`CHEMBL1149414`, `CHEMBL4033744`) — risk of hypercalcemia/calcium dysregulation upon systemic exposure.
  - **FXR**: Activated (`PMID 40761666`) — perturbs CYP7A1 bile-acid synthesis and lipid/cholestatic homeostasis.
  - **RORγt & Immune Effects**: Inverse agonism ($K_d \approx 1.13\ \mu\text{M}$ reported) suppresses Th17 differentiation (`PMID 43191099`) and perturbs mucosal T-cell/CD8+ immunity (`PMID 34808237`).
- **DILI / Cholestasis & HSD11B2 Risk**: *In vivo* bidirectional reduction to hydrophobic **LCA** risks intrahepatic cholestasis and mitochondrial membrane toxicity. Additionally, without **HSD11B2** selectivity data, steroid-like 3-keto acids pose a risk of apparent mineralocorticoid excess (hypertension, hypokalemia).
- **hERG / BBB**: No direct hERG IC50 in ChEMBL; high lipophilicity (`XLogP 5.8`) and acidic carboxylate (`pKa ~4–5`) limit passive unbound CNS penetration while favoring albumin binding and biliary excretion.
- **Regimen Classification**: **Not viable for `CHRONIC_DAILY_CANDIDATE`** and **downgraded from `INTERMITTENT_PULSE_ONLY`**; treat strictly as an unvalidated exploratory tool/scaffold until wet-lab selectivity and tox are resolved.

### E. Lab & OTC Access
- **CAS**: `1553-56-6` (confirmed via PubChem and vendor catalogs).
- **Commercial Vendors (Reagent-Only)**: Cayman Chemical (`Item No. 29544`, as Dehydrolithocholic Acid), Sigma-Aldrich / Avanti Polar Lipids (`SKU 700217P`), TCI, Santa Cruz Biotechnology, and MedChemExpress.
- **OTC / Generic Status**: **Not available OTC** and **not an approved pharmaceutical generic**.

---

## 3. Required Gate Before Any Further Compute
Do **not** run additional GPU MD simulations on `hsd11b1_OTCC_5283906`. Advance only if wet-lab screening resolves all of the following:
1. Human **HSD11B1 enzymatic IC50** (< 100 nM required to outpace TGR5).
2. **HSD11B2 counter-screen** (>100-fold selectivity over 11β-HSD2).
3. Off-target panel (**TGR5/GPBAR1**, **FXR**, **VDR**, **RORγt**) and hepatocyte **cholestasis/LCA conversion** profiling.