<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03147 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Olaparib (`15pgdh_BROAD_03147`)

## 1. Candidate & Target Overview
- **Candidate**: Olaparib (`BROAD_03147`, brand name **Lynparza**; PubChem CID `23725625`; CAS `763113-22-0`, `937799-91-2`, `1021843-02-6`; MW `434.5 g/mol`; XLogP `1.9`; rotatable bonds `4`)
- **Primary Mechanism**: Oral PARP1/2 inhibitor (approved oncology therapy)
- **Proposed Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)
- **In Silico Docking/MD**: `consensus_kcal = -10.152 kcal/mol`, `md_verdict = STABLE_BINDER`
- **Verdict**: **`PK_SAFETY_BLOCK`**

---

## 2. Human Dosing, Oral Bioavailability (%F), and Plasma PK (FDA/EMA Labels)
Per the **FDA Prescribing Information** and **EMA EPAR** for **Lynparza (olaparib)** tablets:
- **Standard Clinical Oral Regimen**: **300 mg twice daily (BID)** (two 150 mg tablets every 12 h; 600 mg/day total). Note that the legacy capsule formulation (400 mg BID) was replaced by an amorphous solid dispersion tablet formulation that yields ~40–90% higher systemic AUC at 300 mg BID.
- **Oral Bioavailability (`%F`)**: **Absolute oral bioavailability in humans is unknown** (no intravenous clinical bioavailability study has been conducted). Olaparib is a **BCS Class IV** compound (low aqueous solubility, low permeability), so absolute `%F` is considered low and variable despite formulation optimization.
- **Absorption & Food Effect**: Rapid oral absorption with median `tmax ≈ 1.5 h`. A high-fat meal delays `tmax` by ~2.5 h and lowers `Cmax` by ~21%, with minimal effect on AUC (+8%); tablets may be taken without regard to food.
- **Elimination Half-Life (`t1/2`)**: Mean terminal plasma `t1/2 = 14.9 ± 8.2 hours` (~15 h) after a single 300 mg tablet dose.
- **Total Peak Plasma Concentration (`Cmax`)**:
  - **Single 300 mg tablet dose**: `5.4–5.8 µg/mL` (CV 32–36%), corresponding to **`12.43–13.35 µM`** (MW `434.5 g/mol`).
  - **Steady-state 300 mg BID**: `7.6–7.7 µg/mL` (CV 35–40%), corresponding to **`17.49–17.72 µM`** (`~17,490–17,720 nM`).
- **Plasma Protein Binding & Unbound `Cmax,u`**:
  - Protein binding is concentration-dependent in vitro: ~91% bound at `1 µg/mL` (`fu ≈ 0.09`), **~82% bound at `10 µg/mL`** (`fu ≈ 0.18`, approximating therapeutic `Cmax`), and ~70% bound at `40 µg/mL` (`fu ≈ 0.30`).
  - Using `fu ≈ 0.18` near steady-state `Cmax` (`7.6–7.7 µg/mL`), **steady-state unbound `Cmax,u` is ~3.15–3.19 µM (~3,150–3,190 nM)** (conservative range across `fu = 0.09–0.18`: `1.57–3.19 µM`).

---

## 3. Blood-Brain Barrier (BBB) Penetration
- **Intact BBB**: Preclinical models and PK profiling demonstrate **poor penetration across an intact BBB**, driven by active efflux via **P-gp (`ABCB1`)** and **BCRP (`ABCG2`)** alongside BCS Class IV low passive membrane permeability.
- **Compromised Blood-Tumor Barrier (BTB)**: Human clinical studies (e.g., the Phase I OPARATIC trial in recurrent glioblastoma and brain metastasis cohorts) show measurable accumulation in intracranial tumor cores and margins where the BTB is disrupted. For non-oncology peripheral aging indications (e.g., skeletal muscle/tissue regeneration via 15-PGDH), CNS penetration is not required, though intact-CNS exposure remains limited.

---

## 4. Exposure vs. Predicted Potency & ClinicalTrials.gov Review
- **Exposure–Potency Comparison**: A docking/MM-PBSA score of `consensus_kcal = -10.152 kcal/mol` corresponds thermodynamically (`ΔG = RT ln Kd` at 298 K) to ~`36 nM`, or realistically **~0.04–3 µM** after accounting for typical computational scoring overestimation. Thus, human steady-state unbound **`Cmax,u` (~3.15–3.19 µM)** easily reaches or exceeds plausible sub-micromolar to low-micromolar 15-PGDH target occupancy.
- **ClinicalTrials.gov Context**:
  - Oncology & pediatric PK trials in the pre-fetched set include `NCT03951415` (Phase 2 endometrial cancer), `NCT04236414` (Phase 1 pediatric solid tumors safety/tolerability/PK), `NCT06966700` (Phase 3 breast cancer), `NCT04410887` (Phase 1/2 gastric cancer), and `NCT05174832` (Phase 2 mTNBC).
  - PK optimization / dose-sparing trials include **PROACTIVE-B (`NCT05078671`)**, evaluating low-dose olaparib (`100 mg BID`) boosted with cobicistat (`150 mg BID`, CYP3A inhibition) to maintain exposure while lowering dose and toxicity variability.
  - **No clinical trials** test olaparib for 15-PGDH inhibition or non-oncology aging/frailty/sarcopenia; literature notes olaparib actually **exacerbates DNA damage and induces/worsens senescence or cytotoxicity** in non-cancer senescent cells (e.g., macrophages).

---

## 5. Safety Assessment & Final Verdict (`PK_SAFETY_BLOCK`)
Although clinical oral dosing achieves micromolar unbound plasma concentrations (`Cmax,u ≈ 3.15–3.19 µM`), **repurposing olaparib for chronic non-oncology 15-PGDH inhibition in aging populations is blocked by severe on-target and label safety liabilities**:
1. **Myelodysplastic Syndrome / Acute Myeloid Leukemia (MDS/AML)**: FDA Label Section 5.1 warns of MDS/AML—frequently **fatal**—requiring baseline and monthly hematologic monitoring and permanent discontinuation if confirmed.
2. **Additional Severe Toxicities**: Fatal **pneumonitis**, **venous thromboembolism (VTE)**, **grade 3/4 myelosuppression** (anemia, neutropenia, thrombocytopenia), severe fatigue/nausea, and **embryo-fetal toxicity / genotoxicity**.
3. **On-Target PARP1/2 Potency Mismatch**: Olaparib inhibits PARP1/2 at low-nanomolar concentrations (~1–5 nM)—roughly **1,000-fold below** its micromolar unbound `Cmax`—meaning even strongly reduced or intermittent doses would induce chronic PARP trapping, DNA double-strand breaks, and hematologic/genomic toxicity in older adults.

**Conclusion**: **`PK_SAFETY_BLOCK`** — Systemic human exposure is ample, but severe, potentially fatal oncology toxicities (MDS/AML, pneumonitis, VTE, myelosuppression, genotoxicity) prohibit chronic non-oncology aging repurposing without structural redesign to abolish PARP1/2 activity.