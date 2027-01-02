<!-- task_key=evidence_refresh:otc:polygala_tenuifolia_root_extract_bt_11:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Polygala tenuifolia Root Extract (BT-11)

**Verdict: CONFIRMED (Tier 3 retained)** — Live NCBI PubMed (`esearch`/`esummary`/`efetch`) and ClinicalTrials.gov API v2 queries through 2027-01-02 found **no new human randomized controlled trials (RCTs) of BT-11**, no independent Western replication, and **no human liver injury (DILI) or clinical safety-alert publications** that warrant changing Tier 3.

#### 1. Human Clinical Evidence Status
- **Existing BT-11 RCT core unchanged**: The only PubMed-indexed human RCTs of *Polygala tenuifolia* BT-11 remain the three Korean trials already cited (`19429065`, 2009, healthy adults, 4 weeks; `19699261`, 2009, elderly adults, BT-11 n=28 vs placebo n=25, CERAD total score; `30576772`, 2019, safety in ages 9–19, 300 mg/day × 12 weeks, n=61 vs 60, no statistically significant difference in adverse reaction incidence).
- **ClinicalTrials.gov pipeline**: Searching `BT-11 polygala` returned **0 registered trials**. For the separate pharmaceutical *P. tenuifolia* extract **PDC-1421**, three trials are listed as completed (`NCT02395978`, Phase II MDD; `NCT02699086`, adult ADHD; `NCT05202327`, adult ADHD, updated 2026-05-06) and one Phase I/II trial is not yet recruiting (`NCT03833206`, depression in cancer patients, updated 2026-04-20, start 2027-01-15), yet no PDC-1421 RCT results appear on PubMed (only one review mention: `38900676`, *Expert Opin Pharmacother*, 2024).
- **Multi-herb context (non-monotherapy)**: Alongside the existing *P. tenuifolia* + *Acorus tatarinowii* AD meta-analysis (`38283842`, 2023), a 2024 *Front Pharmacol* meta-analysis of oral Chinese herbal medicine for MCI (`38425647`, 13 RCTs, n=1,043) reported MMSE MD 1.90 [1.22, 2.58] (I²=87%) and MoCA MD 2.88 [1.69, 4.06] (I²=81%) with 10/13 trials rated "some concerns" for risk of bias; a 2025 *Brain Behav* systematic review (`40898703`) also covers multi-herb TCM in post-stroke cognitive impairment. Neither isolates BT-11 efficacy.

#### 2. Recent Reviews, Preclinical Anti-Aging & Safety Findings (2024–2026)
- **Pharmacological & dementia reviews**: `38873413` (*Front Pharmacol*, 2024) catalogs >160 metabolites and emphasizes that saponins drive throat and GI irritation during high or long-term intake, supporting traditional processing or combination use. `39050746` (*Front Pharmacol*, 2024) reviews *P. tenuifolia* saponins (tenuigenin, tenuifolin, polygalasaponin XXXII, onjisaponin B) in dementia mechanisms and notes limited clinical evidence. A parallel review (`39359244`, 2024) catalogs >320 metabolites and industrial/processing data.
- **Preclinical toxicology & QC signals (no human alert)**:
  - `42244862` (*Front Pharmacol*, 2026): In male ICR mice, *Polygala* total saponins (120 and 240 mg/kg/d i.g. for 3 days) induced clear intestinal damage evaluated across histopathology, tight junctions, SCFAs, and 16S rRNA microbiota.
  - `42222302` (*J Pharm Anal*, 2026 May): Preclinical mechanistic study of **root xylem** (*P. tenuifolia* xylem, traditionally discarded during processing) linking unremoved xylem to CNS mood changes ("MEN") and myocardial injury. This reinforces extract standardization and xylem-removal QC rather than indicating toxicity at 300 mg/day processed BT-11.
  - Supporting processing studies (`38458341`, 2024; `41197389`, 2026; `42011008`, 2026) examine licorice/honey processing and enzymatic deglycosylation to reduce saponin GI irritation.
- **Early aging-biology work**: `41897459` (*Antioxidants*, 2026) reports lifespan/senescence modulation by 3,6'-disinapoyl sucrose in yeast and 3T3 cells (SIRT1/p53/p21, telomeres, autophagy) — strictly preclinical.

#### 3. Homonym Disambiguation & Search Limits
- **BT-11 homonym excluded**: PubMed hits `31077582` (*Inflamm Bowel Dis*, 2020), `41436813` (*Sci Rep*, 2025 Dec), and `40808416` (*Neural Regen Res*, 2026 Jul) study an unrelated synthetic small-molecule **LANCL2 agonist** drug named BT-11 and were excluded from `new_pmids`.
- **Regulatory-check limitation**: Web search returned HTTP 429 during this run, so FDA/EFSA alert screening relied on PubMed indexing (0 human DILI, FDA, or EFSA safety-alert publications found for 2023–2027) and ClinicalTrials.gov rather than direct agency portal scraping.

```json
{
  "new_pmids": [
    "38873413",
    "39050746",
    "42244862",
    "42222302"
  ]
}
```