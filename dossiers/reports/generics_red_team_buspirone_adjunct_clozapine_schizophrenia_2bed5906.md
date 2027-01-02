<!-- task_key=generics_red_team:buspirone_adjunct_clozapine_schizophrenia | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: REJECT (for revision and re-staging)

**Candidate:** `buspirone_adjunct_clozapine_schizophrenia` (proposed Tier 4, `rx: true`, category `brain`).  
**Independence:** Independent review executed separately from `exclude_node` (`agent-57cc8c`).

The underlying topic, doctor-discussion framing, and all cited PMIDs are legitimate. However, **this staged entry is not publication-ready** because both `safety` and `pk_liver` explicitly rely on literal unverified placeholders (`"mémoire, non vérifié"` / `"from memory, not verified here"`), omit major labeled contraindications and pharmacokinetic limits for buspirone, and omit core clozapine boxed-warning monitoring.

---

### 1. Live PMID Verification (NCBI `esummary.fcgi` + Europe PMC Abstracts)

All **5** staged PMIDs plus **1** unindexed prose PMID are **valid** (zero hallucinations):

- **PMID 41992539** — Xia Y et al. (2026 Aug), *Br J Clin Pharmacol*, pp. 2777–2787 (*Dose effect of buspirone combined with clozapine on cognitive function in patients with schizophrenia*). Abstract confirms n=46, 3 groups (clozapine monotherapy control, +5 mg buspirone, +10 mg buspirone), total PANSS at week 4 (d=0.68 and 0.82), positive/negative gains in group 2 (d=0.68, 0.85), general symptoms at week 8, group × time partial η²=0.15, immediate memory (d>0.5) and visuospatial/constructional (d>0.45) at week 8, and language (d>0.5) at week 12. **Gaps to fix:** staged text omits week 8/12 timepoints and positive/negative/language findings, and fails to note that the abstract specifies **no placebo/blinding, no dosing frequency** (e.g., once vs twice daily), **no clozapine serum levels**, and **no adverse-event data**.
- **PMID 29174529** — Zheng W et al. (2018 Jan), *Eur Neuropsychopharmacol*, pp. 149–158. Confirms 7 double-blind placebo-controlled RCTs (n=368; 6 buspirone, 1 tandospirone); buspirone-only total psychopathology SMD -1.03 (95% CI -1.91 to -0.15, P=0.02; **I²=92%**), lost after removing 2 outliers and in **10 of 12 subgroup analyses**; no efficacy on psychotic symptoms; EPS SMD -0.51 (I²=0%); discontinuation RR 1.06 (95% CI 0.54–2.07). **Gaps to fix:** omit high heterogeneity (I²=92%), 10/12 failed subgroups, and that studies pooled azapirones added to *antipsychotics generally*, not clozapine alone.
- **PMID 36721972** — Yamada R et al. (2023 Apr 17), *Int J Neuropsychopharmacol*, pp. 249–258. Confirms 7 RCTs (n=435; buspirone/tandospirone): overall SMD -1.13 (-1.98 to -0.27), positive -0.72 (-1.31 to -0.12), attention/processing speed +0.37 (0.12–0.61). **Gaps to fix:** omits non-significant negative-symptom pooled result (SMD -0.93, 95% CI -1.90 to 0.04) and pooled non-clozapine context.
- **PMID 18707769** — Meltzer HY & Sumiyoshi T (2008), *Behav Brain Res* (review, pp. 98–102). Verified.
- **PMID 23757185** — Celada P et al. (2013), *CNS Drugs* (review, pp. 703–716). Verified; notably highlights that clozapine itself acts as a functional 5-HT1A agonist in PFC in vivo.
- **PMID 9326836** — Good MI (1997 Oct), *Am J Psychiatry* 154(10):1472–1473 (*Lethal interaction of clozapine and buspirone?*, Letter/Case Report, no abstract). Valid PMID, **missing from `pmids`/`refs`**. Reports acute potentially lethal GI bleeding, marked hyperglycemia, and systemic acidosis in a 33-year-old man after buspirone was added to clozapine.

---

### 2. Blocking Safety, Monitoring & PK Deficiencies

1. **Unverified placeholders in production fields:** Both `safety_fr/en` and `pk_liver_fr/en` contain literal `"from memory, not verified here"` disclaimers. Replace with verified regulatory labeling before approval.
2. **Missing buspirone contraindications & interactions (FDA label):**
   - **MAOIs** (including linezolid and IV methylene blue): contraindicated (hypertensive reactions); **≥14-day washout** required.
   - **Hypersensitivity** and risk of **serotonin syndrome** with serotonergic co-medications.
   - **CYP3A4**: buspirone undergoes extensive CYP3A4 metabolism; strong inhibitors (e.g., ketoconazole, itraconazole, clarithromycin) and **grapefruit juice** markedly increase exposure; strong inducers (e.g., rifampin, carbamazepine) lower exposure.
   - **Organ impairment**: **not recommended in severe hepatic or severe renal impairment** (steady-state AUC increases up to **~13-fold** in hepatic impairment and **~4-fold** in renal impairment, CrCl 10–70 mL/min/1.73 m²).
3. **Incomplete clozapine Boxed-Warning monitoring:** Current text names only ANC and lipids/HbA1c. Must also cover:
   - **Myocarditis / cardiomyopathy** (peak weeks 4–8; early symptoms, CRP/troponin monitoring).
   - **Dose-dependent seizures** (notably above 600 mg/day or elevated plasma levels).
   - **Orthostatic hypotension, bradycardia, syncope** (especially on initiation/titration).
   - **Severe constipation / GI hypomotility** (obstruction/ischemia risk; notable alongside the GI event in PMID 9326836).
   - **Clozapine PK:** primarily **CYP1A2** (with secondary CYP3A4, CYP2C19, CYP2D6), explaining theoretical CYP3A4 overlap without proven universal toxicity; note FDA ended the centralized Clozapine REMS portal while keeping ANC monitoring guidance (weekly × 6 mo, biweekly 6–12 mo, monthly thereafter) and Boxed Warnings intact.

---

### 3. Clinical Framing Check (PASS)

Doctor-discussion framing is strictly appropriate: `rx: true`, `tier: 4`, explicit non-self-medication warning, no personal dosing recommendations, and trial doses framed strictly as observed regimens. Note: once rewritten with verified safety/PK fields, missing `pmids`/`refs` entry for `9326836`, and tightened evidence caveats, this entry can be re-submitted for Tier 4 approval. (Do **not** downgrade to Tier 2/3, which would be inappropriate for weak off-label Rx schizophrenia augmentation.)