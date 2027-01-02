<!-- task_key=evidence_refresh:otc:crocetin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch (90-day PubMed Refresh): Crocetin (`crocetin`, OTC)

**Verdict: CONFIRMED (Tier 3 retained)**  
Current citations reviewed: PMIDs `21112749`, `30477864`, `20537515`, `31394821`, `40400479`, `31667483`, `43225596`, and `43118941`. Live NCBI PubMed `esearch`/`efetch` sweeps (2024–2027) checked clinical trials, systematic reviews/meta-analyses, and safety/toxicity records. Web search was temporarily rate-limited (HTTP 429), so regulatory checks (FDA/EFSA) could not be polled externally during this run; all claims below are verified solely against NCBI PubMed XML records.

#### 1. New Human Clinical Trials (Not Qualifying for OTC Tier Upgrade)
- **PMID `42920967`** (Salari et al., *Avicenna J Phytomed* 2026;16(4):671–684): Triple-blind, placebo-controlled RCT in **n = 130** CKD patients undergoing elective PCI. Intervention: **IV trans-sodium crocetinate (TSC, 0.5 mg/kg pre-procedure) followed by oral crocetin tablets 3x/day for 5 days** (oral tablet dose not specified in abstract). Primary outcome contrast-induced nephropathy (CIN) fell from **24.6% to 7.7% (p = 0.009)**; BUN (p < 0.001), GFR (p < 0.05), CRP (p < 0.001), ACR (p < 0.05), and PAB (p < 0.05) favored treatment, with **no difference in SCr or adverse effects**.
- **PMID `41647447`** (Elahabadi et al., *Avicenna J Phytomed* 2026;16(1):130–141): Double-blind, placebo-controlled RCT in **n = 90** STEMI patients post-primary PCI. Intervention: **IV TSC (0.5 mg/kg pre-PPCI) + oral crocetin 7.5 mg tablets for 3 days**. Primary outcome (>=70% ST-segment resolution at 1 h) was higher vs placebo (p = 0.018), but **CTIMIFC, LVEF/LV remodeling, arrhythmias, and adverse effects showed no significant difference**.
- *Tier assessment*: Both trials demonstrate encouraging acute parenteral-first cardioprotection/nephroprotection signals, yet neither evaluates standalone chronic oral OTC crocetin or aging/longevity endpoints.

#### 2. New Systematic Reviews & Context Against Current Evidence
- **PMID `42594967`** (Ferrara et al., *J Evid Based Integr Med* 2026;31): Systematic review (Jan 2015–Jan 2025; 10 clinical trials from 529 citations) covering saffron (20–50 mg/day), crocin (5–15 mg/day), and crocetin (7.5 mg/day) over 6 weeks–12 months for AMD, POAG, DME, CSR, STGD1, and pediatric myopia. Concludes encouraging adjunctive efficacy and strong short-term safety, but calls for larger trials; most included trials used whole saffron or crocin rather than isolated crocetin.
- **PMID `41515122`** (Martinez-Perez et al., *Nutrients* 2025 Dec;18(1)): PRISMA 2020 systematic review (PROSPERO `CRD420251149727`, 9 RCTs) on myopia supplements. Aligns with existing PMID `43225596`: evidence for isolated crocetin relies on the single 2019 pediatric RCT (n = 69, 24 weeks; SER 0.08 D, p = 0.049; AL -0.03 mm, p = 0.046) and lacks strong proof of clinically meaningful slowing.
- **Existing standalone OTC trials remain modest/mixed**: Small sleep crossover RCTs (`20537515`, n = 21; `30477864`, n = 30 at 7.5 mg/day), pilot CAD data (`31667483`, n = 50 at 10 mg/day), and the 2025 CAD RCT (`40400479`, n = 50 at 10 mg/day x 8 weeks), which showed **null between-group ANCOVA** on primary hs-CRP (p = 0.695), leptin (p = 0.854), SOD (p = 0.520), MDA (p = 0.178), and AIP (p = 0.409), with only catalase reaching significance (p = 0.008). Existing AD review `43118941` confirms unbound human brain exposure remains unestablished.

#### 3. Safety & Preclinical Watchlist
- **No human clinical toxicity alerts or withdrawals** appeared in PubMed 2024–2026; adverse events were comparable to placebo in `42920967` and `41647447`.
- **PMID `41144239`** (Lai et al., *J Agric Food Chem* 2025;73(44):28359–28374): Repeated-dose in vitro (HepaRG, RPTEC/TERT1) and IVIVE assessment of gardenia yellow (44.96% crocin, converted 30.47% to crocetin). High-concentration crocetin triggered oxidative stress and mitochondrial dysfunction in hepatic/renal cells, though predicted human oral equivalent dose (1.43 g/kg bw/day for gardenia yellow) exceeded typical dietary exposure.
- **Low-weight preclinical/in silico records noted (not added to `new_pmids`)**: `42362977` (mitochondrial review), `42998052` (JAK2 docking/MD), `42789946` (multi-herb PCOS decoction/rat model), `42212217` (rat TSC/BPA hepatotoxicity), and `41114181` (mouse TNBC paclitaxel/CYP2J2 interaction — theoretical CYP2J2 caution worth monitoring).

**Conclusion**: Retain **Tier 3**. Upgrade to Tier 2 would require larger, independently replicated, standalone oral OTC crocetin RCTs demonstrating robust between-group primary outcomes over >=12 weeks.

```json
{
  "new_pmids": [
    "42920967",
    "41647447",
    "42594967",
    "41515122"
  ]
}
```