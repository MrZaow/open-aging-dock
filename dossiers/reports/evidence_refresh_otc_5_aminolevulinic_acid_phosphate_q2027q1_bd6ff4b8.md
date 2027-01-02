<!-- task_key=evidence_refresh:otc:5_aminolevulinic_acid_phosphate:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3, OTC)

A 90-day PubMed watch (`esearch`/`esummary`/`efetch`, 2024-01-01 to 2027-01-02) plus a ClinicalTrials.gov API check confirms that **Tier 3** remains accurate for OTC **5-aminolevulinic acid phosphate (5-ALA-P)**. Recent OTC-dose randomized trials continue to show acceptable short-term tolerability alongside null primary efficacy endpoints, while the sole positive Phase III trial uses a prescription hydrochloride salt (5-ALA-HCl/SFC) in a rare pediatric mitochondrial disease.

### 1. New OTC-Range Human Trials (2024–2026)

- **SARS-CoV-2 vaccine pilot (`PMID 40566605`, Berenzen et al., 2025, *Life*)**: Open-label randomized pilot (`n=200`, 1:1) giving 150 mg/day 5-ALA-P + sodium ferrous citrate (SFC) for up to 21 days with Covishield or Covaxin vs vaccine alone. No safety issues detected and well tolerated; however, the change in IgG levels was statistically non-significant. Industry-affiliated authors disclosed conflicts of interest (COI).
- **Overactive bladder RCT (`PMID 41721386`, Fukata et al., 2026, *Eur J Med Res*, `jRCTs061220050`)**: Double-blind, placebo-controlled pilot RCT (`n=49` randomized, `47` completed; 150 mg/day 5-ALA-P × 12 weeks). OABSS improved within both arms (−2.29 vs −2.35; both `p=0.008`) with no between-group difference at week 12 (`p=0.956`; MMRM-adjusted difference 0.06, 95% CI −1.63 to 1.75, `p=0.944`).
- **Aerobic redox crossover (`PMID 38256062`, Saga et al., 2024, *Int J Mol Sci*)**: Double-blind crossover RCT (`n=14` healthy adults; 25 mg/day 5-ALA + SFC × 4 weeks each, no COI). Heart rate, lactate, and d-ROMs were unchanged; BAP and BAP/d-ROMs differed at OBLA intensity at week 4 (`p<0.05`).
- Already indexed (`PMID 39477418`, AMBER trial, 2024): null primary endpoint (3-month urinary frequency, 200 mg/day 5-ALA-P + SFC × 6 months vs 141 historical controls).

### 2. Prescription 5-ALA-HCl/SFC & Review Context (Not Grounds to Upgrade OTC)

- **Leigh syndrome Phase III (`PMID 42467686`, Ohtake et al., 2026, *PLoS One*)**: Double-blind randomized withdrawal trial of **SPP-004 (`5-ALA-HCl` + SFC)**. Of 54 open-label patients, 28 responders entered 48-week withdrawal (FAS `n=13` vs `n=14`). Discontinuation for inadequate efficacy was 15.4% (95% CI 1.9–45.4%) vs 50.0% (23.0–77.0%; `p=0.0486`). Mild adverse drug reactions; competing interests disclosed. An earlier pediatric exploratory study (`PMID 40868816`, `n=10`) showed no DB NPMDS difference (1 heart-failure death attributed to underlying disease).
- **Adult-onset Still's disease (`PMID 40970049`, 2025; `PMID 41371686`, 2026)**: Phase II RCT/continuation of 5-ALA-HCl/SFC (100/300 mg/day) stopped early at `n=4` (planned `n=30`); inconclusive.
- **Reviews & preclinical**: `PMID 39720526` (2024, *iScience*) summarizes prior glycemic RCTs and notes systemic inflammation, oxidative/nitrosative stress, and dyslipidemia remain unevaluated. `PMID 39333763` (2024, *Sci Rep*) is preclinical (`Alas1+/-` mice).

### 3. Safety, Quality & Coverage Notes

- No major safety alerts emerged in 25–150 mg/day OTC-range trials. High-dose perioperative **diagnostic 5-ALA-HCl** studies remain relevant class context: intraoperative hypotension risk factors meta-analysis (`PMID 41724311`, 2026: age, female sex, hypertension, RAS inhibitors, general anesthesia), transient CTCAE grade 1–2 nausea/vomiting (19.3%) and AST/ALT/GGT elevations (19.3%) in SPP2C102 (`PMID 41449791`, 2026, `n=145`), and mild grade 1 phototoxicity (0.5% vs 3.7% with photosensitizing drugs, NNH 32; `PMID 41907008`, 2026).
- **Analytical QC**: `PMID 43208385` (2026, *ACS Omega*) characterized a hydrophilic dimer impurity (`5,5'-iminobis[4-oxopentanoic acid]`, IBOPA) derived from 5-ALA-P; no clinical toxicity reported.
- **Coverage note**: Live web search returned HTTP 429 during this refresh, so external FDA/EFSA notices outside PubMed and ClinicalTrials.gov (`NCT07027670` completed, updated 2025-06-25) were not directly checked.

### Conclusion

Retain **Tier 3** and append the four newly verified PMIDs (`40566605`, `41721386`, `38256062`, `42467686`).

```json
{
  "new_pmids": [
    "40566605",
    "41721386",
    "38256062",
    "42467686"
  ]
}
```