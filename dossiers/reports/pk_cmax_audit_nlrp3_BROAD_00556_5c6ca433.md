<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00556 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: AZD9668 (Alvelestat / BROAD_00556) for NLRP3

## 1. Executive Summary & Verdict
- **Candidate:** AZD9668 (alvelestat / MPH-966; CAS `848141-11-7`; PubChem CID `46861623`; ChEMBL `CHEMBL3617964`)
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3)
- **Docking / MD Prior:** `consensus_kcal = -10.072 kcal/mol`, `STABLE_BINDER`
- **Verdict:** **`PK_LOW_EXPOSURE`**

AZD9668 is an orally active, reversible neutrophil elastase (NE) inhibitor (`Ki = 12 nM`, `IC50 = 12 nM` in ChEMBL) that has completed multiple Phase 1/2 clinical trials up to **240 mg BID** with an acceptable safety profile. However, very high plasma protein binding (**>98%**, `fu < 0.02`), moderate oral bioavailability (**~35%**), and a short terminal half-life (**~2.8–3 h**) restrict **unbound plasma Cmax** to **<15–18 nM** at standard **60 mg BID** dosing (and **<20–72 nM** even at **240 mg BID**). Combined with unfavorable physicochemical properties for CNS penetration (**MW 545.54 Da**, **TPSA 115.95 Å²**), systemic unbound exposure is too low to reliably cover a speculative off-target NLRP3 interaction without formulation or high-dose optimization.

---

## 2. Human Dosing, Bioavailability & Plasma PK Parameters

| Parameter | Value / Observation | Source / Notes |
| :--- | :--- | :--- |
| **Clinical Oral Regimens** | **60 mg BID** (COPD, bronchiectasis, CF, T2D); **120 mg & 240 mg BID** (AATD) | `NCT00949975`, `NCT00769119`, `NCT02597101`, `NCT03679598`, `NCT03636347` (PMID `40967767`) |
| **Oral Bioavailability (`%F`)** | **~35%** (reported summary value; human `[14C]` oral/IV microdose study `NCT01161355` completed without posted CT.gov results) | Literature / PK summaries; `NCT01161355`, `NCT01147549` |
| **Absorption (`Tmax`)** | **0.5 – 1.5 h** (dose-linear PK; steady state by Day 2, negligible accumulation) | Gunawardena et al., *Int J Clin Pharmacol Ther* 2013 (PMID `23391369`) |
| **Half-Life (`t1/2`) & Clearance** | **~2.8 – 3 h** (short `t1/2` consistent with BID dosing; ~40% renal unchanged) | PMID `23391369`; PK summaries |
| **Total Plasma `Cmax` (60 mg)** | **745 – 891 nM** (~406–486 ng/mL geometric mean across tablet/salt variants; ~125 ng/mL / ~229 nM also reported in single-dose summaries) | Clinical PK reports (`NCT01034982` / PMID `23391369` context) |
| **Total Plasma `Cmax` (120–240 mg BID)** | Dose-linear scaling targets **≥1,000 nM (1 µM)** up to **~3.0 – 3.6 µM** at 240 mg BID | Dose-linear extrapolation from 60 mg (`PMID 23391369`, `40967767`) |
| **Plasma Protein Binding (`fu`)** | **>98% bound** (**`fu < 0.02`**) in human, rat, and dog plasma (ultrafiltration) | Preclinical/translational PK characterization |
| **Unbound Plasma `Cmax`** | **<15 – 18 nM** at 60 mg BID (~5 nM at 125 ng/mL); **<20 – 72 nM** at 240 mg BID | Calculated as `Cmax_total × (<0.02)` |
| **BBB / CNS Penetration** | **Expected Very Low / Poor** (no human CNS/CSF PK data; peripheral lung/vascular target; **MW 545.54 Da**, **TPSA 115.95 Å²**, 8 HBA, XLogP 2.5) | PubChem `46861623`, ChEMBL `CHEMBL3617964` |

---

## 3. Target Potency vs. Unbound Exposure Comparison

