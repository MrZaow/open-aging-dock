<!-- task_key=evidence_refresh:otc:eriocitrin_eriomin_lemon_flavanone_complex:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh — Eriocitrin (Eriomin® Lemon Flavanone Complex)

**Decision:** `CONFIRMED` at **Tier 2** (OTC). No newly published human RCTs, meta-analyses, systematic reviews, or clinical safety alerts were identified on NCBI PubMed or regulatory searches beyond the evidence already indexed in `current_pmids`.

#### 1. Audit of Existing Evidence (`current_pmids`)
All eight indexed PMIDs were verified live via NCBI PubMed `esummary.fcgi` / `efetch.fcgi`:
- **Human RCTs (4, all already indexed):**
  - `31183921` (*Phytother Res*, 2019 Jul): double-blind RCT evaluating Eriomin® for hyperglycemia and prediabetes reversal.
  - `35796695` (*J Med Food*, 2022 Nov): crossover RCT reporting increased GLP-1 and reduced systemic inflammation.
  - `37970408` (*Food Sci Nutr*, 2023 Nov): double-blind RCT on gut dysbiosis attenuation in prediabetes.
  - `40904779` (*Front Nutr*, 2025; `NCT06005142`): 12-week double-blind, placebo-controlled trial testing 250 mg/day citrus flavonoid adjunct to metformin in prediabetes; reported 5% lower 2-h OGTT glucose, preservation of active GLP-1, 12% lower TNF-α, 7.5% higher FRAP, 4% lower systolic blood pressure, and modest decreases in weight, fat mass, and BMI (all p ≤ 0.05).
- **PK & Preclinical (4, already indexed):** human comparative PK (`33799874`, 2021), dynamic microbiome SHIME® model (`37242433`, 2023), rat cadmium hepatotoxicity (`38613902`, 2024), and aged-rat pituitary-adrenal axis study (`40565281`, 2025).

#### 2. Recent PubMed Watch (2024–2027) & Pre-Fetched Screening
Targeted PubMed queries (`Eriomin[all]` = 7 total records; `eriocitrin` 2025–2027; human trial/meta-analysis/safety filters 2024–2027) returned **no new human clinical trials, meta-analyses, or clinical adverse-event/hepatotoxicity reports**.

**Selected `new_pmids` (4 verified, directly relevant, preclinical/review only):**
- `38791260` (*Int J Mol Sci*, 2024 May): the only `Eriomin` PubMed record not yet indexed; 4-week Eriomin® (40 mg/kg/day) in 24-month-old male Wistar rats assessing oxidative status and cholesterol metabolism (no serum cholesterol change).
- `39557108` (*J Ethnopharmacol*, 2025 Feb; pre-fetched): mouse thioacetamide hepatic fibrosis and hepatic stellate cell study implicating PPARα-mediated NLRP1/NLRC4 inflammasome signaling.
- `40695043` (*Biomed Pharmacother*, 2025 Sep): review of *in vitro* and *in vivo* evidence for eriocitrin and derivatives in Alzheimer's disease models.
- `42740671` (*Basic Clin Pharmacol Toxicol*, 2026 Oct): diabetic mouse and cardiomyocyte study examining cuproptosis and SIRT7/YAP/ATP7A signaling in diabetic cardiomyopathy.

**Other screened records (excluded from `new_pmids`):**
- Relevant preclinical papers beyond the 4-PMID cap: osteoarthritis model (`41273287`, *J Agric Food Chem*, 2025 Dec), ARPE-19 dry AMD/cuproptosis model (`41361469`, *J Transl Med*, 2025 Dec), and murine intravitreal choroidal neovascularization (`42703872`, *Curr Eye Res*, 2027 Jan ahead-of-print).
- Indirect or non-clinical pre-fetched items: `38613902` (already indexed), `42620584` (Citrus Changshan Huyou), `42157922` (Cathepsin H in diabetic retinopathy), `41696525` (yeast biosynthesis), `41418518` (mortadella reformulation), `40806581` (broad flavonoids sarcopenia review), and `40460617` (in silico antifungal docking).

#### 3. Trial Registry & Safety Check
- **ClinicalTrials.gov:** `NCT06005142` maps to `40904779`. `NCT06897462` (n=14, SRW Ndo1, completed 2025-07-01) has no PubMed readout yet, and `NCT07789223` (n=200, elénzia CONTROL®, recruiting, est. completion 2027-02) is ongoing.
- **Safety / Regulatory:** No FDA or EFSA safety alerts, recalls, or novel clinical hepatotoxicity signals were identified.

#### 4. Tier Rationale
Tier 2 remains appropriate: evidence rests on four small-to-moderate human RCTs focused on prediabetes/metabolic surrogates without independent large-scale replication, meta-analysis, or hard aging endpoints. Monitor `NCT07789223` and future independent RCTs in upcoming refresh cycles.

```json
{
  "new_pmids": [
    "38791260",
    "39557108",
    "40695043",
    "42740671"
  ]
}
```