<!-- task_key=evidence_refresh:otc:eriocitrin_eriomin_lemon_flavanone:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch (2024–2026) — Eriocitrin (Eriomin® Lemon Flavanone)

**Verdict: `CONFIRMED` (retain Tier 3, OTC).** No new human randomized controlled trials (RCTs), independent replications, systematic reviews/meta-analyses, or clinical safety alerts were identified in 2024–2026. Existing clinical evidence remains limited to the already-indexed 2019–2023 human studies (`31183921`, `35796695`, `37970408`, and comparative PK `33799874`).

#### 1. Searches Performed (live APIs)
Because the pre-fetched 2024–2026 PubMed query encountered HTTP 429, live queries were executed directly against:
- **NCBI PubMed E-utilities** (`esearch.fcgi` / `esummary.fcgi`): 54 recent records (2024–early 2027) for `(eriocitrin[tiab] OR eriomin[tiab])`; 6 total records ever indexed as RCT/clinical trial/meta-analysis/systematic review (all 2019–2023, none 2024–2026); 7 total `eriomin[all]` records.
- **Europe PMC REST API**: 41 hits (2024–2027) matching clinical/human/safety/review terms, plus a dedicated safety/regulatory query (6 hits; zero clinical toxicity/DILI/recall alerts).
- **ClinicalTrials.gov API v2**: 9 registered trials matching `eriocitrin OR eriomin`.
- **openFDA `food/event.json` API**: returned HTTP 404 (zero matching adverse-event reports for `eriomin` or `eriocitrin`).
- *Limitation*: General web search returned HTTP 429 quota exhaustion during this run, so standalone EFSA/FDA web bulletins were not independently browsed beyond PubMed, Europe PMC, and openFDA API checks.

#### 2. Notable New 2024–2026 Literature (Preclinical / Review Only)
- **Aged-rat Eriomin® studies (newly added PMIDs)**:
  - **PMID `40565281`** (2025 Jun 17, *Int J Mol Sci*): Oral Eriomin® (40 mg/kg/day, 4 weeks) in 24-month-old male Wistar rats downregulated pituitary *Pomc*, reduced adrenal gland weight/volume and zona fasciculata volume, and lowered serum corticosterone (`p <= 0.05`). Preclinical endocrine modulation worth monitoring in future human trials, not a human safety alert.
  - **PMID `38791260`** (2024 May 10, *Int J Mol Sci*): Same aged-rat regimen lowered oxidative stress markers (TOS, TAS, OSI), hepatic desmosterol, and hepatic/ileal 7α- and 24-hydroxycholesterol without changing serum cholesterol or CYP7A1.
- **Other relevant eriocitrin preclinical studies**:
  - **PMID `42740671`** (2026 Oct, *Basic Clin Pharmacol Toxicol*): Diabetic cardiomyopathy mouse model (HFD+STZ) and cardiomyocytes; attenuated remodeling and copper-associated cuproptosis pathways via SIRT7/YAP/ATP7A signaling.
  - **PMID `39557108`** (2025 Feb 10, *J Ethnopharmacol*): Thioacetamide hepatic fibrosis mouse model; attenuated fibrosis/inflammation via PPARα-mediated NLRP1/NLRC4 inflammasome signaling.
  - Additional mechanistic/non-oral studies not added to the 4-PMID slot: osteoarthritis mouse/chondrocyte model (`41273287`, 2025), dry AMD ARPE-19 model (`41361469`, 2025), sepsis-AKI mice (`38642815`, 2024), angiogenesis assay (`38613124`, 2024), AD narrative review (`40695043`, 2025), and intravitreal ocular models (`42157922`, 2026; `42703872`, epub 2026 Sep / issue 2027 Jan — not relevant to oral OTC dosing). Note that `42157922` from the pre-fetch indeed tests intravitreal eriocitrin in `db/db` mice as a cathepsin H screening hit, so it does not change oral human clinical evidence.

#### 3. Clinical Trial Pipeline (No New Posted Results)
- **`NCT06005142`**: Eriomin® (250 mg/day) + metformin (1000 mg/day) crossover in prediabetes (est. n=80; started 2024-01-15, est. completion 2024-12-30) — status **`UNKNOWN`**, no posted results.
- **`NCT06897462`**: Multi-ingredient SRW Ndo1 (includes 80 mg Eriomin® + dahlia4® + mulberry leaf; n=14; completed 2025-07-01) — no posted results or PubMed publication yet.
- **`NCT07789223`**: Multi-ingredient elénzia CONTROL® (includes Eriomin®; est. n=200; GLP-1-naïve / post-GLP-1 weight management; est. completion 2027-02) — **`RECRUITING`**.

#### 4. Safety & Tier Rationale
No human hepatotoxicity, DILI, eryptosis clinical signals, or regulatory warnings emerged since the already-indexed 2023 in vitro erythrocyte paper (`38139808`) and 2024 rat cadmium hepatoprotection study (`38613902`). With no new human RCTs or independent replications to resolve existing Tier 3 limitations, **Tier 3 is confirmed**. Four newly verified primary preclinical PMIDs (`40565281`, `38791260`, `42740671`, `39557108`) are returned for watch-list enrichment.

```json
{
  "new_pmids": [
    "40565281",
    "38791260",
    "42740671",
    "39557108"
  ]
}
```