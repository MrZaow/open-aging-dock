<!-- task_key=evidence_refresh:otc:egg_protein_hydrolysate_nwt_03:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch — Egg-Protein Hydrolysate (NWT-03) (`otc`, Tier 3)

**Verdict: CONFIRMED (Tier 3 retained; `new_pmids`: `[]`)**

#### 1. Search Scope & Rate-Limit Note
Pre-fetched NCBI PubMed queries returned HTTP 429 (`Too Many Requests`), and a live `esearch.fcgi` attempt also hit HTTP 429. All 8 currently indexed PMIDs were verified live via NCBI PubMed `esummary.fcgi`. To ensure thorough 2024–2026 coverage, recent literature was cross-checked via Europe PMC (`NWT-03` / `NWT03` and egg-protein/lysozyme hydrolysate human RCT/review/safety queries through Dec 2026), ClinicalTrials.gov API v2, and regulatory web searches (EFSA/EU/FDA).

#### 2. Status of Current Indexed Evidence (All Verified via `esummary.fcgi`)
The 3 landmark 2024–2026 publications are already indexed in `current_pmids`:
- **PMID 41978105** (Gong et al., *Nutrients*, 26 Mar 2026; 30 RCTs, *n* = 1,938; searched through Jan 2026): Specifically pooled **NWT-03** for blood pressure and found **no significant effect** (MD +0.5 mmHg, 95% CI -1.8 to +2.7; 2 RCTs). Overall conclusion states evidence supports egg white protein in dialysis hypoalbuminemia, while evidence is lacking for routine use in healthy adults or other clinical populations.
- **PMID 39718599** (Adams et al., *Eur J Nutr*, 24 Dec 2024 / 2025; NCT04831203; 36-week RCT, *n* = 44 adults aged 60–75 y with overweight/obesity and elevated subjective cognitive failures, 5.7 g/d NWT-03 vs maltodextrin): Significant carotid artery reactivity (CAR) improvement after cold pressor test (+0.7 pp, 95% CI 0.1–1.3; *p* = 0.03), non-significant trend in brachial FMD (+0.3 pp, 95% CI 0.0–0.7; *p* = 0.08), and null results for PWVc-f arterial stiffness, retinal microvascular calibers, and cardiometabolic risk markers.
- **PMID 38703228** (Adams et al., *Eur J Nutr*, Sep 2024; same 36-week NCT04831203 cohort): Well tolerated with high compliance (median 99%, range 87–103%). **No overall effect** on cognitive performance, ASL-MRI cerebral blood flow, or serum BDNF (*p* = 0.31); post-hoc analyses showed executive function gains in women only (multitasking latency -74 ms, *p* = 0.02; spatial working memory between/total errors -9, *p* < 0.001).
- Earlier baseline studies remain verified: **PMID 37419971** (2023 crossover, MetS arterial stiffness), **PMID 36373820** (2023, MetS cognition), **PMID 30284065** (2019, ovalbumin hydrolysate BP), **PMID 28485264** (2017, NWT-03 BP dose-finding), and **PMID 23071636** (2012, ZDF rat renovascular).

#### 3. Newly Published Research & ClinicalTrials.gov
- No new primary NWT-03 human RCTs, meta-analyses, or safety reports were identified between April 2026 and January 2027 (a 2025 narrative review from the same Maastricht group appeared in Europe PMC full-text search without new NWT-03 trial data, and could not be verified on `esummary.fcgi` due to HTTP 429; excluded from `new_pmids`).
- Other 2026 egg-white RCTs/reviews found (e.g., intact egg white powder in diabetic hemodialysis) do not test NWT-03.
- ClinicalTrials.gov lists 4 NWT-03 trials, all `COMPLETED` (`NCT02148198`, `NCT02144740`, `NCT02561663`, `NCT04831203`), with no newly registered or recruiting studies.

#### 4. Safety & Regulatory Distinction
No FDA safety alerts, warning letters, or recalls target NWT-03. Note that **Commission Implementing Regulation (EU) 2026/1427** authorizes enzymatically produced **egg membrane hydrolysate** (Eggnovo SL, adult supplements up to 500 mg/d, egg-allergen labeling, excluding minors and pregnant/nursing women). That ingredient is chemically and commercially distinct from **NWT-03** (hen egg-white lysozyme hydrolysate developed by Newtricious) and must not be conflated with NWT-03 dosing or approval claims. General egg-allergen precautions remain applicable.

#### 5. Rationale for Keeping Tier 3
Evidence remains small-scale, domain-selective, and mixed (one modest endothelial signal and post-hoc female cognitive effects in *n* = 44 alongside null primary cognitive/CBF and null pooled BP effects). Tier 3 accurately reflects this exploratory human evidence base.

```json
{
  "new_pmids": []
}
```