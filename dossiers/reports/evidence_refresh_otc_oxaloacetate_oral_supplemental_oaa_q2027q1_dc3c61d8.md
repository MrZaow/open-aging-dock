<!-- task_key=evidence_refresh:otc:oxaloacetate_oral_supplemental_oaa:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (`q2027q1`)

**Verdict: `CONFIRMED` (Tier 3 retained)**

A live NCBI PubMed sweep (2024-01-01 to 2027-01-02; `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`), an errata/retraction check on all current clinical PMIDs, and a targeted FDA/EFSA safety scan confirmed that **no newly published human RCTs, systematic reviews, meta-analyses, retractions, or regulatory safety alerts** exist beyond the 8 citations already indexed on the Atlas entry.

### 1. Audit of Pre-Fetched & Existing Human Evidence
- **Already indexed (no duplicate addition):** `PMID 42948761` (*JCO Oncol Adv*, Jan 2026) — single-arm Phase II trial in early-stage breast cancer survivors (18 enrolled, 16 completed; 500 mg orally twice daily for 8 weeks). Reported FACT-Cog PCI change of +26.4 points (*p* < 0.0001), reduced total/mental fatigue (*p* < 0.0001), and improved physical function (*p* = 0.0003). GI adverse events led to 2 discontinuations; no serious adverse events. Single-arm design requires RCT confirmation.
- **Unrelated pre-fetched hits excluded:** `43222436` (microbial polyketide), `43107626` (BPA/vitamin E hepatotoxicity), `42782732` (murine breast cancer cell glutamine adaptability), `42753473` (herbal saponins/lung injury), `42646295` (mesoporous silica nanoparticles), `42599791` (tartaric acid in canine kidney cells), and `42531930` (diatom atrazine exposure).
- **Existing clinical anchors verified intact:**
  - `39664752` (RESTORE ME, *Front Neurol*, 2024; NCT05273372): Double-blind RCT, *n* = 82 ME/CFS, 2,000 mg/day × 3 months; >25% fatigue reduction vs ~10% control (intergroup *p* = 0.0039).
  - `41132887` (*Front Neurol*, 2025): Secondary analysis of the same 90-day ME/CFS RCT (*n* = 82); cognitive gain at day 60 (*p* = 0.034), fatigue-cognition coupling in OAA arm (β = −0.34, *p* < 0.0001), modest UP Time increase at day 30 (*p* = 0.044); day-90 responder difference non-significant (*p* = 0.10).
  - `40757370` (REGAIN, *Front Neurosci*, 2025): Double-blind RCT, *n* = 69 Long COVID, 2,000 mg/day × 42 days; **primary endpoint (CFQ fatigue) not significantly different between groups**, with secondary DSQ-SF burden (day 21) and cognitive gains.
  - `39940333` (*Nutrients*, 2025): PRISMA systematic review (14 studies, *N* = 809) concluding high risk of bias, small samples, and missing data prevent firm conclusions for dietary supplements in ME/CFS.
  - Earlier AD safety/PK (`32715609`, `27051598`) and mouse lifespan (`22451473`) entries show 0 linked retractions or errata.

### 2. Newly Verified Preclinical / Mechanistic Papers (`new_pmids`)
Four relevant 2025–2026 non-clinical papers warrant logging without altering human Tier 3 status:
1. **`42664297`** (*PLoS Biol*, Aug 2026) — *Mechanistic safety caveat:* Aberrant intracellular OAA buildup (from `PCK-1/PCK-2` or `GOT-2` disruption) binds CHCH-3/MIC19 and impairs IMMT-1/MIC60-dependent mitochondrial cristae remodeling in *C. elegans* and mammalian cells. This reflects genetic metabolic accumulation, not oral human supplementation, but warrants continued vigilance regarding chronic high-dose mitochondrial effects.
2. **`42370956`** (*Am J Physiol Cell Physiol*, Aug 2026) — Review examining OAA as a potent endogenous inhibitor of succinate dehydrogenase (Complex II) governed by membrane potential (ΔΨ) and NADH/NAD+ redox state.
3. **`41773066`** (*Diabetes Obes Metab*, May 2026) — Preclinical STZ-diabetic kidney disease mouse model (intraperitoneal OAA) and HK-2 cells indicating PHD2/HIF-1α-mediated restoration of mitochondrial homeostasis.
4. **`40983701`** (*Nat Microbiol*, Oct 2025) — Preclinical study showing cytosolic MDH1 senses intracellular OAA to scaffold ETS2/TAOK1-dependent TBK1 expression and antiviral type I interferon immunity in mice.

### 3. Regulatory & Safety Status
No dedicated FDA safety alert or EFSA safety ban was identified for oral oxaloacetate through 2026. Reported short-term human adverse events remain predominantly mild-to-moderate GI symptoms (e.g., 2 discontinuations in `42948761`), while long-term human safety, independent multicenter replication, and aging/mortality endpoints remain lacking. Tier 3 remains appropriate.

```json
{
  "new_pmids": [
    "42664297",
    "42370956",
    "41773066",
    "40983701"
  ]
}
```