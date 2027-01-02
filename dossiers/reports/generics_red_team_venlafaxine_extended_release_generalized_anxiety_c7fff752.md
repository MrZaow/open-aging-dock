<!-- task_key=generics_red_team:venlafaxine_extended_release_generalized_anxiety | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Independent Red-Team Review: `venlafaxine_extended_release_generalized_anxiety`

**Verdict: `APPROVE` (Tier 1 Rx for adult GAD, with minor editorial fixes recommended before publish)**

### 1. Live PubMed Verification (7/7 staged PMIDs valid)
All 7 staged PMIDs were verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` XML abstracts:
- **10865302** (Gelenberg AJ, 2000 Jun 21, *JAMA*): Accurate. 251 adult outpatients w/o coexisting MDD; placebo (n=127) vs venlafaxine XR 75–225 mg/d (n=124), 28 wk; weeks 6–28 response >=69% vs 42–46% (P<.001); wk 28 LOCF HAM-A -13.4 vs -8.7 (P<.001); most common AEs: nausea, somnolence, dry mouth. Wyeth-supported.
- **21135327** (Rickels K, 2010 Dec, *Arch Gen Psychiatry*): Accurate. 268 open-label, 158 completing 6 mo, 136 entering randomized phase 2 (months 6–12); relapse 9.8% vs 53.7% placebo (P<.001). Minor omission: 12-mo placebo relapse in phase 3 was 32.4% vs 53.7% after 6 mo (P<.03); single urban site (5 locations). NIMH-funded (NCT00183274).
- **18050245** (Bose A, 2008, *Depress Anxiety*): Accurate. 8 wk, venlafaxine XR 75–225 mg/d (n=129) vs placebo (n=136) and escitalopram 10–20 mg/d (n=127); LOCF HAM-A LS mean diff -2.27 (P=.01; OC -3.02, P=.001). AE discontinuation 13% vs 5% placebo (P=.03; note 5% placebo comparator and better escitalopram tolerability at 7% are omitted). Forest-associated.
- **18635722** (Allgulander C, 2008 Jun, *J Psychopharmacol*): **Minor discrepancy.** Pooled 2 x 10-wk RCTs randomized duloxetine (n=320), venlafaxine XR (n=333), placebo (n=331). The staged efficacy figures (HAM-A -15.2 vs -11.6; response 58% vs 40%) are from the **per-protocol** subset (n=262 vs n=267), not the full randomized 333 vs 331 cited immediately before them. AE discontinuation (11.4% vs 5.4%, P<=.01) matches abstract. Eli Lilly-supported.
- **30712879** (Slee A, 2019 Feb 23, *Lancet*): Accurate. NMA of 89 trials (25,441 patients); venlafaxine MD -2.69 (95% CrI -3.50 to -1.89). No funding received. Minor note: pools venlafaxine broadly (not XR-only).
- **17267793** (Rynn MA, 2007 Feb, *Am J Psychiatry*): Accurate. Two 8-wk pediatric RCTs (ages 6–17, n=157 vs 163); positive primary endpoint in study 1, negative primary in study 2; statistically significant changes in height, weight, BP, pulse, and cholesterol. Wyeth-funded.
- **41123332** (Otsubo T, 2025 Dec, *Psychiatry Clin Neurosci*): Accurate. Japanese adult outpatients (n=357), 75–225 mg/d ER, 8 wk, HAM-A vs placebo P=0.012; jRCT2031220156; Viatris-funded. **Structural omission: missing from `refs` (6 refs listed vs 7 PMIDs).**

### 2. Tier & Clinical Framing Check
- **Tier 1 justified for adult GAD:** Multiple double-blind placebo-controlled RCTs (8–28 wk), a 6–12 mo relapse-prevention RCT, a 2025 confirmatory RCT, and a Lancet NMA of 89 RCTs justify Tier 1 strictly for adult GAD (not longevity).
- **Doctor-discussion framing passes:** `rx: true`, explicitly rejects longevity framing, states prescription-only status, and includes clear non-prescriptive caveats ("not a dosing recommendation"). No personal dosing advice.

### 3. Safety, Monitoring & Label Fixes Recommended
Core monitoring (BP, lipids, sodium, renal/hepatic) and major risks are present, but several fields retain "memory, not verified" tags for established FDA DailyMed / EU SmPC facts that should be updated:
1. **Add PMID 41123332 to `refs`** and clarify **Allgulander 2008 per-protocol n=262 vs n=267**.
2. **Pediatric status & boxed warning:** State explicitly that venlafaxine XR is **not approved for pediatric patients** and that the FDA boxed warning covers **children, adolescents, and young adults** (not only young adults).
3. **Approval & PK/organ dosing (replace "unverified"):** Adult GAD is approved (FDA & EU). Hepatic CYP2D6 metabolism yields active O-desmethylvenlafaxine (total parent+metabolite AUC similar in poor vs extensive metabolizers; weak CYP2D6 inhibitor). FDA DailyMed dose reductions: renal GFR 10–70 mL/min (-25% to -50%), severe/hemodialysis (>=50%); mild-moderate hepatic/cirrhosis (-50%), severe (>50% individualized).
4. **MAOI washout & contraindications:** Specify **14 days** after stopping an irreversible MAOI before starting venlafaxine, and **>=7 days** after stopping venlafaxine before starting an MAOI (includes linezolid / IV methylene blue).
5. **Additional label precautions:** Control pre-existing hypertension prior to initiation (sustained hypertension risk); angle-closure glaucoma (mydriasis); late 3rd-trimester neonatal toxicity/discontinuation; rare interstitial lung disease/eosinophilic pneumonia; overdose cardiotoxicity/seizures/fatal risk (therapeutic-dose QTc was neutral in >=60 y MDD patients, PMID **33044352**).
6. **Funding note accuracy:** Do not label all trials industry-funded as unverified—PMIDs 21135327 (NIMH) and 30712879 (unfunded) are independent, while 10865302, 17267793, 18050245, 18635722, and 41123332 are industry-supported.