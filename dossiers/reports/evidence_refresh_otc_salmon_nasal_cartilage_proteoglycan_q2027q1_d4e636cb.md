<!-- task_key=evidence_refresh:otc:salmon_nasal_cartilage_proteoglycan:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Q1 2027 Evidence Refresh — Salmon Nasal Cartilage Proteoglycan (Tier 3)

**Verdict: `CONFIRMED` (Tier 3 retained)**

Live NCBI PubMed (`esearch` / `esummary` / `efetch`) queries covering 2024–2027 (`salmon` + `proteoglycan`, plus `salmon nasal` / `Oncorhynchus keta` / plural variants) returned **14–18 recent records**, including **one previously unlisted human RCT** and **one Jan 2027 critical review**, plus preclinical OA/mechanistic papers and analytical/purification studies. No PubMed-indexed meta-analyses, systematic reviews, large independent multicenter Phase III trials, or safety alerts were found. *(Note: external web search was unavailable due to HTTP 429 quota exhaustion; regulatory status outside PubMed-indexed literature, such as non-indexed EFSA/FDA notices, was not independently scraped.)*

#### 1. Baseline Evidence (`current_pmids` — all verified)
- **PMID 28672901** (*Exp Ther Med*, Jul 2017): 16-week DB-RCT, 10 mg/day oral salmon nasal PG in knee joint discomfort without OA diagnosis. Reduced type II collagen degradation marker C1,2C vs placebo in high-pain (JKOM ≥41) and constant-pain subgroups (both p<0.05); PIICP rose non-significantly; no test-product-related AEs.
- **PMID 40613544** (*J Cosmet Dermatol*, Jul 2025): 56-day DB-RCT (n=66, ages 30–60, Chinese cohort), 20 mg/day oral PG. Significant improvements in facial elasticity, hydration, roughness, wrinkles, melanin, and brown spots (p<0.001 at days 28 & 56; most outcomes vs placebo significant by day 56). No COI declared.
- **PMID 41576106** (*PLoS One*, 2026): 90-day Sprague-Dawley rat oral toxicity study (+14-day recovery) of SCP Complex-LS (40% PG / 40% undenatured collagen). NOAEL = 41.2 mg/kg bw/day.
- **PMID 26875493** (*J Nutr Sci Vitaminol*, 2015): Rat OGTT/everted jejunal sac study suggesting attenuated glucose absorption via SGLT1 inhibition.

#### 2. Newly Verified PubMed Records (`new_pmids`)
- **PMID 38832051** (*Osteoarthr Cartil Open*, Sep 2024; `PMC11145540`; `NCT04998825`): 24-week DB-RCT of Proteoglycan F (10 mg/day *O. keta* nasal PG vs dextrin placebo; target recruitment n=72, 36/arm) in Kellgren-Lawrence II–III primary knee OA, **with background meloxicam (7.5 mg, up to 2 tabs/day) in both arms**. Higher ≥20% KOOS and ≥50% NRS pain response vs placebo; MRI WORMS reductions in subchondral bone marrow edema (`-2.27 [-4.0; -0.51]`) and subchondral bone cocoon (`-1.77 [-3.08; -0.46]`, p<0.05); no ultrasound difference; no significant urea, creatinine, AST, or ALT shifts across weeks 4–24. Authors explicitly conclude efficacy "should be viewed with caution" pending larger studies. No COI declared.
- **PMID 43262458** (*J Food Sci*, Jan 2027, Review — Wada & Toida): Critical review confirming human evidence remains limited and heterogeneous across endpoints, test materials often differ (e.g., co-extracted type II collagen), core protein is proteolyzed while CS chains persist in the gut with active absorbed species still undefined, and independent clinical replication and long-term safety trials remain insufficient.
- **PMID 41515292** (*Nutrients*, Jan 2026): Preclinical MIA-OA mouse study (180 C57BL/6J mice, SPG 50–100 mg/kg/day vs celecoxib); improved pain/Mankin scores, downregulated MMP-3/ADAMTS-4 and late IL-6 mRNA. Two authors affiliated with supplier Naturetech.
- **PMID 40899317** (*J Med Food*, Nov 2025): Preclinical HTB-94 chondrocyte + MIA-OA rat study showing reduced PGE2, NO, TNF-α, IL-1β, IL-6, MMPs, and apoptotic signaling.

*(Other non-added 2024–2026 PubMed records: preclinical MIA-OA rat study `39590787` [Nov 2024, industry-affiliated authors], UVB photoaging study `38355138` [Mar 2024, two errata `38684582`/`40016128`], `40979681` [mouse Listeria], `41686352` [intestinal epithelial cells], `39956058` [LC-MS/MS assay], `41405143` [purification review + erratum `41574456`].)*

#### 3. Tier Rationale
Adding `38832051` strengthens the human joint-health dossier (now three small/pilot RCTs: two joint, one skin), yet background NSAID co-therapy, cautious author framing, absence of systematic reviews/meta-analyses, absence of aging/mortality endpoints, and the Jan 2027 review (`43262458`) all support **retaining Tier 3** with zero new safety signals.

```json
{
  "new_pmids": [
    "38832051",
    "43262458",
    "41515292",
    "40899317"
  ]
}
```