<!-- task_key=evidence_refresh:otc:licorice_flavonoid_oil_glabridin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day Living-Evidence Refresh: Licorice Flavonoid Oil (Glabridin)

**Verdict: CONFIRMED (Tier 3 retained)**  
Pre-fetched PubMed results returned HTTP 429; a live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) search covering 2024–2027 plus regulatory checks (EFSA, FDA) was completed directly.

### 1. Baseline Evidence Check
Current Tier 3 status rests on small, primarily Japanese RCTs of standardized licorice flavonoid oil (LFO, 300–900 mg/day):
- **Mobility/body composition in older adults:** PMID 32162239 (16 wk, n = 73 women aged 59–85 y, 300 mg/day + exercise) improved one-leg standing time (p = 0.03), BMI (p = 0.01), and body fat % (p = 0.03), with no change in 10-m walking speed; PMID 27643690 (16 wk, n = 50 knee-OA rehab adults aged 54–90 y, 300 mg/day) increased trunk muscle mass (+0.38 kg, p = 0.02; vs placebo p < 0.01) and suppressed body fat % (p = 0.03).
- **Adiposity & null Western data:** PMID 24345587 (8 wk, n = 84 overweight adults) showed total body fat reductions; PMID 21310080 (dual 8-wk RCT) found no statistically significant between-group differences vs placebo.
- **Safety/PK foundation:** PMID 17634165 (300–1200 mg/day human PK/safety), PMID 29433679 (2018 meta-analysis/TSA), PMID 18448224 (90-day rat toxicity), and PMID 36649475 (rat hepatic first-pass metabolism).

### 2. Newly Verified 2024–2026 PubMed Evidence
No new standalone human RCTs of OTC LFO for aging, sarcopenia, balance, or visceral fat were identified. Four new PMIDs warrant watch-list tracking:

1. **Blood-pressure meta-analysis separating GA vs flavonoids (PMID 39519602, *Nutrients*, Nov 2024, doi:10.3390/nu16213768):** Systematic review/meta-analysis of 8 RCTs (n = 541). Glycyrrhizic acid (GA)-dominated licorice raised SBP (WMD +3.48 mmHg, 95% CI 2.74–4.21, p < 0.001) and DBP (+1.27 mmHg, 0.76–1.78, p < 0.001), whereas licorice-flavonoid (LF)-dominated interventions had no significant effect (SBP +0.58 mmHg, −1.15–2.31, p = 0.511; DBP +0.17 mmHg, −1.53–1.88, p = 0.843). Directly reinforces the cardiovascular safety distinction between GA-free LFO and whole licorice.
2. **Whole liquorice confectionery crossover trial (PMID 42771606, *PLoS One*, 2026, doi:10.1371/journal.pone.0358710):** Secondary analysis of a 2×2 crossover RCT (n = 28 healthy young adults, 2-week periods; 0.25 ± 0.14 µg glabridin/mg). No effect on HbA1c, glucose, lipids, calcium, or PTH; only attenuated hsCRP increase (+32.5% vs +311.5%, p = 0.045). Confirms whole liquorice is not a viable metabolic vehicle for glabridin given GA hypertensive risk.
3. **Synthetic analog vutiglabridin PK/safety (PMID 41085056, *Br J Clin Pharmacol*, Mar 2026, doi:10.1002/bcp.70311):** Two 14-day fed RCTs (480 or 720 mg/day) in healthy Korean females and obese subjects showed good tolerability and altered obese PK (steady-state Cmax +9–13%, AUC −17–19%), supporting Phase II trials. Because vutiglabridin is a synthetic Rx derivative—not OTC LFO—it does not upgrade LFO's tier.
4. **Glabrene impurity QC signal (PMID 39201673, *Int J Mol Sci*, Aug 2024, doi:10.3390/ijms25168985):** Identified glabrene as a toxic impurity in industrial glabridin raw material (90–98% purity); zebrafish larvae showed developmental/neural toxicity (LC10 2.8 µM). Preclinical QC signal only—not a human safety alert.

*Other screened 2024–2026 records (excluded from `new_pmids` cap):* PMID 38436494 (2024 vutiglabridin 480 mg food-effect PK: high-fat meal AUC GMR 3.00), PMID 39929150 (2025 GutGard® Phase III RCT, n = 200, GER symptoms—different indication/extract), PMID 39080737 (2024 crude licorice extract 1.5 g/day in PCOS, n = 66—not LFO), and PMID 42457940 (2026 mouse vutiglabridin + GLP-1 RA study—preclinical).

### 3. Regulatory & Safety Status
No 2024–2026 EFSA safety alerts, Novel Food withdrawals, or FDA recalls were identified for Glavonoid® / deglycyrrhizinated LFO.

### 4. Rationale
Human evidence for OTC LFO remains limited to modest, heterogeneous RCTs without new independent replications for aging or body composition; safety for GA-free flavonoid fractions is strengthened by PMID 39519602. Retaining **Tier 3 (`CONFIRMED`)** is appropriate.

```json
{
  "new_pmids": [
    "39519602",
    "42771606",
    "41085056",
    "39201673"
  ]
}
```