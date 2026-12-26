<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03147 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Olaparib (`BROAD_03147`) vs. NLRP3

- **Candidate ID**: `nlrp3_BROAD_03147` (`olaparib`, Lynparza®)
- **Target**: NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`)
- **In Silico Docking / MD**: `consensus_kcal = -9.745 kcal/mol`, `STABLE_BINDER`
- **Audit Verdict**: **`PK_SAFETY_BLOCK`**

---

## 1. Human Dosing, Bioavailability (`%F`), and Systemic Exposure

Per FDA/EMA prescribing information and clinical pharmacology reviews for **Lynparza (olaparib)** tablets (MW `434.46 g/mol`, $\text{C}_{24}\text{H}_{23}\text{FN}_4\text{O}_3$):

| Parameter | Value (FDA / EMA Label & PK Data) | Notes |
| :--- | :--- | :--- |
| **Standard Oral Regimen** | **300 mg BID** (tablets, 600 mg/day) | Dose reductions: 250 mg or 200 mg BID. Capsules (400 mg BID) are non-substitutable mg-for-mg. |
| **Oral Bioavailability (`%F`)** | **Unknown** (not determined in humans) | Classified as **BCS Class IV** (low solubility, low permeability); absolute `%F` considered low/variable. High-fat meal delays $T_{\max}$ (~1.7 to 4 h) and increases AUC by ~20%. |
| **Total Peak Plasma ($C_{\max}$)** | **5.4–5.8 µg/mL** (single 300 mg)<br>**7.6–7.7 µg/mL** (steady state 300 mg BID) | Corresponds to **12.4–13.3 µM** (single dose) and **17.5–17.7 µM** (steady state). |
| **Plasma Protein Binding ($f_u$)** | **~82%** bound at 10 µg/mL ($f_u \approx 0.18$) | Concentration-dependent: ~91% at 1 µg/mL ($f_u \approx 0.09$) to ~70% at 40 µg/mL ($f_u \approx 0.30$); literature range ~82–88% ($f_u \approx 0.12\text{–}0.18$). |
| **Unbound Peak Plasma ($C_{\max,u}$)** | **~2.40 µM** (single 300 mg, $f_u=0.18$)<br>**~3.15–3.19 µM** (steady state, $f_u=0.18$) | **3,150–3,190 nM** at steady state (or ~2,100–3,190 nM across $f_u = 0.12\text{–}0.18$). |
| **Half-Life ($t_{1/2}$) & $V_d$** | **$t_{1/2} = 14.9 \pm 8.2\text{ h}$**; $V_d \approx 158\text{ L}$ | $T_{\max}$ ~1.5–3 h (fasted). |

---

## 2. Blood-Brain Barrier (BBB) Penetration

- **Intact BBB (Poor Penetration)**: Olaparib is an active efflux substrate of **P-glycoprotein (P-gp / MDR1)** and **BCRP (ABCG2)**. Preclinical studies across rats and non-human primates show very low or undetectable brain/CSF exposure when the BBB is intact, substantially lower than brain-penetrant PARP inhibitors such as niraparib.
- **Disrupted BBB (Tumor Tissue)**: In the human recurrent glioblastoma **OPARATIC** trial (where BBB integrity is locally compromised), median tumor concentrations reached **~496 nM** (core) and **~512.3 nM** (margin).
- **Implication for NLRP3**: Peripheral unbound plasma concentrations (~3.2 µM) are readily achieved in systemic immune compartments (monocytes/macrophages), whereas CNS microglial/neuronal NLRP3 targets behind an intact BBB would experience severely restricted unbound brain interstitial exposure.

---

## 3. Potency Comparison vs. Human Unbound Exposure & Literature Context

- **Thermodynamic Potency Estimate**: A consensus docking score of `-9.745 kcal/mol` corresponds at physiological temperature ($RT \approx 0.592\text{–}0.616\text{ kcal/mol}$) to a theoretical $K_d \approx 70\text{–}135\text{ nM}$ (`0.07–0.14 µM`). Even applying a conservative 10–50× docking-to-cellular attenuation factor (`IC50 ~0.7–7 µM`), steady-state peripheral unbound plasma $C_{\max,u}$ (**3.15–3.19 µM**) sits **~23–45× above** the theoretical $K_d$ and within low-micromolar cellular activity ranges.
- **Literature Note (Indirect PARP-1 vs. Direct NLRP3)**: Pre-fetched PubMed records confirm that olaparib attenuates NLRP3 inflammasome activation in THP-1 monocytes (`PMID: 38335214`) and preclinical models (`PMID: 42852662`, `PMID: 41536206`, `PMID: 40312994`, `PMID: 42256403`). However, these studies attribute inflammasome suppression primarily to **PARP-1 inhibition** (metabolic reprogramming/AMPK autophagy, NF-κB/TRPM2 signaling) rather than validated direct NLRP3 NACHT/LRR binding.

---

## 4. ClinicalTrials.gov & Aging / Safety Evaluation

- **ClinicalTrials.gov Footprint**: All sampled trials (`NCT03951415`, `NCT04236414`, `NCT06966700`, `NCT04410887`, `NCT05174832`) evaluate olaparib strictly in **oncology** settings (endometrial, pediatric solid tumors, breast, gastric, mTNBC). Cross-referencing ClinicalTrials.gov for aging, inflammaging, Alzheimer's disease, atherosclerosis, fibrosis, or COVID-19 revealed **no non-oncology aging/inflammation clinical trials**, and protocols routinely exclude patients with baseline MDS/AML signs.
- **Severe Safety Liabilities Blocking Repurposing**:
  1. **Secondary MDS/AML (~1.0–1.5% incidence, majority fatal)**: Prominent FDA/EMA warning; latency ranges from <6 months to >2 years, requiring baseline and monthly CBC monitoring and permanent discontinuation if confirmed. In older adults—who harbor higher rates of age-related clonal hematopoiesis (CHIP) and diminished bone marrow reserve—chronic genotoxic PARP trapping poses an unacceptable oncogenic risk.
  2. **Dose-Limiting Myelosuppression & Organ Toxicity**: High rates of Grade ≥3 anemia, neutropenia, and thrombocytopenia; pneumonitis (~0.8–1%, occasionally fatal); and clastogenicity / embryo-fetal toxicity.

---

## 5. Verdict: `PK_SAFETY_BLOCK`

Although steady-state oral olaparib (300 mg BID) achieves peripheral unbound plasma exposure (`~3.15–3.19 µM`) sufficient to cover sub-micromolar to low-micromolar predicted potency, **repurposing for chronic NLRP3 inhibition or aging/inflammaging indications is blocked (`PK_SAFETY_BLOCK`)** by fatal secondary MDS/AML risk, severe dose-limiting myelosuppression, genotoxic PARP-trapping pharmacology, and restricted intact-BBB penetration for CNS NLRP3 targets.