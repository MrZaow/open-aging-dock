<!-- task_key=pk_cmax_audit:cd38_BROAD_01611 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Repurposing Audit: Enasidenib (`cd38_BROAD_01611`)

### 1. Compound & Target Context
- **Candidate:** Enasidenib (Idhifa®, AG-221, CC-90007; PubChem CID `89683805`; CAS `1446502-11-9` [free base], `1802003-09-3` [mesylate]; MW `473.4 g/mol`; XLogP `3.5`).
- **Primary Mechanism:** FDA-approved selective mutant *IDH2* inhibitor for relapsed/refractory *IDH2*-mutated acute myeloid leukemia (AML).
- **Audit Target:** Human CD38 (`cd38`; consensus docking `-10.698 kcal/mol`, MD verdict `STABLE_BINDER`).

### 2. Human Oral Dosing & Clinical PK Parameters (FDA Label)
- **Clinical Dosing Regimen:** **100 mg orally once daily (QD)** (50 mg or 100 mg tablets), administered with or without food (`NCT02218346`).
- **Oral Bioavailability (`%F`):** **~57%**.
- **Plasma Protein Binding (`fu`):** **98.5%** bound in human plasma *in vitro* (**`fu = 0.015`**); active metabolite AGI-16903 is **96.6%** bound (`fu = 0.034`).
- **Terminal Half-Life (`t1/2`):** **~137 hours** (~5.7 days, CV 41%) in hematologic malignancy patients, producing ~9-fold accumulation at steady state.
- **Peak Plasma Concentration (`Cmax`):**
  - *Single 100 mg dose:* Mean total `Cmax` = **1.4 µg/mL** (CV 50%) = **2.96 µM** (`2,957 nM`) → **unbound `Cmax` ≈ 44.4 nM** (`0.044 µM`).
  - *Steady state (100 mg QD):* Mean total `Cmax,ss` = **13.1 µg/mL** (CV 45%) = **27.67 µM** (`27,672 nM`) → **unbound `Cmax,ss` ≈ 415 nM** (`0.415 µM`).
- **BBB Penetration:** Preclinical `[14C]`-enasidenib rat tissue distribution confirms measurable brain radioactivity entry, but human CNS exposure is relatively restricted compared to next-generation brain-penetrant IDH inhibitors (e.g., vorasidenib was engineered specifically to overcome enasidenib's limited BBB penetration). No quantitative human CSF-to-plasma ratio is established on the FDA label.

### 3. Exposure vs. Target Potency & ClinicalTrials.gov Review
- **PK-Potency Comparison:** The consensus docking score (`-10.698 kcal/mol`) corresponds thermodynamically to a theoretical `Kd` of ~`14–29 nM` (298–310 K), though docking typically overestimates experimental potency by 1–2 orders of magnitude (plausible experimental `IC50` ~`0.1–3 µM` if validated; no experimental CD38 biochemical inhibition is established). At steady state (100 mg QD), unbound human plasma `Cmax,ss` (~`415 nM`) reaches the sub-micromolar range and exceeds a low-nanomolar `Kd` estimate, while single dosing (`~44 nM` unbound) sits near the theoretical `Kd` threshold.
- **ClinicalTrials.gov Audit:** Pre-fetched and searched trials cover oncology and pre-leukemic clonal hematology—including older AML patients (`NCT02577406`, Phase 3), healthy food-effect PK (`NCT02218346`, Phase 1), *IDH2*-mutant CCUS (`NCT05102370`, Phase 1), *IDH2*-mutant MDS (`NCT03383575`, Phase 2; see also `NCT041075807` / PMID `41075807`), solid tumors/gliomas (`NCT02273739`), and `NCT03878524` (terminated). **Zero clinical trials** investigate enasidenib for CD38 inhibition, NAD⁺ restoration, cellular senescence, or healthy longevity. Recent literature (`41351223`, `41468322`) focuses on bioanalytical LC-MS/MS quantification and metabolic stability rather than geroprotection.

### 4. Safety Liabilities & Verdict Rationale
Although oral bioavailability (`~57%`), long `t1/2` (`~137 h`), and steady-state unbound `Cmax` (`~415 nM`) provide systemic sub-micromolar coverage, enasidenib cannot be repurposed for chronic anti-aging / CD38 modulation due to major clinical safety barriers:
1. **FDA Boxed Warning — Differentiation Syndrome:** Potentially fatal syndrome requiring immediate systemic corticosteroids and hemodynamic monitoring.
2. **Hepatic / Metabolic & Hematologic Liabilities:** Frequent UGT1A1-mediated unconjugated hyperbilirubinemia, non-infectious leukocytosis, tumor lysis syndrome, GI toxicity, and **embryo-fetal toxicity**.
3. **Accumulation Risk:** The ~137 h half-life delays washout upon toxicity onset.

**Final Verdict:** `PK_SAFETY_BLOCK` — Systemic unbound exposure (`~415 nM` at steady state) is pharmacokinetically reachable, but oncology-grade toxicity and an FDA Boxed Warning preclude chronic geroprotective use.