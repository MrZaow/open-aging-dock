<!-- task_key=deep_red_team:nlrp3_BROAD_00407:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Audit: Aprepitant (`nlrp3_BROAD_00407`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `DOWNGRADE_RISK` | **Regimen Classification:** `INTERMITTENT_PULSE_ONLY`  
**Compound:** Aprepitant (`CHEMBL1471`, PubChem CID `135413536`, CAS `170729-80-3` / `321125-94-4`, MW `534.4`, XLogP `4.2`)  
**In Silico Profile:** Consensus `-9.726 kcal/mol` (~73 nM theoretical $K_d$ at 298 K), `STABLE_BINDER`

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior Art
- **Compound FTO (Generic Clear, Formulations Restricted):** Original Merck composition-of-matter and primary oral CINV/PONV patents (*Emend*) are expired, and generic oral capsules (40 mg, 80 mg, 125 mg) are widely marketed. However, specialized parenteral/emulsion formulations (*Cinvanti*, *Aponvie*) remain patent-protected.
- **Prior Art & IP Moat Risk:** **PMID `41254086`** (*Sci Rep*, Nov 18, 2025) already reports that aprepitant alleviates acute lung injury in a rat hepatic ischemia-reperfusion model via the **NLRP3/IL-1β signaling pathway**. Additional CNS/intracerebral hemorrhage studies document inflammasome/pyroptosis suppression (NLRC4/NLRP3, caspase-1) downstream of NK1R blockade. Consequently, broad method-of-use IP for aprepitant in NLRP3-driven aging/inflammation faces severe novelty/obviousness prior-art barriers unless narrowed to specific combinations or novel delivery systems.

---

## 2. ChEMBL Potency, Selectivity & Close-Analog Liabilities (`>= 0.70` Tanimoto)
- **Zero Direct NLRP3 Evidence:** `CHEMBL1471` has **0 direct bioactivity records** against NLRP3 (`CHEMBL1741208`).
- **Primary Target Confounding (NK1R):** Aprepitant inhibits human Substance-P / NK1R (`CHEMBL249`, `CHEMBL1764942`) with **$\text{IC}_{50} = 0.09\text{–}0.10\text{ nM}$**—nearly **1,000-fold more potent** than the predicted ~73 nM NLRP3 docking affinity. Because NK1R drives Substance P $\rightarrow$ NF-$\kappa$B / PKC$\delta$ inflammasome priming, cellular/in vivo NLRP3 suppression is heavily confounded by upstream NK1R antagonism.
- **Off-Target Profile (`CHEMBL1471`, 343 records):**
  - **CYP3A4 (`CHEMBL340`):** Potent inhibition (**$\text{IC}_{50} = 20.0\text{–}46.0\text{ nM}$**).
  - **Secondary GPCRs:** Neuromedin-K receptor / NK3R (`CHEMBL4429`, $K_i = 454.1\text{ nM}$), GPR65 (`CHEMBL3714081`, $\text{IC}_{50} = 1,873.6\text{ nM}$), GPR183 (`CHEMBL3259470`, $\text{IC}_{50} = 4,512.7\text{ nM}$), GPR35 (`CHEMBL1293267`, $\text{IC}_{50} = 6,238.5\text{ nM}$).
  - **Cytotoxicity:** HepG2 (`CHEMBL395`) $\text{IC}_{50} = 14.8\ \mu\text{M}$; A549 (`CHEMBL392`) $\text{IC}_{50} = 18.3\ \mu\text{M}$; MRC5 (`CHEMBL614181`) $\text{IC}_{50} = 28.9\ \mu\text{M}$.
- **Close Analogs (`>= 70%` Tanimoto, 8 hits):** Includes stereoisomers (`CHEMBL4303169`, `CHEMBL3349013`), NK1R analogs `CHEMBL142819` (86.2%, NK1R $\text{IC}_{50} = 0.09\text{–}0.88\text{ nM}$) and `CHEMBL140745` (75.0%, NK1R $\text{IC}_{50} = 0.07\text{ nM}$), `CHEMBL1159797` (73.3%), and the IV prodrug **fosaprepitant** (`CHEMBL1199324` / `CHEMBL1201782`, 73.3% Tanimoto), which carries a ChEMBL **`DILI_severity_class = 3.0`** flag.

---

## 3. Clinical PK, Bioavailability & Dose Realism
- **Oral Bioavailability & PK:** Non-linear PK; oral `%F` is **59–73% at 40 mg** (lower at higher doses; food effect negligible on capsules); $T_{1/2} = 9\text{–}13\text{ h}$ (`CHEMBL612558`: $V_{dss} = 0.94\text{ L/kg}$, $CL = 1.0\text{ mL/min/kg}$). Hepatic clearance is predominantly via CYP3A4 (minor CYP1A2/2C19).
- **Unbound $C_{\max}$ vs. Predicted Affinity:**
  - Plasma protein binding is **$>95\%$** ($F_u = 0.05$ in `CHEMBL612558`; brain $F_u = 0.001\text{–}0.002$ in `CHEMBL613398`/`CHEMBL613617`).
  - **40 mg oral (PONV):** Total $C_{\max} \approx 0.7\ \mu\text{g/mL}$ ($\approx 1.31\ \mu\text{M}$) $\rightarrow$ **unbound $C_{\max} \le 65\text{ nM}$**.
  - **125 mg Day 1 / 80 mg Days 2–3 (CINV):** Total $C_{\max} \approx 1.4\text{–}1.6\ \mu\text{g/mL}$ ($\approx 2.62\text{–}2.99\ \mu\text{M}$) $\rightarrow$ **unbound $C_{\max} \le 131\text{–}150\text{ nM}$**.
  - *Assessment:* Unbound systemic $C_{\max}$ (~65–150 nM) only marginally brackets the ~73 nM predicted $K_d$ at high oncology doses while **brain unbound levels remain sub-nanomolar** and **CYP3A4 ($\text{IC}_{50} = 20\text{–}46\text{ nM}$) is strongly engaged**. No phytosome/sublingual formulation is needed for systemic absorption (`%F` is already 59–73%), but CNS-targeted NLRP3 modulation would be limited by low brain $F_u$.

---

## 4. Safety, Toxicity & Regimen Fit
- **hERG / QT (`CHEMBL240`):** $\text{AC}_{50} = 30,000\text{ nM}$ ($30\ \mu\text{M}$, $>200\times$ above unbound $C_{\max}$). No FDA QTc warning or proarrhythmic signal.
- **AMES / Genotoxicity:** Non-mutagenic and non-clastogenic in standard genetic toxicology batteries (Ames negative).
- **DILI (`CHEMBL1697861`):** Parent aprepitant shows `0.0` severity across ChEMBL hepatotoxicity endpoints and low clinical idiosyncratic DILI incidence (occasional transient transaminase elevations); note fosaprepitant (`CHEMBL1199324`) carries `DILI_severity_class = 3.0`.
- **Chronic vs. Pulse Feasibility (`INTERMITTENT_PULSE_ONLY`):** **Rejected for chronic daily geroprotection.** Aprepitant is a dose-dependent **moderate CYP3A4 inhibitor and inducer** plus **CYP2C9 inducer**, producing non-linear accumulation/clearance shifts and clinically major DDIs (corticosteroids, warfarin, DOACs, statins, hormonal agents, immunosuppressants) unacceptable for daily polypharmacy in older adults. Clinical trials (`NCT00956215`, `NCT03219710`, `NCT01275664`, `NCT03683225`, `NCT06462287`) mostly reflect acute antiemetic or exploratory Phase 2 regimens.
- **Lab & Commercial Access:** **Rx-only** globally (not OTC). Generic oral packs cost ~$30–$60+ USD with discount coupons ($40–$180+ retail cash); analytical/research standards (Sigma-Aldrich, Cayman) run ~$110/5 mg to ~$227/25 mg.

---

## 5. Required Counter-Screens Before Advancement
1. **Direct Cell-Free Target Engagement:** Recombinant NLRP3 NACHT ATPase inhibition and SPR/DSF thermal-shift assay to prove direct binding independent of NK1R.
2. **NK1R Counter-Screen & Knockout Control:** LPS + nigericin NLRP3 inflammasome assay (IL-1$\beta$/caspase-1) in NK1R-deficient or Substance-P-free THP-1/BMDM cells vs. non-NK1R NLRP3 control (e.g., MCC950).
3. **Pulse-Dosing PK/DDI Margin:** Validate whether short intermittent pulse regimens avoid CYP3A4/CYP2C9 auto-induction and DDI thresholds.