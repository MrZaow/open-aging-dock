<!-- task_key=pk_cmax_audit:ephx2_CHEMBL2107826 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: Vibegron (`CHEMBL2107826`) vs. Soluble Epoxide Hydrolase (`sEH / EPHX2`)

## 1. Compound & Target Identity
- **Candidate:** Vibegron (`CHEMBL2107826`, PubChem `CID 44472635`, `CAS 1190389-15-1`, MW `444.5 g/mol`, XLogP `1.8`, Rotatable Bonds `6`)
- **Regulatory Status:** Launched (`Gemtesa` FDA, `Obgemsa` EMA, `Beova` Japan) — selective $\beta_3$-adrenergic receptor agonist
- **Candidate Target:** Soluble epoxide hydrolase (`sEH / EPHX2`), consensus docking `-11.621 kcal/mol`, MD verdict `STABLE_EXPLICIT`

---

## 2. Human Clinical Dosing & Oral Bioavailability (`%F`)
- **Approved Oral Regimen:** **75 mg once daily** (FDA `Gemtesa` / EMA `Obgemsa`; 50 mg once daily in Japan) taken with or without food (high-fat meal has no clinically significant effect; crushed tablet in applesauce is bioequivalent).
- **Oral Bioavailability (`%F`):** Absolute oral bioavailability has **not been definitively characterized in humans** in FDA Clinical Pharmacology reviews or the EMA EPAR.
  - Human mass-balance recovery showed **59% in feces** (54% unchanged parent) and **20% in urine** (19% unchanged parent), demonstrating at least ~20% systemic absorption plus hepatic/biliary metabolism (oxidation and glucuronidation).
  - Exposure ($C_{\max}$ and AUC) increases **greater-than-dose-proportionally** from 2 mg to 600 mg, attributed in part to **saturable P-glycoprotein (P-gp) efflux** in the gut.

---

## 3. Human Plasma $C_{\max}$, Protein Binding, Half-Life & BBB Penetration
| Parameter | Verified Value (FDA / EMA / PK Literature) | Notes / Conversion (`MW = 444.5`) |
| :--- | :--- | :--- |
| **Steady-State Total $C_{\max}$ (75 mg QD)** | **150 ± 103 ng/mL** | **337.5 nM** (~0.34 µM; ± SD range: ~106–569 nM) |
| **Single-Dose Total $C_{\max}$ (est. via $R_{ac}$)** | ~88 ng/mL ($R_{ac,Cmax} = 1.7$) | ~198 nM (~0.20 µM) |
| **Plasma Protein Binding / Unbound Fraction ($f_u$)** | **~50%** bound (49.6–51.3%) | **$f_u \approx 0.50$** (concentration-independent 0.1–100 µM) |
| **Steady-State Unbound $C_{\max,u}$ (75 mg QD)** | **~75 ng/mL** | **~169 nM (0.169 µM)** (± SD range: ~53–284 nM) |
| **Median $T_{\max}$ & Time to Steady State** | 1–3 h; steady state within 7 days | Accumulation ratio $R_{ac} = 1.7$ ($C_{\max}$), $2.4$ ($AUC_{0-24h}$) |
| **Half-Life ($t_{1/2}$)** | **~31 h effective**; **59–94 h terminal** (~84 h FDA label) | Supports chronic once-daily dosing with sustained trough levels |
| **Volume of Distribution ($V_d/F$) & B:P Ratio** | **~6,304 L**; blood-to-plasma ratio **0.9** | Extensive extravascular tissue partitioning |
| **BBB / CNS Penetration** | **Low CNS penetration** | **P-gp substrate** actively effluxed at the blood-brain barrier; minimal anticholinergic/CNS AE burden |

---

