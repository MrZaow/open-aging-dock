<!-- task_key=evidence_refresh:otc:dried_saccharomyces_cerevisiae_fermentate_epicor:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Evidence Refresh — Dried *Saccharomyces cerevisiae* Fermentate (EpiCor)

**Verdict: CONFIRMED at Tier 3**

#### 1. Baseline Verification (`current_pmids`)
All 8 currently indexed PMIDs were verified live via NCBI PubMed `esummary.fcgi`:
- **Earlier adult RCTs & safety:** `18335698` (2008, *Urol Nurs*), `19672568` (2009, *Adv Ther*, allergic rhinitis), `20180695` (2010, *J Altern Complement Med*, cold/flu-like symptoms), `21501093` (2011, *J Med Food*, acute crossover pilot), `22222580` (2012, *Int J Toxicol*, preclinical safety evaluation), and `28870194` (2017, *BMC Complement Altern Med*, GI discomfort/constipation pilot RCT).
- **Recent 2024–2026 human RCTs (already indexed):**
  - `38942887` (2024 Dec, *Pediatr Res*): Randomized controlled trial in 256 healthy children aged 4–12 attending school/daycare (500 mg/day EpiCor vs. placebo for 84 days). Lower total CARIFS severity, sore throat, and muscle ache/pain scores during cold/flu episodes (*P* ≤ 0.05), lower traditional cold/flu medication use, and good tolerability.
  - `42625679` (2026, *Front Nutr*, NCT05819424): Acute double-blind, placebo-controlled crossover trial in 30 healthy adults (single 500 mg oral dose, 1-week washout). Significant reductions in IFN-γ and IL-1ra at 1 h (with transient decrease in circulating CD25+ cells) and in IL-4, IL-7, and IL-8 at 2 h (*p* ≤ 0.05), interpreted as rapid, selective immunomodulation rather than clinical outcome benefit.

#### 2. Triage of Pre-Fetched 2024–2026 PubMed Records
All 4 pre-fetched records are outside human EpiCor supplementation and were excluded from `new_pmids`:
- `41804074` (2026 Mar, *J Food Sci*): Mulberry anthocyanin stability during co-fermentation (food chemistry).
- `40221031` (2025 Jun, *J Dairy Sci*): Kefir with 1% autolyzed yeast powder in Holstein calves (veterinary).
- `40073632` (2025 May, *Poult Sci*): *S. cerevisiae* fermentation product in post-peak laying hens (poultry).
- `38328986` (2024 Mar, *J Food Sci*): Sourdough starter microbiomes in wheat bread (food science).

#### 3. Targeted Live PubMed Search & New Relevant Record
Targeted `esearch.fcgi`/`esummary.fcgi`/`efetch.fcgi` queries covering 2022–2027 identified **no** additional human RCTs, systematic reviews, or meta-analyses of EpiCor or dried *S. cerevisiae* fermentate beyond the already-indexed `38942887` and `42625679`.
- **Registry-name collisions excluded:** Searching "EpiCor" surfaces the unrelated EPICOR cardiovascular/ACS cohort and registry (`41667570`, `39833013`, `39452533`, `38436608`, `37279841`).
- **Veterinary/unrelated records excluded:** Livestock, poultry, and feline fermentation-product trials (`42480930`, `42092551`, `40941346`, `40497285`, `39731870`, `39096210`) and whey-peptide co-fermentate studies (`36416542`).
- **New mechanistic record added (`new_pmids`):** `38410391` (2024, *Front Microbiol*) directly tested EpiCor in a standardized *in vitro* human gut model (SHIME®), reporting increased *Bifidobacterium* abundance in proximal and distal colon, significantly increased butyrate production, shifts in bile acid and tryptophan metabolism, and *in vitro* immunomodulatory potential.

#### 4. Safety & Regulatory Watch
Web and PubMed searches for 2024–2026 identified **no** active FDA or EFSA safety alerts, recalls, or regulatory warnings targeting dried *S. cerevisiae* fermentate (EpiCor). Both recent human RCTs (`38942887`, `42625679`) reported good short-term tolerability at 500 mg (single dose in adults; 84 days in children aged 4–12).

#### 5. Tier Rationale
Tier **3** remains accurate: human evidence consists of small-to-moderate acute/short-term RCTs focused on seasonal respiratory symptoms, nasal congestion, pilot GI comfort, and transient cytokine/surveillance biomarkers, with no meta-analysis, no independent large multicenter aging/healthspan RCT, and no hard longevity endpoints. Mechanistic *in vitro* evidence (`38410391`) supports plausibility without justifying a tier upgrade.

```json
{
  "new_pmids": [
    "38410391"
  ]
}
```