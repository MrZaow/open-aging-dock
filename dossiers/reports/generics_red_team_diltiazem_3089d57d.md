<!-- task_key=generics_red_team:diltiazem | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

# Red-Team Review: `diltiazem` (Tier 4, Rx)

## Verdict: `REJECT` (Revision Required — Retain Tier 4)

All 5 staged PMIDs are valid, every quoted trial statistic matches its PubMed abstract, the Tier 4 / `rx: true` classification is appropriate, and clinical framing is strictly doctor-discussion-only with no personal dosing advice. However, **this draft must NOT be published verbatim** because four user-facing fields (`safety_fr`, `safety_en`, `pk_liver_fr`, `pk_liver_en`) contain literal unfinished `(mémoire, non vérifié)` placeholders and omit mandatory official-label **contraindications, hepatic/renal blood-test monitoring, CYP3A4 drug interactions, and cirrhosis pharmacokinetics**. Reject for revision (do not drop the compound from Tier 4).

## 1. PMID & Data Audit (5/5 Verified Live via PubMed `esummary`/`efetch`)

- **PMID `10972367`** (NORDIL, *Lancet* 2000 Jul 29) — **PASS.** Prospective randomised open blinded-endpoint trial, N=10,881 (ages 50–74). Primary endpoint: 403 vs 400 events (RR 1.00; 95% CI 0.87–1.15; p=0.97). Stroke RR 0.80 (0.65–0.99; p=0.04); MI RR 1.16 (0.94–1.44; p=0.17, NS).
- **PMID `10832825`** (INTERCEPT, *Lancet* 2000 May 20) — **PASS.** Double-blind RCT, N=874 post-thrombolysis without CHF, 300 mg once daily up to 6 months. Primary endpoint not met (HR 0.79; 95% CI 0.61–1.02; p=0.07); revascularisations HR 0.61 (0.39–0.96). *Minor note:* draft wisely avoids the abstract's internally inconsistent "42%" text. Add that CHF patients were excluded.
- **PMID `2899840`** (MDPIT, *N Engl J Med* 1988 Aug 18) — **PASS.** N=2,466 post-MI (1,234 diltiazem 240 mg/d vs 1,232 placebo). Total mortality 167 vs 166. Pulmonary congestion subgroup (n=490): HR 1.41 (1.01–1.96); no congestion (n=1,909): HR 0.77 (0.61–0.98).
- **PMID `1984898`** (MDPIT CHF, *Circulation* 1991 Jan) — **PASS.** Baseline EF <0.40: late CHF 21% (61/297) vs 12% (39/326), p=0.004.
- **PMID `8417382`** (Heart transplant, *N Engl J Med* 1993 Jan 21) — **PASS with nuance.** N=106 randomized (52 vs 54), but the coronary diameter analysis covers only **57 patients** with all three angiograms (no-CCB 2.41→2.19→2.22 mm vs diltiazem 2.32→2.32→2.36 mm; p<0.001). Clarify `n=57/106` in `human_evidence`.
- **Longevity gap confirmed:** PubMed search returned no human longevity, lifespan, or healthspan RCT for diltiazem (only an in vitro PBMC study, PMID `19102517`, *Drugs Aging* 2009).

## 2. Clinical Framing & Tier Check

- **Tier 4 / `rx: true`:** Appropriate. Do NOT move to Tier 2 or Tier 3.
- **No personal dosing advice:** `dose_form` strictly describes historical trial regimens and defers all decisions to a doctor. Off-label longevity status is stated clearly.

## 3. Missing Official-Label Safety, Monitoring & PK Data

Verified against openFDA oral diltiazem hydrochloride ER capsule label (`set_id`: `0089fc7a-a7aa-4873-b699-39a1b21616ca`, effective `2025-08-20`):

- **Contraindications:** (1) sick sinus syndrome without a functioning ventricular pacemaker; (2) 2nd- or 3rd-degree AV block without pacemaker; (3) hypotension (SBP <90 mm Hg); (4) hypersensitivity; (5) acute MI with X-ray-documented pulmonary congestion on admission.
- **Blood-test & clinical monitoring:** Label mandates **regular monitoring of hepatic and renal function lab parameters**. Mild transient transaminase elevations occur; rare acute hepatic injury (elevated ALP, LDH, AST/ALT, bilirubin) typically appears **1–8 weeks** after initiation and resolves upon discontinuation. Also monitor HR/BP/conduction (2nd/3rd-degree AV block: 13/3,290 = 0.40%; bradycardia; hypotension; worsening CHF), plus drug levels/toxicity with co-prescribed narrow-index drugs.
- **Pharmacokinetics & organ impairment:** Extensive hepatic first-pass metabolism; oral bioavailability ~40%; 70–80% protein binding; only 2–4% excreted unchanged in urine. ER capsule apparent half-life 5–8 h (IV total radioactivity ~20 h vs 2–5 h for parent). Non-linear PK (120→240 mg ER: 2.7× AUC; 240→360 mg: 1.6× AUC). **Cirrhosis:** prolonged half-life and **+69% bioavailability**. Severe renal impairment (n=9): no PK difference vs normal. Avoid alcohol with ER capsules (increased in vitro release rate).
- **CYP3A4 & cardiac interactions (high relevance to older/longevity cohorts):** Substrate and inhibitor of **CYP3A4**. **Statins:** simvastatin AUC **5×** (simulated 8–9× at 480 mg/d; FDA limit: simvastatin ≤10 mg/d and diltiazem ≤240 mg/d if co-used); lovastatin AUC/Cmax 3–4×; pravastatin unchanged. **Ivabradine:** avoid. **Beta-blockers/digoxin/clonidine:** additive AV block/bradycardia (propranolol bioavailability +50%; digoxin +~20%). **Rifampin:** avoid (undetectable diltiazem). **Cyclosporine:** 15–48% dose reduction. **Midazolam/triazolam:** AUC 3–4×. **Carbamazepine:** +40–72%. **Cimetidine:** AUC +53%, Cmax +58%. **Quinidine:** AUC +51%. Verified PubMed interaction refs: PMID `42078216` (*Cureus* 2026, Paxlovid + diltiazem/metoprolol/ranolazine bradycardia), PMID `30893910` (*Pharmaceutics* 2019, rivaroxaban), PMID `35132677` (*Br J Clin Pharmacol* 2022, DOAC meta-analysis).

## 4. Required Revisions to Approve

Replace all four `(mémoire, non vérifié)` blocks with the verified label contraindications, LFT/renal/ECG monitoring, PK/cirrhosis, and CYP3A4/simvastatin/conduction interaction summaries (referencing the local official SmPC/notice for final prescribing details), add the `n=57/106` note on PMID `8417382` and CHF exclusion on `10832825`, keep Tier 4 / `rx: true`, and resubmit.