## 4. Exposure vs. Target Potency & Clinical Trial Context
- **Computational Potency vs. Unbound $C_{\max,u}$:**
  - Consensus docking score of **`-11.621 kcal/mol`** (`STABLE_EXPLICIT`) corresponds to a theoretical thermodynamic $K_d \approx 3\text{ nM}$ ($\Delta G = RT \ln K_d$ at 298 K), recognizing that docking energies typically overestimate experimental potency by 1–2+ orders of magnitude (plausible true $IC_{50}/K_i$ window ~10–300 nM).
  - Steady-state unbound plasma **$C_{\max,u} \approx 169\text{ nM}$** (`0.169 µM`) at standard chronic **75 mg QD** dosing overlaps this nanomolar potency window and, combined with a **~31 h effective $t_{1/2}$** ($R_{ac,AUC} = 2.4$) and large $V_d/F$ (`6,304 L`), achieves meaningful **peripheral tissue exposure** (hepatic, renal, vascular, adipose sEH).
  - **Limitation for CNS sEH:** Because vibegron is a P-gp substrate with low BBB penetration, central/brain sEH inhibition is unlikely to be achieved at 75 mg QD.
- **ChEMBL Bioactivity & Off-Target Safety (`21` ChEMBL records):**
  - **Primary pharmacology:** Potent $\beta_3$-AR agonist (`CHEMBL246` $EC_{50} = 1.1\text{ nM}$, $pChEMBL = 8.96$; `CHEMBL3124732` $EC_{50} = 0.57\text{ nM}$, $pChEMBL = 9.24$) with >10,000× selectivity over $\beta_1$-AR (`CHEMBL213`, $IC_{50} > 20,000\text{ nM}$) and $\beta_2$-AR (`CHEMBL210`, $IC_{50} > 20,000\text{ nM}$). At `169 nM` unbound $C_{\max}$, $\beta_3$-AR is fully engaged alongside any putative sEH binding.
  - **Safety / DDI margin:** Clean against major CYPs (`CHEMBL3397` CYP2C9, `CHEMBL289` CYP2D6, `CHEMBL340` CYP3A4: all $IC_{50} > 100,000\text{ nM}$) and cardiac ion channels (`CHEMBL240` KCNH2/hERG, `CHEMBL1940` Cav1.2, `CHEMBL1980` Nav1.5: all $IC_{50} > 30,000\text{ nM}$, >175× unbound $C_{\max}$). No experimental `EPHX2` assay data exist in ChEMBL.
- **Clinical Trials & Aging Evidence:**
  - **`NCT06987383` (VENTURA, Phase 3, Wake Forest University Health Sciences):** Active aging-relevant trial evaluating 12 weeks daily vibegron on energy metabolism, cardiometabolic risk factors, and physical/cognitive function in middle-aged and older adults (45–70+ yrs) with obesity.
  - **Geriatric safety & PK trials:** `PMID: 43208931` (HOKUTO 2 prospective study confirming efficacy/safety in very elderly $\ge 80$ years), `PMID: 43107150` (Phase 4 COMPOSUR), `NCT01628042` (Phase 1 renal insufficiency PK, COMPLETED), `NCT04917315` (Phase 3, COMPLETED), `NCT05491525` (Phase 2/3 pediatric NDO PK/safety, RECRUITING), `NCT01500382` (Phase 1 PK/PD, TERMINATED), `NCT06438861` (WITHDRAWN). No dose adjustment is required in older adults ($\ge 65$ or $\ge 75$ years).

---

## 5. Verdict: `PK_REACHABLE_CHRONIC`
**Rationale:** Chronic oral **75 mg once-daily** vibegron achieves a steady-state unbound plasma **$C_{\max,u} \approx 169\text{ nM}$** (`150 ng/mL` total, $f_u \approx 0.50$) with a ~31 h effective half-life, clean cardiac/CYP safety margins, and proven geriatric tolerability (including active Phase 3 aging trial `NCT06987383`). This exposure comfortably reaches the nanomolar range required for peripheral `EPHX2` engagement predicted by `-11.621 kcal/mol` (`STABLE_EXPLICIT`), though wet-lab `EPHX2` $IC_{50}$ validation and acknowledgment of low BBB penetration (P-gp efflux) and concurrent $\beta_3$-AR agonism are warranted.