1. **Primary vs. Off-Target Potency Context:**
   - AZD9668's validated pharmacological target is human neutrophil elastase (`Ki = 12 nM`, `IC50 = 12 nM`, >680–2,000× selective over related serine proteases; ChEMBL `CHEMBL3617964`, Stevens et al. 2011 PMID `21791628`).
   - Against **NLRP3**, the computational prior (`consensus_kcal = -10.072 kcal/mol`, `STABLE_BINDER`) theoretically maps via $\Delta G = RT \ln(K_d)$ ($RT \approx 0.596\text{ kcal/mol}$ at 300 K) to an idealized $K_d \approx 45\text{ nM}$. However, docking scores routinely overestimate off-target biochemical/cellular `IC50` by 1–2+ orders of magnitude (typically yielding 0.5–10 µM cellular potency unless experimentally validated).
2. **Exposure-Potency Gap:**
   - Even against an optimistic 45 nM `Kd`, unbound `Cmax` at the standard **60 mg BID** clinical dose (**<15–18 nM**) fails to reach `1× Kd`, and rapid clearance (`t1/2 ~2.8–3 h`) leaves trough unbound concentrations in the low/sub-nanomolar range.
   - At **240 mg BID** (the highest chronic Phase 2 dose tested over 12 weeks in ASTRAEUS, PMID `40967767`), peak unbound exposure (**<20–72 nM**) only briefly approaches ~1× idealized `Kd` and falls well short of typical off-target cellular `IC50` values (≥100–1,000 nM).
   - Clinically, 60–120 mg BID also failed to move downstream disease biomarkers in AATD (`NCT03679598`, PMID `40967767`) or FEV1/biomarkers in COPD (`NCT00949975`, PMID `22458939`), showing >90% blood NE suppression and biomarker reduction only at **240 mg BID**.

---

## 4. ClinicalTrials.gov Aging & Age-Related Landscape

Across **18 registered trials** on ClinicalTrials.gov for AZD9668 / alvelestat, none target healthy aging or neurodegenerative disease directly, though several address age-related chronic inflammatory conditions:
- **COPD (age-related respiratory inflammation):** `NCT00949975` (Phase 2, n=838, 5/20/60 mg BID × 12 weeks; well tolerated, no FEV1 benefit vs. placebo, PMID `22458939`), `NCT01054170` (60 mg BID MSCT study, PMID `26043724`), `NCT01023516`, `NCT00703391`, `NCT01034982`, `NCT01035411`.
- **Type 2 Diabetes / Insulin Resistance (age-related metabolic inflammation):** `NCT02597101` (Phase 2, 60 mg BID + saxagliptin/metformin; small completed study with posted results showing no AZD9668-attributable AE signal and no improvement in insulin sensitivity [6.4 vs. 9.9] or HbA1c [7.6% vs. 7.2%]).
- **Alpha-1 Antitrypsin Deficiency (AATD) & Other Pulmonary/Inflammatory Indications:** `NCT03679598` (ATALANTa, 120 mg BID), `NCT03636347` (ASTRAEUS, 120 & 240 mg BID; headache most common AE at 240 mg BID, no major safety signals, PMID `40967767`), `NCT00769119` (bronchiectasis, PMID `23433769`), `NCT00757848` (cystic fibrosis), `NCT04539795` (COVID-19), `NCT02669251` (bronchiolitis obliterans syndrome / cGVHD).

---

## 5. Safety & Repurposing Feasibility Notes
- **Safety:** Not safety-blocked (`NCT00949975`, PMID `23391369`, PMID `40967767`); well tolerated up to 240 mg BID for 12 weeks (headache most frequent AE at 240 mg BID).
- **Mitigation / Workarounds:** To test peripheral NLRP3 engagement, **experimental NLRP3 inflammasome IC50 validation** is required first; if cellular potency is sub-100 nM, an **extended-release (ER) formulation** at **≥240 mg BID** could reduce peak-to-trough swings caused by the ~3 h half-life. CNS NLRP3 indications are disfavored due to high TPSA (115.95 Å²) and >98% plasma protein binding.