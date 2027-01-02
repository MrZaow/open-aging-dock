<!-- task_key=generics_red_team:pramipexole | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## OpenAgingLab Red-Team Review — `pramipexole` (Tier 4, Rx)

**Verdict: `APPROVE`** (non-blocking refinements listed below)

### 1. Tiering & Clinical Framing
- **Tier 4 / `rx: true`**: Appropriate. Pramipexole is a prescription-only non-ergot dopamine agonist with no human longevity trials identified and substantial neuropsychiatric, sleep, behavioral, withdrawal, and cardiovascular risks. No basis for downgrading to Tier 2 or Tier 3.
- **No personal dosing advice / strict doctor framing**: Pass. Both FR and EN texts explicitly state `"Not a longevity drug"`, `"No indication for a healthy person"`, `"Regimens observed in trials (not advice)"`, `"Discuss with a doctor"`, and `"do not stop on your own"`.

### 2. PMID Verification (NCBI PubMed `esummary` + `efetch`)
All **8/8 staged PMIDs** resolve validly and match their stated claims:
- **PMID 15262734** (*Arch Neurol* 2004; CALM-PD, n=301, 4 y): Verified — abstract reports 0.5 mg TID initiation with 10-week escalation, less dyskinesia vs levodopa (24.5% vs 54%, P<.001), weaker total UPDRS improvement (-3.2 vs +2.0, P=.003), higher somnolence (36% vs 21%) and edema (42% vs 15%). *Note:* abstract starting dose (1.5 mg/day) exceeds the FDA label's 0.125 mg TID titration start; acceptable as labeled "not advice".
- **PMID 23726851** (*Lancet Neurol* 2013; PROUD, NCT00321854, n=535, 15 mo, 1.5 mg/day): Verified — no disease-modifying effect (UPDRS diff -0.4 pts, p=0.65; SPECT binding p=0.84).
- **PMID 40602411** (*Lancet Psychiatry* 2025; PAX-D, n=151, target 2.5 mg/day): Verified — greater QIDS-SR16 reduction at week 12 (-6.4 vs -2.4; diff -3.91, p<0.0001) and AE discontinuations 20% (15/75) vs 5% (4/75).
- **PMID 39324694** (*J Clin Sleep Med* 2025; AASM RLS/PLMD guideline): Verified — valid guideline, **see omission below**.
- **PMID 29925549** (*Neurology* 2018; Corvol, NCT01564992, n=411): Verified — 5-year cumulative ICD incidence 46.1% (51.5% DA ever-users vs 12.4% never-users; PR 4.23), dose- and duration-dependent, improving after discontinuation.
- **PMID 10371546** (*Neurology* 1999; Frucht): Verified — 8 PD patients on pramipexole fell asleep driving (5 without warning); ceased after stopping.
- **PMID 26585874** (*CNS Drugs* 2015; Tran): Verified — moderate observational evidence for heart failure signal with pramipexole (IRR 1.40–1.81); strong valvular risk is for ergot DAs.
- **PMID 40846158** (*J Affect Disord* 2026; Wei, 12 RCTs, n=772): Verified — depression efficacy similar to antidepressants in PD (SMD -0.14, p=0.45), better motor score (SMD -0.44, p=0.03).

### 3. DailyMed US Label & PK Verification
Checked Strides SPL XML (`setid=fb2260d6-204c-4d25-a331-0f8340d83a6e`). Every cited safety and PK item is accurately represented:
- **Section 4 Contraindications**: Literally reads `"None"` — staged phrasing (`"The US label read lists no contraindication"`) is exact.
- **Warnings & postmarketing** (5.1–5.11, 6.2, 7.1, 8.1–8.6): Sleep attacks, orthostatic hypotension, ICDs, hallucinations (9% vs 2.6% early PD; 16.5% vs 3.8% advanced PD; 6.8× placebo >65 y in early PD; avoid in major psychotic disorder), dyskinesia, postural deformity, renal/dialysis caution, single-case rhabdomyolysis (CPK 10,631 IU/L), albino rat retinal pathology (inconclusive human open-label study), NMS-like hyperpyrexia/confusion on abrupt stop, DAWS, possible fibrotic complications (postmarketing), RLS rebound (10% vs 2% in 26-wk trial), HF, SIADH, syncope, priapism, neuroleptics/metoclopramide, alcohol/sedatives, pregnancy/lactation/pediatric statements — all verified.
- **PK (12.3)**: ~90% urinary recovery almost unchanged, tubular secretion (~400 mL/min, organic cation transporter; cimetidine +50% AUC/+40% t½; other OCT drugs ~20% lower CL), t½ ~8 h young / ~12 h elderly (~8.5 h in Sec 8.5), hepatic impairment unstudied with no major effect expected. All verified.

### 4. Non-Blocking Refinements Recommended
1. **EU/EMA contraindication gap**: For a French-facing atlas, note that the **EMA SmPC (Sifrol) Sec 4.3 explicitly contraindicates hypersensitivity** to pramipexole or excipients (unlike the US label's `"None"`).
2. **AASM 2025 RLS stance (PMID 39324694)**: Explicitly state that AASM 2025 issues a **conditional recommendation *against* standard use of pramipexole** in adults with RLS (moderate certainty), mainly due to augmentation risk; alpha-2-delta ligands and IV iron carry strong recommendations.
3. **Blood-test monitoring specificity**: Beyond `"monitor kidney function"`, add concrete clinician-discussion items: CrCl/eGFR for dose adjustment (Table 2 thresholds: 30–50, 15–<30, <15 mL/min/dialysis), serum sodium if SIADH suspected, CK if unexplained muscle pain/weakness, and morning ferritin/transferrin saturation during RLS evaluation (PMID 39324694).
4. **Salt vs base labeling**: Note that US labels state dihydrochloride monohydrate **salt** (0.125 mg) whereas EU labels often display **base** (0.088 mg eq.).
5. **Reference hygiene & recent pharmacovigilance**: `10371546`, `26585874`, and `40846158` appear in `pmids` without `refs` entries (and `40846158` is omitted from `human_evidence`). Optional newer context verified on PubMed: **PMID 42979628** (*Psychopharmacol Bull* 2026, FAERS n=5,959: higher ICD reporting vs ropinirole/rotigotine) and **PMID 42968356** (*Birth Defects Res* 2026, TERAFAR n=11 pregnancies: no major malformations, consistent with limited data).