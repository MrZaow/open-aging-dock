<!-- task_key=evidence_refresh:otc:5_aminolevulinic_acid_phosphate_5_ala:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 CONFIRMED (No Tier Revision Warranted)

Because the pre-fetched PubMed payloads returned HTTP 429, this 90-day refresh ran live, rate-limited NCBI PubMed (`esearch`, `esummary`, `efetch`) queries covering 2024-01-01 to 2027-01-02 (plus Europe PMC cross-checks). No new non-PubMed web search was possible due to `search_web` HTTP 429 quota exhaustion; accordingly, regulatory observations below are restricted to PubMed-indexed literature.

### New Human Clinical Evidence (2024–2026)

1. **Overactive bladder RCT — null vs placebo (PMID 41721386, Fukata et al., *Eur J Med Res*, Feb 2026, doi:10.1186/s40001-026-04113-5)**: Double-blind, placebo-controlled pilot trial (`jRCTs061220050`) evaluating oral 5-ALA phosphate **150 mg/day for 12 weeks** (`n=49` randomized; `n=47` completed: 21 5-ALA, 26 placebo). OABSS fell in both arms (`-2.29` vs `-2.35`), with no between-group benefit (MMRM-adjusted difference `0.06`, 95% CI `-1.63` to `1.75`, `p=0.944`).
2. **SARS-CoV-2 vaccine pilot — null primary endpoint, good tolerability (PMID 40566605, Berenzen et al., *Life (Basel)*, Jun 2025, doi:10.3390/life15060953)**: Open-label randomized pilot (`n=200`, 1:1) giving oral 5-ALA phosphate + SFC (**150 mg/day**, up to 21 days) alongside Covishield/Covaxin. No safety issues occurred and tolerability was favorable, but IgG change was statistically insignificant.
3. **Leigh syndrome Phase III randomized withdrawal — rare mitochondrial disease context (PMID 42467686, Ohtake et al., *PLoS One*, 2026, doi:10.1371/journal.pone.0332283)**: `n=54` entered a 24-week open-label phase of SPP-004 (5-ALA-HCl + SFC); `n=28` responders entered 48-week double-blind withdrawal (FAS: 13 SPP-004 vs 14 placebo). Discontinuation for inadequate efficacy was lower with SPP-004 (`15.4%` [1.9–45.4%] vs `50.0%` [23.0–77.0%], `p=0.0486`), with only mild ADRs. A prior pediatric exploratory trial (`n=10`, PMID 40868816, *Life*, Jul 2025) showed no significant DB-phase NPMDS difference. Because SPP-004 targets a severe primary mitochondrial disease rather than healthy aging, it does not upgrade OTC Tier 3.
4. **Other exploratory trials & review**: Two refractory adult-onset Still's disease reports (100–300 mg/day 5-ALA-HCl/SFC; PMID 40970049, *Cureus* 2025; PMID 41371686, *Drug Discov Ther* 2026) terminated early at `n=4` (planned `n=30`) and cannot establish efficacy. A metabolic review (PMID 39720526, Kuryata et al., *iScience*, Dec 2024) notes that existing prediabetes/T2DM trials did not evaluate systemic inflammation, oxidative stress, or dyslipidemia.

### Safety & Hepatic / Hemodynamic Watch

- **Hepatic enzymes (PMID 41449791, Taoka et al., *Int J Urol*, Jan 2026, doi:10.1111/iju.70328)**: Exploratory analysis of the Phase III SPP2C102 diagnostic trial (`n=145`, single high-dose oral 5-ALA-HCl pre-TURBT) reported grade 1–2 nausea/vomiting (`28/145`, `19.3%`; female sex aOR `3.15`, 95% CI `1.17–8.47`) and transient grade 1–2 AST/ALT/GGT elevations (`28/145`, `19.3%`; SBP ≥130 mmHg aOR `4.73`, 95% CI `1.62–13.78`). This extends existing surgical liver-enzyme evidence (PMID 31473825) rather than establishing an OTC-dose DILI signal.
- **Intraoperative hypotension (PMID 41724311, Sagawa et al., *Photodiagnosis Photodyn Ther*, Jun 2026, doi:10.1016/j.pdpdt.2026.105403)**: Meta-analysis of high-dose oral diagnostic 5-ALA during TURBT identified older age, female sex, hypertension (`OR 1.57`), RAS inhibitors (`OR 1.67`), and general anesthesia (`OR 6.08`) as risk factors. No new PubMed-indexed OTC hepatotoxicity, acute liver failure, or EFSA/FDA safety-alert papers appeared for 2024–2026.

### Rationale

Human evidence for healthy-aging/OTC 5-ALA phosphate remains preliminary and mixed (null 2026 OAB RCT and 2025 vaccine pilot; positive Phase III data confined to rare Leigh syndrome), while recent liver-enzyme and hypotension signals reflect high-dose surgical PDD dosing already represented in the hepatic caution context. **Tier 3 remains accurate.**

```json
{
  "new_pmids": [
    "42467686",
    "41721386",
    "40566605",
    "41449791"
  ]
}
```