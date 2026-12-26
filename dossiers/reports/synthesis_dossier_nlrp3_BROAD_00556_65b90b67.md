<!-- task_key=synthesis_dossier:nlrp3_BROAD_00556 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: AZD9668 (`BROAD_00556`) → NLRP3

## 1. Candidate Summary & Structural Readiness
- **Candidate:** AZD9668 (alvelestat), `BROAD_00556` (`nlrp3_BROAD_00556`)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3)
- **Identifiers:** CAS `848141-11-7` | PubChem CID `46861623`
- **Physicochemical Profile (PubChem):** MW `545.5 g/mol` | XLogP `2.5` | Rotatable Bonds `6`
- **SMILES:** `Cc1c(-c2ccnn2C)cc(C(=O)NCc2ccc(S(C)(=O)=O)cn2)c(=O)n1-c1cccc(C(F)(F)F)c1`
- **In Silico Docking & MD:** Consensus binding score **`-10.072 kcal/mol`**; MD verdict **`STABLE_BINDER`** with mean ligand/complex RMSD **`1.088 Å`**.

---

## 2. Commercial Sourcing (≤ 1 Week Delivery)
No custom synthesis is required. AZD9668 (`CAS 848141-11-7`) is available as an off-the-shelf catalog compound from multiple major chemical vendors with standard ≤ 1 week delivery:
- **MedChemExpress (MCE):** Cat. No. `HY-15651`
- **Selleckchem:** Cat. No. `S7218`
- **Cayman Chemical:** Cat. No. `26083`

**Procurement & QC Action:** Order 5–10 mg solid stock from MCE (`HY-15651`), Selleckchem (`S7218`), or Cayman (`26083`), verify vendor CoA (HPLC/LC-MS purity ≥ 98%) and prepare 10 mM DMSO master stocks at −20 °C / −80 °C.

---

## 3. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility
AZD9668 is an oral, reversible human neutrophil elastase (NE) inhibitor evaluated across multiple **Phase 1/2** clinical trials (`NCT01034982`, `NCT01147549`, `NCT00769119` in bronchiectasis, `NCT00949975` in COPD, `NCT02597101` in T2D; PMIDs `23391369`, `22458939`, `23433769`, `26043724`).

- **Clinical Dosing & Total Exposure:** At the standard Phase 2 oral dose of **60 mg BID**, total plasma $C_{\max}$ reaches **~1–2 µM** (~300–600 ng/mL) with $T_{\max}$ typically at **0.5–1.5 h** (up to 3–4 h). Lung/sputum penetration achieves **~0.2–1 µM**.
- **Plasma Protein Binding (PPB) & Unbound $C_{\max,u}$:** Human PPB is high (**>98%**, unbound fraction $f_u < 0.02$), yielding an estimated **unbound plasma $C_{\max,u} < 20\text{–}40\text{ nM}$** at 60 mg BID.
- **Chronic vs. Pulse Regimen Feasibility:**
  - **Chronic 60 mg BID:** Direct systemic NLRP3 target engagement *in vivo* is feasible **only if** AZD9668 achieves low-nanomolar potency on NLRP3 (**$\text{IC}_{50} \le 20\text{–}50\text{ nM}$**, approaching benchmark MCC950 cellular $\text{IC}_{50}$ ~7.5–8.1 nM).
  - **Pulse / Higher-Exposure or Local Lung Window:** If wet-lab $\text{IC}_{50}$ falls in the **100 nM – 1 µM** range, chronic systemic 60 mg BID unbound plasma levels will be sub-therapeutic for direct NLRP3 blockade, restricting potential utility to pulse high-dose exploration (subject to clinical safety margins) or local pulmonary compartments where total drug reaches 0.2–1 µM.
  - **Confounder Note:** AZD9668 has been reported to lower bronchoalveolar lavage IL-1β in preclinical lung inflammation models via NE inhibition; therefore, cell-free direct NLRP3 binding/ATPase confirmation is mandatory before attributing anti-IL-1β pharmacology to direct NLRP3 engagement.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

### A. Primary Biochemical Assay: Recombinant NLRP3 ATPase Inhibition
- **Enzyme:** Recombinant human NLRP3 NACHT-containing construct (e.g., NLRP3$\Delta$PYD or NLRP3$\Delta$LRR, 50–100 nM).
- **Assay Buffer:** 25–50 mM Tris-HCl or HEPES (pH 7.4–7.5), 100–150 mM NaCl (or KCl), 1–5 mM $\text{MgCl}_2$, 1 mM DTT (or TCEP), 0.01% Tween-20 or CHAPS, ≤ 1% final DMSO.
- **Substrate & Format:** Ultrapure ATP (10–50 µM near $K_m$; repeat at 250 µM ATP to assess competitive vs. allosteric Walker B locking like MCC950). Incubate 60–90 min at 25–30 °C and quantify ADP formation via **ADP-Glo luminescence** or inorganic phosphate via **malachite green**.
- **Dose-Response & Reference Inhibitor:** 10-point 3-fold serial dilution of AZD9668 (30 µM down to 1.5 nM, $n = 3$) benchmarked head-to-head against **MCC950 (CRID3)** positive control (expected biochemical $\text{IC}_{50}$ ~10–40 nM).
- **Assay QC:** Require **$Z'$-factor > 0.5** across plates (DMSO vehicle = 0% inhibition; saturating MCC950 1–10 µM or no-enzyme = 100% inhibition). Determine $K_i$ from $\text{IC}_{50}$ shifts across ATP concentrations.

### B. Orthogonal Cellular Validation & Mechanistic Counter-Screens
1. **Direct Cellular NLRP3 Activity:** LPS-primed + nigericin- or ATP-stimulated THP-1 macrophages (or BMDMs/HMDMs) quantifying secreted **IL-1β** (ELISA/HTRF) and caspase-1 cleavage vs. MCC950 ($\text{IC}_{50}$ ~7.5–8.1 nM).
2. **Neutrophil Elastase (NE) Confounder Control:** Because THP-1/BMDM cultures lack neutrophil-derived HNE, also run a parallel selective HNE inhibitor control (e.g., sivelestat) to confirm any IL-1β suppression is independent of protease blockade.
3. **Specificity & Viability Counter-Screens:**
   - **AIM2 / NLRC4 selectivity:** Poly(dA:dT) (AIM2) and flagellin (NLRC4) stimulation to confirm NLRP3 specificity.
   - **Cytotoxicity:** CellTiter-Glo (ATP viability) and LDH release at matching concentrations (up to 30 µM) to exclude non-specific toxicity.

### C. Go / No-Go Decision Gate
- **GO:** Recombinant NLRP3 ATPase $\text{IC}_{50} \le 100\text{ nM}$ AND cellular IL-1β $\text{IC}_{50} \le 50\text{ nM}$ (with ≥ 10-fold window over cytotoxicity and AIM2/NLRC4) → viable within clinical 60 mg BID $C_{\max,u}$ (<20–40 nM) window.
- **NO-GO / RE-TIER:** $\text{IC}_{50} > 1\text{ }\mu\text{M}$ → insufficient unbound systemic coverage at clinical doses; retain only as a structural starting point or dual NE/NLRP3 pulmonary lead.