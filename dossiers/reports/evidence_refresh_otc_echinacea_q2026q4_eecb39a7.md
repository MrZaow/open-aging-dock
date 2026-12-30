<!-- task_key=evidence_refresh:otc:echinacea:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: Echinacea (*Echinacea spp.*) — OTC (Tier 2)

**Verdict: `CONFIRMED` at Tier 2.**
Targeted review of the pre-fetched 2024–2026 PubMed queue, live NCBI PubMed queries (`esearch`/`esummary`/`efetch`), and regulatory safety status confirms that current Tier 2 placement and core evidence claims remain accurate. No major FDA, EMA, EFSA, or TGA safety alerts, recalls, or bans targeting standard oral *Echinacea* preparations were identified for 2024–2026.

#### 1. Existing Queue & Pre-Fetched 2026 Evidence
- **Oral safety meta-analysis (PMID `42951292`, *Planta Med*, Nov 2026; in `current_pmids`):** Across 48 clinical studies (*N* = 10,115; 2,396 AEs; no COI declared), AE incidence was slightly lower with *Echinacea* vs any control (22.7% vs 24.8%, *p* = 0.014) and vs placebo (29.1% vs 32.3%, *p* = 0.005); SAEs were rare and comparable (0.09% vs 0.08%, no fatal SAEs). EudraVigilance spontaneous reports were led by gastrointestinal (17.7%), skin/subcutaneous (16.1%), general (13.1%), and nervous system (10.3%) events.
- **Umbrella review (PMID `42839197`, *Phytother Res*, Dec 2026; in `current_pmids`):** Across 18 systematic reviews (13 high, 5 moderate AMSTAR-2 quality), *Echinacea* showed modest ARI benefits with no serious AEs reported (likely underreported), but primary-study flaws preclude strong clinical recommendations.
- **PK/bioactivity marker gap (PMID `43062555`, *Inflammopharmacology*, Dec 2026; in `current_pmids`):** Purified chicoric acid exhibits ~2% oral bioavailability in rats, undetectable human plasma caffeic acid conjugates after tablets, and zero clinical trials—confirming it is a quality marker rather than a validated active drug.
- **Excluded off-target/preclinical pre-fetched items:** `43114927` (chicoric acid cancer review), `42973790` (common carp), `30000867` (chamomile, 2006), `42828078` (selenium nanoparticles), `42806817` (broiler chickens), and `42795593` (in vitro ternary extract blend) do not alter human clinical tiering.

#### 2. Newly Verified 2024–2026 Human Evidence Added (`new_pmids`)
- **PMID `38667040` (*Antibiotics (Basel)*, Apr 2024 — ERA-PRIMA meta-analysis):** 30 trials (39 comparisons, *n* = 5,652). Reported lower monthly RTI occurrence (RR 0.68, 95% CI 0.61–0.77), recurrent infections (RR 0.60, 0.46–0.80), RTI complications (RR 0.44, 0.36–0.54), antibiotic need (RR 0.60, 0.39–0.93), and antibiotic days (IRR 0.29, 0.11–0.74; fresh alcoholic *E. purpurea* IRR 0.21, 0.15–0.28), with equal AE counts vs control. *Critical appraisal:* disclosed consulting honoraria from A.Vogel AG Switzerland for multiple authors temper upgrading beyond Tier 2.
- **PMID `40311928` (*Clin Nutr ESPEN*, Jun 2025 — Pediatric meta-analysis):** 9 RCTs (*n* = 3,169: 1,518 *E. purpurea* vs 1,651 placebo; no COI). Modest URTI benefit on duration (SMD −0.19, −0.30 to −0.09), incidence (RR 0.81, 0.75–0.87), and antibiotic use (RR 0.18, 0.13–0.25); lowered otitis media incidence (RR 0.56, 0.44–0.73) without shortening duration (*p* = 0.10). However, **AEs were moderately increased (RR 1.38, 1.08–1.78)**, though generally mild, with heterogeneity/publication bias.
- **PMID `41475897` (*Lupus Sci Med*, Dec 2025 — NIH-supported scoping review):** Screened 11,819 articles (469 included); placed *Echinacea* among the top 15 immunostimulatory herbs with multi-tier proinflammatory evidence (TLR, NF-κB/MAPK, IL-1β/IL-6/TNF-α/IL-12/IFN-γ) that may flare autoimmune skin diseases.
- **PMID `38999738` (*Nutrients*, Jun 2024 — Athlete meta-analysis):** 6 studies (*n* = 107; no COI). No statistically significant effect on EPO (ES −0.29, 95% CI −0.75 to 0.17, *p* = 0.05), VO₂max (ES −0.20, −0.60 to 0.21, *p* = 0.95), hemoglobin (95% CI −0.04 to 0.80), or hematocrit (95% CI −0.10 to 0.78).

#### 3. Additional Context (No Tier Change)
- **PMID `40872598` (*Pharmaceuticals*, Aug 2025):** VigiBase/scoping safety review noted rare SAE reports for *E. purpurea* with uncertain causality due to formulation heterogeneity.
- **PMID `38743584` (*Phytother Res*, Jul 2024):** 8-week RCT (*n* = 80 Korean adults, 200 mg/d 60% ethanolic *E. purpurea*, industry-affiliated) increased NK cytotoxicity/cytokines but showed **no change in WURSS-21 or MFS**.
- **PMID `39702335` (*Virol J*, Dec 2024):** Inpatient COVID-19 RCT (*n* = 40) showed no between-group differences in lung involvement (*p* = 0.320), cough (*p* = 0.347), or SpO₂.
- **PMID `42737476` (*Int J Mol Sci*, 2026):** Structured review emphasizing strictly preparation-dependent bioactivity rather than class-wide efficacy.

#### 4. Tier Rationale
Modest, formulation-dependent RTI and antibiotic-sparing signals are balanced by methodological heterogeneity, industry COI in the largest recent efficacy meta-analysis, mild pediatric AE elevation, null athletic/inpatient COVID-19 outcomes, and persistent autoimmune skin-flare precautions. Tier 2 remains appropriate; no atlas revision is required.

```json
{
  "new_pmids": [
    "38667040",
    "40311928",
    "41475897",
    "38999738"
  ]
}
```