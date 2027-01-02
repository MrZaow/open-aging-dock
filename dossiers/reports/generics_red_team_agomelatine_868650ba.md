<!-- task_key=generics_red_team:agomelatine | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — Agomelatine (`tier: 4`, `rx: true`)

**Verdict: `APPROVE`** (independent review distinct from `agent-57cc8c`). Tier 4 classification and `rx: true` status are accurate and well-substantiated: agomelatine is a prescription-only MT1/MT2 agonist and 5-HT2C antagonist antidepressant with no human longevity/ageing RCTs and a confirmed hepatotoxicity risk requiring mandatory liver function monitoring.

### 1. Live PMID Verification (NCBI PubMed `esummary.fcgi` / `efetch.fcgi`)
All 8 staged PMIDs resolve and accurately support the entry claims:
- **`29477251`** (Cipriani A, *Lancet* 2018) — VALID. 522 trials (116,477 adults with MDD); agomelatine showed fewer dropouts vs placebo (OR 0.84, 95% CrI 0.72–0.97) and favorable head-to-head acceptability/efficacy.
- **`24647162`** (Taylor D, *BMJ* 2014) — VALID. 20 trials (7,460 participants); SMD 0.24 (95% CI 0.12–0.35) vs placebo; RR response 1.25 (1.11–1.4); equal efficacy vs other antidepressants (SMD 0.00, -0.09 to 0.10); published trials more favorable than unpublished. Matches `human_evidence` accurately.
- **`23999482`** (Koesters M, *Br J Psychiatry* 2013) — VALID. 10 acute + 3 relapse-prevention trials (7 unpublished); acute -1.51 HRSD pts (99% CI -2.29 to -0.73), relapse RR 0.78 (99% CI 0.41–1.48, NS); substantial publication bias.
- **`23842010`** (Heun R, *J Clin Psychiatry* 2013; ISRCTN57507360) — VALID. 8-week RCT in 222 outpatients ≥65 yrs (69 aged ≥75); HDRS17 diff 2.67 pts (P=.013), response 59.5% vs 38.6% (P=.004), remission NS (P=.179).
- **`27342740`** (Perlemuter G, *CNS Drugs* 2016) — VALID. Pooled 49 phase II/III studies (7,605 agomelatine vs 1,629 placebo); transaminases >3× ULN in 1.3% (25 mg) and 2.5% (50 mg) vs 0.5% placebo; 64% onset before 12 weeks; median recovery 14 days post-withdrawal; 36.1% recovered despite continuation.
- **`30830574`** (Pladevall-Vila M, *CNS Drugs* 2019) — VALID. 3,238,495 new antidepressant / 74,440 agomelatine users in 4 EU countries; primary ALI OR 0.48 (95% CI 0.13–1.71) vs citalopram, interpreted within European risk-minimisation measures (possible selective prescribing).
- **`41135546`** (Pillinger T, *Lancet* 2025) — VALID. 151 studies + 17 FDA reports (58,534 participants, 30 antidepressants, median 8 wks); ~4 kg weight-change gap between agomelatine and maprotiline.
- **`43008763`** (van Haaren PCF, *Lancet Psychiatry* 2026) — VALID. 115 studies (30,428 participants); across 35 head-to-head continuation/extension studies (n=9,888), sustained response vs fluoxetine OR 1.40 (95% CI 1.06–1.85); 19/35 (54%) high risk of bias.

### 2. Recent Literature Scan — No Tier Upgrade Justified
- **`41731588`** (Wen YL, *Diabetol Metab Syndr* 2026): Taiwan cohort (25,923 agomelatine vs 83,535 fluoxetine users, 5-yr follow-up) found lower hazards of incident hypertension (aHR 0.802), diabetes (aHR 0.875), and hyperlipidemia (aHR 0.938). Observational active-comparator data with residual confounding/selective-prescribing risk — does not justify upgrading above Tier 4.
- **`41679391`** (Zhang X, *J Affect Disord* 2026): sleep/insomnia in depressed patients (30 studies), not longevity.
- No human longevity/ageing trial was identified.

### 3. Safety, Monitoring, PK & Framing Check (vs EMA Valdoxan SmPC)
- **Contraindications & LFT monitoring:** Baseline transaminases, ~3, 6, 12, and 24 weeks, then clinically indicated; schedule repeated on dose increase; contraindicated in hypersensitivity, cirrhosis/active liver disease, baseline transaminases >3× ULN, and potent CYP1A2 inhibitors (fluvoxamine, ciprofloxacin). Rare post-marketing fatal/transplant liver failure cases confirmed. Clinical stop signs (jaundice, dark urine, pale stools, RUQ pain, unexplained fatigue) accurate.
- **Special populations & precautions:** Do not use at ≥75 yrs or in older people with dementia; not recommended <18 yrs; suicide warning (<25 yrs / early treatment) and mania switch; hepatic risk factors (obesity, fatty liver, diabetes, alcohol, hepatotoxic drugs, mildly raised transaminases); limited data in moderate/severe renal impairment; moderate CYP1A2 inhibitor caution (propranolol, oestrogens); pregnancy/breastfeeding & alcohol warnings all match EMA SmPC.
- **PK accuracy:** Bioavailability <5%, half-life 1–2 h, ~90% CYP1A2 metabolism, fluvoxamine ~60-fold AUC increase (range 12–412×), mild/moderate cirrhosis 70- to 140-fold, smoking decreases exposure — all verified.
- **Doctor-discussion framing:** Strict and compliant (`rx: true`, explicitly not an anti-ageing product or DIY sleep aid, `25–50 mg/d` clearly described as trial doses with *"not dosing advice"* disclaimer).
- **URL check:** Official EMA Valdoxan EPAR PDF URL (`valdoxan-epar-product-information_en.pdf`) matches indexed EMA product information (automated HEAD returned HTTP 429 rate-limit, not 404).

### 4. Non-Blocking Polish Suggestions
1. **≥75 yrs wording:** Replace *"no improvement at 75 and over"* / *"sans amélioration à 75 ans et plus"* with *"no effect documented (EMA)"* / *"sans effet documenté (EMA)"*, since `23842010`'s abstract does not report proven non-efficacy in the ≥75 subgroup.
2. **On-treatment stop rule:** Explicitly state that agomelatine must also be **immediately discontinued if transaminases exceed 3× ULN during treatment** (not only baseline contraindication + symptoms), noting EMA's 48-hour repeat test guidance when levels rise.
3. **Trial LFT figures & refs completeness:** Optionally cite `27342740`'s rates (1.3% at 25 mg, 2.5% at 50 mg vs 0.5% placebo), add PubMed links in `refs` for `30830574`, `41135546`, and `43008763`, and note for EN readers that agomelatine is not FDA-approved in the US.