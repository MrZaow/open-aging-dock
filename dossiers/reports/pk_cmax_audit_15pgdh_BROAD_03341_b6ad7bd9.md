<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03341 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical PK & Exposure Audit: PF-04457845 (`BROAD_03341`) vs. 15-PGDH

**Candidate:** PF-04457845 (redafamdastat; PubChem CID `24771824`; ChEMBL `CHEMBL1651534`; CAS `1020315-31-4`; MW `455.44 g/mol`; XLogP `3.3`; ALogP `5.39`; PSA `80.24 Å²`)
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
**Docking / MD:** `consensus_kcal = -10.536 kcal/mol` (`STABLE_BINDER`)
**Verdict:** **`PK_LOW_EXPOSURE`**

---

### 1. Human Oral Dosing Regimen & Bioavailability (`%F`)
* **Clinical Dosing Regimen:** In healthy volunteers (Phase 1 SAD/MAD, `NCT00836082`, PMID `22044402` / `PMC3403198`), PF-04457845 was dosed orally from **0.1–40 mg (single dose)** and **0.5–8 mg once daily (QD) for 14 days**. The standard Phase 2 regimen is **4 mg orally QD** (`NCT00981357`, PMID `22727500`; `NCT01618656`, PMID `30528676`).
* **Oral Bioavailability (`%F`) & Absorption:** Direct absolute human `%F` (IV vs. PO) is not published, but preclinical oral `%F` is high: **88% in rats** (1 mg/kg) and **58% in dogs** (0.5 mg/kg) (`CHEMBL1651534`). In humans (`NCT00918164`, PMID `22044402`), relative bioavailability of the solid tablet vs. oral solution is **~100%**, absorption is rapid (`median tmax = 0.5–1.2 h`), **food has no significant effect**, and `<0.1%` of the dose is excreted unchanged in urine.
* **Steady-State & Half-Life (`t1/2`):** Terminal plasma `t1/2` in humans is **18–22 h** (~20 h), with steady-state achieved by **Day 7** on QD dosing (`PMC3403198`). Exposure increases supraproportionally from `0.1–10 mg` (single dose) and dose-proportionally from `10–40 mg` (single dose) and `0.5–8 mg` QD (14-day MAD).

---

### 2. Human Peak Plasma `Cmax` (Total & Unbound), Protein Binding, and BBB Penetration
Using `MW = 455.44 g/mol` (`1 ng/mL = 2.196 nM`) and reported clinical PK from Li et al. (2012, PMID `22044402` / `PMC3403198`):

| Regimen | Total `Cmax` (ng/mL) | Total `Cmax` (nM) | Est. Unbound `Cmax` (`fu ≤ 0.10`)* | Est. Unbound `Cmax` (`fu = 0.01`)* |
| :--- | :--- | :--- | :--- | :--- |
| **4 mg QD (Phase 2 steady-state)** | ~34.6 ng/mL | **76.0 nM** (`0.076 µM`) | **≤7.6 nM** | ~0.76 nM |
| **8 mg QD (MAD Day 14)** | 92.8 ng/mL | **203.8 nM** (`0.204 µM`) | **≤20.4 nM** | ~2.0 nM |
| **40 mg single dose (SAD max)** | 129 ng/mL | **283.2 nM** (`0.283 µM`) | **≤28.3 nM** | ~2.8 nM |

*\*Protein binding (`fu`) note:* Direct human plasma `fu` is not reported in retrieved ChEMBL/PubMed records; `CHEMBL1651534` reports **90% protein binding (`fu = 0.10`) in human liver microsomes** (0.8 mg/mL). Because lipophilic urea FAAH inhibitors (`ALogP 5.39`) typically exhibit plasma protein binding `≥90–99%`, `fu = 0.10` represents an upper-bound free fraction (`fu ≈ 0.01–0.10`).
* **BBB Penetration:** **High CNS penetration.** Oral PF-04457845 achieves `≥91–97%` brain FAAH target occupancy/inhibition in humans by `[11C]CURB` PET imaging, consistent with `XLogP = 3.3` and `PSA = 80.24 Å²`.

---

### 3. Unbound Exposure vs. Predicted 15-PGDH Potency & ClinicalTrials.gov Check
* **Exposure vs. Target Potency:**
  * Thermodynamic conversion of `consensus_kcal = -10.536 kcal/mol` (`Kd = exp(ΔG/RT)`) corresponds to `~18.8 nM` (298 K) to `~37.3 nM` (310 K). In practice, docking/MM-GBSA scores around `-10.5 kcal/mol` typically correspond to empirical reversible `IC50` values in the **0.1–10 µM** (`100–10,000 nM`) range.
  * Critically, PF-04457845 achieves `>97%` inhibition of its primary target **FAAH1** at `≥0.3–0.5 mg/day` only because it **irreversibly carbamylates** FAAH1's catalytic Ser241. By contrast, **15-PGDH** is an NAD+-dependent short-chain dehydrogenase/reductase lacking the FAAH catalytic triad, so non-covalent `STABLE_BINDER` inhibition of 15-PGDH must rely on sustained **reversible** unbound concentration.
  * At the standard **4 mg QD** Phase 2 dose, unbound `Cmax` (`≤7.6 nM`, likely `0.8–7.6 nM`) is **2.5× to 50× below** even the optimistic thermodynamic `Kd` (`19–37 nM`) and **13× to >1,000× below** realistic sub-micromolar/micromolar reversible `IC50`s (`0.1–10 µM`). Even at **8 mg QD** (`≤20.4 nM` unbound), exposure is insufficient for reliable reversible 15-PGDH engagement.
* **Safety Context (Not a Safety Block):** Unlike the structurally distinct FAAH inhibitor BIA 10-2474 (PMID `31901141`), PF-04457845 was **well tolerated** up to `40 mg` single dose, `8 mg` QD × 14 days (PMID `22044402`), and `4 mg` QD in Phase 2 (`NCT00981357`, `NCT01618656`) with no cannabinoid-like or cognitive adverse events.
* **ClinicalTrials.gov & Aging Relevance:** Across 10 registered trials, **none directly target aging or longevity**:
  * **Age-related condition:** `NCT00981357` (Phase 2, COMPLETED, ages `18–75`) tested `4 mg` QD in **knee osteoarthritis**; PF-04457845 was well tolerated and inhibited FAAH `>96%`, but stopped at interim analysis for analgesic futility vs. naproxen (PMID `22727500`).
  * **Other completed trials:** `NCT00836082` (Phase 1 SAD/MAD), `NCT00918164` (Phase 1 tablet/solution + food effect), `NCT01092845` (Phase 1 sleep), `NCT01618656` & `NCT03386487` (Phase 2 cannabis use disorder/withdrawal, PMID `30528676`), `NCT01665573` (Early Phase 1 fear conditioning).
  * **Terminated trials:** `NCT01002625` (Sleep), `NCT02134080` (Tourette syndrome), `NCT02216097` (PTSD fMRI).

---

### 4. Conclusion & Recommendation
* **Verdict:** **`PK_LOW_EXPOSURE`** — PF-04457845 combines high oral absorption, a ~20 h half-life, CNS penetration, and clean human tolerability, but low total clinical doses (`4–8 mg` QD) optimized for irreversible FAAH1 inhibition yield unbound plasma `Cmax` (`≤7.6–20.4 nM`) too low to support reversible 15-PGDH inhibition.
* **Next Steps / Workarounds:** Experimental biochemical `IC50` verification on recombinant human 15-PGDH (plus confirmation of whether any covalent reactivity occurs) is required before considering dose escalation above `8–40 mg` or peripheral/local delivery formulations.