<!-- task_key=red_team_audit:rock2_CHEMBL5095105 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Lorundrostat (`CHEMBL5095105`) vs. ROCK2

### 1. Executive Challenge to Prior Verdict & Compute Gate
The prior verdict (`UNCERTAIN_NEEDS_DATA`) flagged three open questions: ROCK2 IC50, hERG risk, and electrolyte liability. Published clinical and nonclinical data now resolve **hERG** (low risk) and confirm **electrolyte/hemodynamic liability** (high on-target risk), leaving **ROCK2 potency completely unverified**. **Do not spend additional GPU MD compute** on this candidate: unless an inexpensive biochemical ROCK2/ROCK1 enzymatic screen demonstrates potency below the 9.0 nM CYP11B2 threshold, lorundrostat cannot be safely repurposed for chronic normotensive aging via ROCK2.

---

### 2. PubMed & ChEMBL Novelty Check
* **Novelty status:** **Unpublished / zero prior evidence** linking lorundrostat (`MLS-101`, `MT-4129`, `CHEMBL5095105`) to Rho-associated protein kinase 2 (`ROCK2`). Pre-fetched PubMed novelty returned `0` hits, and targeted web search confirmed all literature focuses strictly on aldosterone synthase (`CYP11B2`) inhibition for hypertension and CKD (e.g., PMIDs `43093363`, `43091628`, `43036369`, `43017662`, `42847230`; trials `NCT06150924`, `NCT06785454`, `NCT05968430`, `NCT05769608`, `NCT06153693`).
* **ChEMBL bioactivity:** Only 1 nM-scale record exists (`CHEMBL2722`, mitochondrial CYP11B2 `IC50 = 9.0 nM`, `pChEMBL = 8.05`). Zero kinase or ROCK2 bioactivity data exist.
* **Chemotype skepticism:** Despite a strong docking score (`-9.844 kcal/mol`) and preliminary MD stability (`2.032 Å`), lorundrostat's aryl-pyridazine-piperazine-cyclohexylacetamide scaffold was engineered for heme-adjacent CYP11B2 selectivity (vs. CYP11B1) rather than a canonical ATP-hinge-binding ROCK2 pharmacophore.

---

### 3. Oral Bioavailability, Human PK & Dose Realism
* **Physicochemical profile (PubChem `CID 126567187`):** MW `451.6 g/mol`, `XLogP = 1.5`, `6` rotatable bonds — clean oral drug-like properties.
* **Human PK (FDA-approved Lohypto 50 mg QD label & SAD/MAD studies):**
  * **Steady-state $C_{\max}$ (50 mg QD):** `375 ng/mL` (CV 40%) $\approx$ **`830 nM` total**.
  * **Plasma protein binding:** `~87%` ($f_u \approx 0.13$) $\implies$ **unbound $C_{\max,u} \approx 108\text{ nM}$**.
  * **Absorption & half-life:** $T_{\max} = 1\text{–}3\text{ h}$; effective $t_{1/2} \approx 12.4\text{ h}$ (terminal `10–12 h`); $V_d \approx 71.9\text{ L}$; steady state in 3 days (accumulation ratio `1.15–1.19`). Absolute `%F` is not disclosed in public label summaries, and a high-fat meal lowers $C_{\max}$ by `45%` and AUC by `20%`, though the FDA label permits dosing with or without food (no phytosome/liposomal delivery needed).
* **PK vs. Potency Gap:** At 50 mg QD, $C_{\max,u}$ (`~108 nM`) exceeds primary CYP11B2 `IC50` (`9.0 nM`) by `~12-fold`. Even if lorundrostat bound ROCK2 at `50–100 nM`, clinical dosing would simultaneously saturate CYP11B2.

---

### 4. Regimen & Safety Fit (hERG Resolved; On-Target Liability Severe)
* **hERG / Cardiac QTc (Resolved — Low Risk):** *In vitro* hERG `IC50 = 95.4 µM` (`6.9%` inhibition at `10 µM`; `>880×` margin over $C_{\max,u}$), and Phase 1 concentration-QTc modeling showed no clinically meaningful QTc prolongation.
* **On-Target Primary Pharmacology Liability (Severe):** In Phase 3 trials (`Launch-HTN`, `Advance-HTN`) and the Lohypto FDA label, adverse reactions occurring in `>5%` of patients (above placebo) are mechanism-driven **hyperkalemia, hyponatremia, hypotension, and impaired renal function**, necessitating routine serum electrolyte and renal monitoring.
* **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY` / Clinically Monitored Risk** — **unsuitable as an unmonitored `CHRONIC_DAILY_CANDIDATE`** for normotensive aging populations because CYP11B2 suppression at standard exposure risks symptomatic hypotension and dangerous hyperkalemia.

---

### 5. Lab & OTC Access
* **Identifiers & Availability:** `CAS 1820940-17-7` (`CHEMBL5095105`, `CID 126567187`). Readily available for lab counter-screening from **MedChemExpress** (`HY-147277`), **Selleckchem** (`E1816`), **Cayman Chemical** (`43548`), and Sigma-Aldrich.
* **Clinical Access:** Approved in the US as prescription-only **Lohypto** (`25 mg` and `50 mg` oral tablets); **not OTC** and **not a cheap generic**.

---

### 6. Final Verdict: `DOWNGRADE_RISK`
Lorundrostat should be **downgraded prior to any further GPU MD allocation**. While oral human PK ($C_{\max,u} \approx 108\text{ nM}$ at 50 mg QD) and hERG safety (`IC50 = 95.4 µM`) are favorable, it has **zero experimental ROCK2 evidence** and carries a **severe on-target CYP11B2 liability** (`IC50 = 9.0 nM` $\rightarrow$ `>5%` hyperkalemia, hyponatremia, hypotension, and renal impairment) that precludes safe chronic daily repurposing in normotensive individuals unless a cheap biochemical assay unexpectedly proves sub-nanomolar (`<9 nM`) ROCK2 selectivity.