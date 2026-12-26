<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03431 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Picotamide (`15pgdh_BROAD_03431`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`)  
**Candidate:** Picotamide (`BROAD_03431`, `CHEMBL1257015`, PubChem CID `4814`, CAS `32828-81-2`)  
**Consensus Docking Score:** `-9.861 kcal/mol` (heuristic $K_d \sim 50\text{–}100\text{ nM}$, unvalidated)  
**Verdict:** `PK_REACHABLE_CHRONIC`

---

## 1. Regulatory Status & Clinical Dosing Regimen
- **Approval Status:** Marketed in Italy as **Plactidil** (300 mg anhydrous / 315 mg monohydrate oral tablets; ATC `B01AC03`, AIFA RCP). Not FDA-approved (`0` US ClinicalTrials.gov records).
- **Approved / Trial Dosing (AIFA RCP; ADEP `PMID 8491012`; DAVID `PMID 15474700`):**
  - **Initiation / Attack:** `900–1,200 mg/day` orally in divided doses (`300 mg TID` or `600 mg BID`).
  - **Maintenance:** `300–600 mg/day` orally in one or more divided doses.

---

## 2. Human Oral Pharmacokinetics & BBB Penetration

| Parameter | Value / Range | Source & Confidence |
| :--- | :--- | :--- |
| **Molecular Weight / XLogP / TPSA** | `376.42 g/mol` / `1.3` (ALogP `2.35`) / `93.21 Å²` (2 HBD, 5 HBA, 0 Ro5 violations) | PubChem CID `4814`, ChEMBL `CHEMBL1257015` (High) |
| **Oral Bioavailability (`%F`)** | **~50%** (estimated); AIFA RCP describes rapid GI absorption without a numeric `%F` | DrugCentral ADME estimate / AIFA RCP Sec. 5.2 (Low–Moderate) |
| **$T_{\max}$** | **≤1 hour** (AIFA RCP) to **1.8 ± 0.4 hours** (literature/PK summary) | AIFA Plactidil RCP; secondary PK compilation (Moderate) |
| **Total Peak Plasma $C_{\max}$ (300 mg PO)** | **~2.02 µg/mL** (**~5.37–5.4 µM** at MW 376.42) | Literature/PMC & DrugCentral syntheses (Moderate; primary PK table not in open PubMed abstracts) |
| **Plasma Protein Binding / $f_u$** | Divergent secondary estimates: **47–52% bound** ($f_u \approx 0.48\text{–}0.53$) vs **92–95% bound** ($f_u \approx 0.05\text{–}0.08$) | DrugCentral vs secondary chemical/PK profile; absent from AIFA RCP (Low) |
| **Unbound Peak Plasma $C_{\max,\text{u}}$ (300 mg PO)** | **~270–430 nM** (conservative, $f_u = 0.05\text{–}0.08$) to **~2.6–2.9 µM** ($f_u = 0.48\text{–}0.53$); scales higher at 600 mg BID | Derived from total $C_{\max} = 5.37\ \mu\text{M} \times f_u$ |
| **Half-Life ($t_{1/2}$) & Elimination** | Exact human $t_{1/2}$ not reported in AIFA RCP/PubMed abstracts; **predominantly renal excretion starting after 3 h** with **no accumulation on repeated dosing** | AIFA Plactidil RCP Sec. 5.2 (`PMID 1400771` validates plasma/urine HPLC) |
| **BBB / CNS Penetration** | **Uncharacterized / likely low.** No human CSF or brain $K_{p,uu}$ data; peripheral vascular/platelet drug with TPSA `93.21 Å²` and low lipophilicity (`XLogP 1.3`) | Physicochemical profile & absence of CNS PK literature |

*Note on PD vs. PK kinetics:* Although systemic clearance is rapid without plasma accumulation, platelet inhibition persists up to 72 h due to progressive membrane-stabilized binding at the thromboxane A₂ (TP) receptor ($K_D = 325\text{ nM}$, `PMID 8032666`; `PMID 9058495`). For a soluble/intracellular enzyme like 15-PGDH, target engagement is expected to track unbound plasma/tissue exposure rather than platelet membrane retention, making **BID/TID dosing** necessary for sustained coverage.

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Experimental 15-PGDH Activity:** ChEMBL (`CHEMBL1293255`) and EuropePMC contain **0** experimental bioactivity records or publications linking picotamide to 15-PGDH inhibition.
- **Exposure vs. Predicted Potency Margin:** Consensus docking (`-9.861 kcal/mol`) suggests sub-micromolar affinity (~50–100 nM heuristic $K_d$). Even under the conservative `92–95%` PPB assumption (`Cmax,u ≈ 270–430 nM` after a single 300 mg tablet, and potentially ~2× higher at 600 mg BID), unbound systemic exposure reaches or exceeds sub-micromolar target thresholds in **peripheral aging tissues** (skeletal muscle, vasculature, kidney). Under DrugCentral's `fu ≈ 0.5` estimate (`Cmax,u ≈ 2.6–2.9 µM`), exposure provides a multi-fold margin. CNS 15-PGDH targeting is **not** supported due to unverified BBB penetration.
- **Pathway Caveat:** Picotamide inhibits thromboxane synthase (`IC50 = 150 µM` in vitro, `PMID 2552606`) and shifts platelet endoperoxide metabolism toward **increased $\text{PGE}_2$ and $\text{PGI}_2$ production** (`PMID 2552606`). Because 15-PGDH inhibition also elevates $\text{PGE}_2$ by blocking its degradation, dual action could be synergistic—but requires careful hemodynamic/prostanoid evaluation.
- **ClinicalTrials.gov:** `0` trials found for `picotamide`. Queries for `15-PGDH` return `9` unrelated studies (e.g., observational `NCT07751263` in osteoarthritis/ankylosing spondylitis; `NCT01465113` Vitamin D in Barrett's esophagus; `NCT01425476`/`NCT01769625` in breast cancer).

---

## 4. Chronic Safety & Repurposing Feasibility
- **Long-Term Aging/Vascular Trials:**
  - **ADEP (`PMID 8491012`):** 2,304 PAD patients treated with **300 mg TID (900 mg/day) for 18 months**; favorable safety profile.
  - **DAVID (`PMID 15474700`):** 1,209 adults aged 40–75 with type 2 diabetes and PAD randomized to **600 mg BID (1,200 mg/day)** vs aspirin 320 mg OD for **24 months**; picotamide significantly reduced 2-year all-cause mortality (`3.0%` vs `5.5%`, RR `0.55`, 95% CI `0.31–0.98`).
  - **6-Year Diabetic Study (`PMID 9818786`):** Long-term safety confirmed over 6 years at 600–900 mg/day; **no black-box warning** (`ChEMBL: 0`), minimal effect on bleeding time, and no warfarin interaction in a small crossover study (`PMID 2151435`).
  - **Meta-analyses:** `PMID 32819249` (2021) noted lower all-cause mortality vs aspirin in symptomatic PAD, whereas `PMID 26274912` (2015) found picotamide ineffective on composite MACE vs placebo.
- **Conclusion:** Picotamide achieves **sub-µM to low-µM unbound peripheral plasma exposure** at chronically tolerated oral doses (300 mg TID / 600 mg BID) with multi-year human safety data in older/diabetic cohorts, supporting **`PK_REACHABLE_CHRONIC`** for peripheral 15-PGDH repurposing pending biochemical IC₅₀ confirmation and human PK/PPB verification.