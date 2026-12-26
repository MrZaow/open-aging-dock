<!-- task_key=pk_cmax_audit:rock2_BROAD_01611 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Enasidenib (`rock2_BROAD_01611`)

## 1. Executive Verdict: `PK_SAFETY_BLOCK`
Enasidenib (IDHIFA; AG-221; CC-90007; PubChem CID `89683805`; CAS `1446502-11-9` / mesylate `1802003-09-3`; `CHEMBL3989908`) achieves substantial systemic steady-state unbound plasma exposure (**415.1 nM** at the approved **100 mg once-daily** oral regimen, ~57% bioavailability, 7.9-day half-life). However, repurposing enasidenib as a chronic geroprotective ROCK2 candidate is blocked by **severe clinical safety liabilities** on the FDA prescribing label—most notably an **FDA Boxed Warning for potentially fatal Differentiation Syndrome (14% incidence)**, embryo-fetal toxicity starting at **0.1× steady-state clinical AUC**, high rates of serious adverse reactions (**77.1%** in single-agent AML trials), and broad CYP/transporter drug-drug interaction liabilities—compounded by **low blood-brain barrier (BBB) penetration** and **zero experimental ROCK2 potency validation**.

---

## 2. Human Dosing & Pharmacokinetics (FDA Prescribing Information, Section 12.3)

| PK Parameter | Value (Idhifa / Enasidenib FDA Label) | Notes / Derived Molar Concentration (`MW = 473.4 g/mol`) |
| :--- | :--- | :--- |
| **Approved Clinical Regimen** | **100 mg orally once daily (QD)** | With or without food; relapsed/refractory *IDH2*-mutated AML |
| **Oral Bioavailability (`%F`)** | **~57%** | After a 100 mg oral dose |
| **Median $T_{\max}$** | **4 hours** | After a single 100 mg oral dose |
| **Single-Dose Total $C_{\max}$** | **1.4 µg/mL** (CV 50%) | **2.96 µM** (**2,957 nM**) |
| **Steady-State Total $C_{\max,\text{ss}}$** | **13.1 µg/mL** (CV 45%) | **27.67 µM** (**27,672 nM**); reached within 29 days (~10-fold accumulation) |
| **Plasma Protein Binding / $f_u$** | **98.5% bound** ($f_u = 0.015$) | Active *N*-dealkylated metabolite AGI-16903: 96.6% bound ($f_u = 0.034$, ~10% of circulating radioactivity) |
| **Single-Dose Unbound $C_{\max,u}$** | **0.021 µg/mL** (derived) | **0.044 µM** (**44.4 nM**) |
| **Steady-State Unbound $C_{\max,u,\text{ss}}$** | **0.197 µg/mL** (derived) | **0.415 µM** (**415.1 nM**) |
| **Volume of Distribution ($V_d$)** | **55.8 L** (CV 29%) | Moderate tissue distribution |
| **Apparent Clearance ($CL/F$)** | **0.70 L/hour** (CV 62.5%) | Multi-CYP (1A2, 2B6, 2C8, 2C9, 2C19, 2D6, 3A4) and multi-UGT (1A1, 1A3, 1A4, 1A9, 2B7, 2B15) metabolism |
| **Terminal Half-Life ($t_{1/2}$)** | **7.9 days** | Supports flat chronic steady-state exposure once loaded |

### BBB & CNS Penetration
- **Low CNS / BBB Penetration**: In EMA non-clinical tissue distribution studies using radiolabeled $^{14}\text{C}$-enasidenib in rodents, the lowest concentrations of drug-derived radioactivity were consistently observed in CNS tissues (cerebrum, cerebellum, medulla, and spinal cord). Unlike brain-penetrant mutant IDH inhibitors (e.g., vorasidenib / AG-881), enasidenib exhibits restricted intact-BBB permeability and is not suited for CNS ROCK2 engagement.

---

## 3. Target Potency Comparison (`ROCK2` vs. Unbound Human Exposure)
- **Experimental Potency Gap**: ChEMBL (`CHEMBL3989908`, 149 bioactivity entries) and PubMed (0 hits for `enasidenib AND ROCK2`) contain **no experimental ROCK2 $IC_{50}$ or $K_d$ data**. Reported ChEMBL activities reflect mutant IDH2 inhibition ($IC_{50} \approx 9\text{–}362\text{ nM}$) and off-target safety panels (e.g., VMAT2 $AC_{50} = 1,800\text{ nM}$, BSEP $AC_{50} = 5,300.1\text{ nM}$, thromboxane A2 receptor $AC_{50} = 7,087.3\text{ nM}$, VEGFR2 $AC_{50} = 20,523.9\text{ nM}$, hERG/KCNH2 $>30,000\text{ nM}$).
- **Exposure vs. Docking**: Although consensus docking (`-10.194 kcal/mol`, `STABLE_BINDER`) suggests plausible binding and steady-state unbound plasma exposure reaches **415.1 nM** (vs. **44.4 nM** after a single dose), off-target kinase inhibition at sub-400 nM free concentration remains unconfirmed, and CNS free levels would be markedly lower.

---

## 4. Safety Liabilities & ClinicalTrials.gov Review
- **FDA Boxed Warning & Clinical Toxicities**:
  - **Differentiation Syndrome (Boxed Warning)**: Observed in **14%** of patients in the pivotal AML trial (`n = 214`); can be **fatal** without prompt corticosteroid therapy and hemodynamic monitoring (dyspnea/hypoxia 68%, pulmonary infiltrates 73%, renal impairment 70%, pleural effusion 45%).
  - **High Serious Adverse Event Burden**: Serious adverse reactions occurred in **77.1%** of AML patients (30-day mortality 4.2%, 60-day mortality 11.7%); common toxicities ($\ge 20\%$) include elevated bilirubin (UGT1A1 inhibition), nausea, vomiting, diarrhea, and decreased appetite.
  - **Embryo-Fetal Toxicity**: Developmental toxicity and mortality in rats/rabbits starting at **0.1× steady-state clinical AUC**.
  - **Drug-Drug Interactions (Section 7.1)**: Clinically significant inhibition of **CYP1A2, CYP2C19, CYP3A, OATP1B1, OATP1B3, and BCRP** (requiring avoidance of sensitive substrates and caution even with dietary caffeine).
- **ClinicalTrials.gov & PubMed Aging Check**:
  - Clinical trials are exclusively hematologic/oncologic or PK/DDI/organ-impairment studies (e.g., `NCT02577406` Phase 3 in older AML subjects, `NCT01915498` Phase 1/2 AML, `NCT02218346` food effect, `NCT02443168` radiolabeled PK, `NCT04573582` hepatic impairment [`PMID 40643669`], `NCT05102370` Phase 1 CCUS, `NCT03383575` MDS, `NCT03878524` SMMART, `NCT02273739` solid tumors/glioma).
  - **Zero aging, senescence, or longevity trials** exist (`PMID 37834466`, `37276826`, `32060702` are AML/cancer/adherence publications; recent PK/clinical literature includes `PMID 41468322`, `41351223`, `35166065`, `34617279`, `31454277`).

## 5. Conclusion
Because chronic systemic dosing required to reach steady-state unbound plasma concentrations (~415 nM) carries unacceptable oncology-grade toxicities (Boxed Warning for fatal differentiation syndrome, 0.1×-AUC teratogenicity, and broad CYP/transporter DDIs) alongside low BBB penetration and unverified ROCK2 inhibition, enasidenib receives **`PK_SAFETY_BLOCK`**.