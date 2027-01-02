<!-- task_key=evidence_refresh:otc:butterfly_pea_flower_extract_clitoria_ternatea:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch — Butterfly Pea Flower Extract (*Clitoria ternatea*, OTC)

**Verdict: CONFIRMED (Tier 3 retained)**

Because the pre-fetched PubMed payload and web search both returned HTTP 429, verification was executed directly against live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) covering 2024–2027 (plus a retrospective clinical-trial query from 2015–2027) and ClinicalTrials.gov API v2.

#### 1. Search Yield & Status of Tracked Evidence
- **PubMed RCT / Clinical Trial / Meta-Analysis / Systematic Review (`pt` filter, 2024–2027):** **0** records found.
- **Broader human / clinical / glycemic / safety / review query (2024–2027):** 37 records (core clinical/safety/review terms) and 20 records (broader clinical/glycemic terms) screened.
- **Already tracked key anchors (`current_pmids`):** All major oral clinical and chronic-safety publications remain accounted for, including the acute randomized crossover trial (`29310631`, 2018), postprandial lipemia challenge (`34681074`, 2021), 12-week T2D diabetic-distress comparative study (`42153010`, May–Jun 2026; 114 enrolled, 90 analyzed + 30 healthy controls, 5 g and 10 g/day — noting the abstract refers interchangeably to *shankhpushpi* tea and *C. ternatea* flower extract, underscoring botanical-authentication caveats), the critical narrative review through August 2026 (`42964358`), OECD in vitro skin safety/anti-pollution data (`41130581`, Feb 2026), and the acute/90-day subchronic/180-day chronic oral toxicity mouse study (`43185866`, Dec 14, 2026; ethanol–water extract concentrated to 63% dry matter showing no treatment-related adverse effects, normal hematology/biochemistry, and preserved liver/kidney histology).

#### 2. Newly Verified PMIDs Added (`new_pmids`, n=4)
- **PMID 43093381** (*Pharmaceuticals (Basel)*, Nov 12, 2026; DOI: 10.3390/ph19111797): Review of ethnopharmacology, phytochemistry, pharmacology, and toxicology. Confirms most efficacy evidence remains preclinical, acute toxicity is relatively low, and standardized extracts plus repeated-dose and human clinical studies are still needed.
- **PMID 43094140** (*Vopr Pitan*, 2026; DOI: 10.33029/0042-8833-2026-95-4-6-14): Review emphasizing low intestinal absorption and extensive gut-microbiota biotransformation of ternatins/flavonoids (systemic exposure well below in vitro concentrations). Reports favorable oral safety overall but notes theoretical ACE-inhibitory activity of flavonoids warranting caution with concomitant antihypertensive therapy.
- **PMID 41225871** (*Plants (Basel)*, Oct 30, 2025; DOI: 10.3390/plants14213322): Food-application and health-benefit review reiterating that human clinical validation remains limited relative to preclinical findings.
- **PMID 39280272** (*Narra J*, Aug 2024; DOI: 10.52225/narra.v4i2.876): Controlled topical pretest–posttest study (n=70 females aged 18–25; 20% *C. ternatea* shampoo vs 2% ketoconazole). Ketoconazole reduced *Malassezia* DNA more (p=0.008) while *C. ternatea* lowered sebum more (p<0.001); dandruff severity (p=0.115) and satisfaction (p=0.336) were similar, with fewer adverse effects than ketoconazole (21.2%). Topical endpoint only; does not alter oral geroprotective tiering.

#### 3. Other Context & Trial Pipeline
- Additional recent preclinical records confirm variability and early-stage status: crude ethanolic extract activity was weak in vitro (`43176847`, Dec 2026; DPPH IC50 = 2252.33 ± 356 µg/mL; non-significant *C. elegans* locomotion effect), `42251061` (Jun 2026) is in vitro/in silico only, and `37776651` (Mar 2024) reported *Galleria mellonella* safety up to 2.2 g/kg.
- **ClinicalTrials.gov (v2):** Only 2 entries exist — `NCT06794502` (Early Phase 1, adjuvant TB treatment, completed June 2024, no PubMed output) and `NCT07989033` (NASH powder supplementation, `NOT_YET_RECRUITING`, planned start Dec 15, 2026; primary completion Apr 1, 2027).
- **Limitations:** Dedicated web-search verification of agency bulletins (FDA/EFSA) was blocked by HTTP 429 during this run; no regulatory withdrawal, clinical hepatotoxicity, or adverse-event alert appeared in PubMed 2024–2026.

#### 4. Conclusion
Tier 3 remains appropriately calibrated: promising preclinical and small acute/adjunctive human data, low oral systemic bioavailability, no human pharmacokinetics or oral longevity/aging RCTs, and reassuring 180-day rodent toxicology already tracked. Retain `CONFIRMED` and watch `NCT07989033` in future cycles.

```json
{
  "new_pmids": [
    "43093381",
    "43094140",
    "41225871",
    "39280272"
  ]
}
```