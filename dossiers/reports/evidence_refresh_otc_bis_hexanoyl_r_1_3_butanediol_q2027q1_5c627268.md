<!-- task_key=evidence_refresh:otc:bis_hexanoyl_r_1_3_butanediol:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed searches through 2027-01-02 returned **only 8 articles ever indexed** for `bis-hexanoyl-(R)-1,3-butanediol` / `BH-BD` (C6 ketone diester), all 8 of which are already captured in `current_pmids` (`34208742`, `40102665`, `37427402`, `35512774`, `36278841`, `33212214`, `33621607`, `33611970`). ClinicalTrials.gov likewise lists only completed safety trial `NCT04707989` (`34208742`) and no active or newly registered BH-BD trials. No new direct BH-BD human RCT, meta-analysis, or BH-BD-specific safety alert has appeared since `40102665` (March 2025).

### Triage of Pre-Fetched 2024–2026 PubMed Records

None of the 8 pre-fetched records tested BH-BD directly, so `new_pmids` is intentionally left empty (`[]`) to avoid chemically conflating the C6 diester (BH-BD) with related compounds:

- **Cardiac systematic review (`43256141`, *Rev Cardiovasc Med*, Dec 2026):** Reviewed 4 crossover RCTs (n=64) of exogenous ketones in stable chronic HFrEF (CO +0.3 to 2.3 L/min; LVEF +2–8%). Full-text inspection (`PMC13918490`) confirms **zero BH-BD trials** were included; it complements, but does not upgrade, the acute healthy-adult BH-BD cardiac MRI trial already cited (`40102665`, 50 g BH-BD, n=11 vs 10 placebo; R-BHB 2.1 mM, CO +31%, MBF +29%).
- **Sister C8 diester BO-BD (`43264316`, *Front Nutr*, 2026):** SPARK interim pilot (NCT07227363) in PMOS used Qitone **bis-octanoyl-(R)-1,3-butanediol (BO-BD)**, not BH-BD.
- **Free (R)-1,3-butanediol (`43248543`, *J Nutr Metab*, 2026; `42852530`, *Eur J Sport Sci*, Nov 2026):** BiKe cycling study and Absa Cape Epic MTB trial (no fatigue/recovery benefit) used free R-1,3-butanediol, not BH-BD.
- **Lactate-ketone ester LaKe (`43119525`, *Am J Clin Nutr*, Dec 2026):** 28-day crossover (n=10) tested `(R)-1,3-butanediol (S)-lactate` ester, a distinct molecule.
- **Excluded off-topic hits:** `43019908` (marine ecotoxicology), `43012999` (chemical CO2 conversion), and `42892483` (*Streptomyces* biomanufacturing).

### Expanded Class & Backbone Evidence (Verified via PubMed/PMC)

- **Cognition meta-analysis (`42063954`, *Front Nutr*, 2026):** 38 studies/41 protocols (n=1,602; meta-analysis 29 protocols, n=1,117) showed modest cognitive gains with exogenous ketones (SMD=0.29, 95% CI 0.16–0.41, p<0.001). Full text (`PMC13127162`) confirms no BH-BD cognitive RCTs entered the pooled analysis.
- **BO-BD aging RCT (`41313689`, *J Frailty Aging*, Dec 2025; NCT05585762):** 12-week daily 25 g BO-BD (C8 diester, n=30 randomized, n=23 completers, age ≥65 y) showed **no statistically significant** changes in exploratory physical function, cognition, or QoL (safety/PK background: `39137624`, `39985761`; acute anaerobic RFD: `42294671`).
- **Preclinical hepatic safety watch (BD backbone):** Two rodent studies warrant ongoing vigilance because BH-BD hydrolyzes into `(R)-1,3-butanediol` + hexanoic acid. In mice, 8-day **1,3-butanediol** gavage (`41754192`, *Nutrients*, Feb 2026) caused acute hepatic ATP depletion, oxidative stress, Complex II inhibition, inflammation, and elevated triglycerides (unlike D-/L-BHB). In rats (4 wk and 83 d), **1,3-butanediol and a non-BH-BD ketone ester** (`41155552`, *Pharmaceuticals*, Sep 2025; `PMC12566606`) induced macrovesicular steatosis and TNF-α/arginase elevation. Neither study tested BH-BD directly, and the 28-day human BH-BD RCT (`34208742`, 25 g/day, n=59) showed no clinically meaningful safety-lab abnormalities, though the existing high-dose 90-day rat toxicity study (`33621607`, 4 female deaths at 15,000 mg/kg/d) remains relevant.

### Gaps & Limitations

BH-BD human evidence remains limited to short-term PK, 28-day tolerability (`34208742`), and one acute cardiac MRI study (`40102665`), with no long-term healthspan/frailty RCTs or direct hepatic-safety trials ≥12 weeks. Note: external web search for FDA/EFSA notices was unavailable due to rate-limiting (`HTTP 429`), so regulatory status was not re-queried outside PubMed/ClinicalTrials.gov. Tier 3 remains accurate.

```json
{
  "new_pmids": []
}
```