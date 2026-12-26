<!-- task_key=red_team_audit:rock2_CHEMBL3967849 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: TINLAREBANT (`CHEMBL3967849`) vs. ROCK2

**Verdict:** `DOWNGRADE_RISK` *(challenge to `prior_verdict: UNCERTAIN_NEEDS_DATA`)*
**Recommendation:** **Do not allocate further GPU MD compute** to `rock2_CHEMBL3967849`. Despite favorable in silico docking (`-10.597 kcal/mol`) and MD stability (`STABLE_BINDER`, mean RMSD `1.514 Å`), Tinlarebant carries a severe on-target RBP4 visual-cycle liability at a low `5 mg/day` clinical dose, lacks any experimental kinase/ROCK2 evidence, and has an unverified unbound plasma exposure window.

---

### 1. PubMed & ChEMBL Novelty Check
- **Novelty vs. Target Validation:** `pubmed_novelty` returned `0` hits for Tinlarebant (`LBS-008` / `BPN-14136`) + ROCK2, and web literature confirms Tinlarebant is a selective, non-retinoid **Retinol-Binding Protein 4 (RBP4)** antagonist rather than a kinase inhibitor (`PMID:34547506`).
- **ChEMBL Bioactivity (`CHEMBL3967849`):** Across `42` nM activity records, all characterized target data are for **RBP4 (`CHEMBL3100`)** with potent `IC50 = 2.824–40.59 nM` (`pChEMBL 7.39–8.55`, including `4.33`, `5.26`, `6.04`, and `9.12 nM`) plus `CHEMBL612545` (Unchecked, `IC50 = 13.9–40.6 nM`). There are **zero ChEMBL bioactivity records for ROCK2** or any protein kinase.
- **Assessment:** Novelty as a computational hypothesis is high, but there is zero experimental evidence that this pyrazolopiperidine-carboxamide scaffold inhibits ROCK2; the docking score (`-10.597 kcal/mol`) remains an unvalidated prediction.

### 2. Oral Bioavailability, Human PK & Dose Realism
- **Oral Absorption & Formulation:** Tinlarebant (`CID:92044505`, MW `456.4`, XLogP `2.7`, `2` rotatable bonds) is formulated as an **oral `5 mg` once-daily tablet** across Phase 1–3 trials (`NCT05266014`, `NCT05667688`, `NCT05244304`, `NCT06388083`, `NCT05949593`). Per `PMID:41545331`, food (`Cmax` and `AUC_inf` ratios `1.08–1.22` fed vs. fasted) and gastric acid suppression with omeprazole `40 mg` (`Cmax` ratio `1.16`, `AUC` ratio `1.03`) have no clinically meaningful effect. Specialized delivery (phytosome/liposomal/sublingual) is unnecessary.
- **Metabolism & DDI Liability:** Primarily cleared via **CYP3A** (`PMID:41545331`). Strong CYP3A inhibition (itraconazole) increases `AUC_inf ~2.4-fold` (`Cmax ~1.29-fold`), while strong CYP3A induction (rifampin) cuts `Cmax` by `~47%` and `AUC_inf` by `~81%`.
- **Unbound `Cmax` vs. Predicted Affinity Gap:** Quantitative human unbound plasma `Cmax` and plasma protein binding (%PPB) at `5 mg/day` are not publicly reported in the retrieved abstracts. Because clinical dosing is capped at `5 mg/day` to match single-digit nanomolar RBP4 potency (`IC50 ~ 2.8–9.1 nM`), systemic free drug concentrations will be tightly constrained. Unless Tinlarebant inhibits ROCK2 at single-digit to low-double-digit nanomolar potency, **unbound `Cmax` at `5 mg/day` will fail to achieve meaningful ROCK2 occupancy**, and dose escalation is blocked by on-target RBP4 depletion.

### 3. Regimen & Safety Fit
- **Regimen Classification:** `INTERMITTENT_PULSE_ONLY` (unsuitable for chronic daily systemic ROCK2 repurposing).
- **On-Target Primary Pharmacology Liability (Vitamin A / Visual Cycle Depletion):** In the Phase 3 DRAGON study (`NCT05244304`, `5 mg/day` oral), lowering circulating RBP4-retinol produced high rates of mechanism-based ocular adverse events versus placebo:
  - **Xanthopsia:** `~37.7%` vs. `8.6%` placebo
  - **Delayed dark adaptation:** `~33.3%` vs. `11.4%` placebo
  - **Night visual impairment / nyctalopia:** `~23.2%` vs. `0%` placebo
  - Although mostly mild (Grade 1) and reversible, `~5.8%` of participants discontinued due to these visual symptoms.
- **Systemic / DILI / hERG:** Multi-year extensions (`24–36` months) reported low serious systemic AEs without prominent DILI signals, and the `BPN-14136` lead optimization campaign targeted clean cardiac safety; however, exact **hERG `IC50`** values are absent from public ChEMBL/PubMed records.

### 4. Lab & OTC Access
- **CAS & Identifiers:** `CAS 1821327-95-0` | `PubChem CID 92044505` | `CHEMBL3967849`.
- **Commercial / Clinical Access:** **Not OTC and not an approved/cheap generic.** Tinlarebant is an unapproved Phase 3 investigational asset (Belite Bio). It is purchasable strictly as a preclinical research reagent from specialty chemical suppliers (e.g., MedChemExpress, Selleck) for biochemical counter-screening.

### 5. Decision & Gate Criteria
`DOWNGRADE_RISK` is warranted because on-target RBP4 visual toxicity at `5 mg/day` prevents dose escalation, unbound `Cmax` is unverified, and ROCK2 engagement is wholly unsubstantiated. If this scaffold is ever reconsidered, the mandatory inexpensive gate before any further compute is a wet-lab **ROCK2 enzymatic `IC50` assay** (demonstrating `<10 nM` potency) paired with a **hERG patch-clamp `IC50`** check.