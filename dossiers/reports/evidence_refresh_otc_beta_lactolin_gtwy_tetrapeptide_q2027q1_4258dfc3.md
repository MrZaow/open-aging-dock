<!-- task_key=evidence_refresh:otc:beta_lactolin_gtwy_tetrapeptide:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Beta-Lactolin (GTWY Tetrapeptide)

**Verdict:** `CONFIRMED` at **Tier 3** (no change to tier or core verdict).

#### 1. Search Scope & Verification Notes
- Live NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` queries (all-time and 2024–2027) covered `beta-lactolin`, `GTWY`, `Gly-Thr-Trp-Tyr`, whey-peptide cognitive/anxiety terms, Kirin-affiliated publications (2024–2027), and safety/adverse-event keywords. Total β-lactolin/GTWY-specific records on PubMed: **17** (3 dated 2024–2027).
- Cross-checked via **Europe PMC** (15 full-text mentions 2024–2027) and **ClinicalTrials.gov v2 API** (0 registered trials matching lactolin/GTWY; prior Japanese trials use UMIN, e.g., `UMIN000030461`).
- Note: the web-search tool hit an HTTP 429 quota error during this run, so FDA/EFSA web announcements could not be independently scraped outside PubMed/Europe PMC/ClinicalTrials.gov.

#### 2. Recent Human RCT Check (2024–2026)
No new human RCTs or meta-analyses specifically testing β-lactolin (GTWY) were published after the two recent RCTs **already included** in `current_pmids`:
- **PMID 39560119** (*Nutr Neurosci*, Jul 2025; epub Nov 2024; n = 48, ≥50 y with MCI, 1.8 mg/day × 24 wk): **No significant between-group differences** on primary outcomes (MMSE-J or MoCA-J). Only intra-group MoCA-J delayed recall (12 wk p = 0.0256, 24 wk p = 0.0175) and female-only MoCA-J total at 24 wk (p = 0.0253) reached significance; enrollment fell below target.
- **PMID 39379481** (*Sci Rep*, Oct 8, 2024; n = 60, 45–64 y, 1.6 mg/day × 6 wk): borderline between-group improvements in trait anxiety (STAI, p = 0.046) and subjective stress (PSS, p = 0.043), alongside SF-36 vitality/mental health and salivary IgA. Kirin-employed authors and sponsor.

Earlier baseline entries remain unchanged in scope: integrated analysis of 3 RCTs (**PMID 35166303**, 2022) showed cued recall benefit (g = 0.33; 95% CI 0.10–0.55) with non-significant total memory score (g = 0.17; 95% CI -0.09–0.43), plus small NIRS/EEG/cognition trials (**PMID 33814437**, **33525551**, **32989176**, **31068787**, **30011836**).

#### 3. Newly Verified β-Lactolin/GTWY PMIDs (Not in `current_pmids`)
- **PMID 42785177** (*Biochem Biophys Res Commun*, Oct 29, 2026; Kirin-supported/co-authored): Identifies **prohibitin 2 (PHB2)** as a direct binding partner of GTWY in human neuroblastoma SH-SY5Y cells. GTWY increases prohibitin complex abundance (blue native PAGE) without changing PHB1/PHB2 expression, and PHB2 knockdown abolishes GTWY's mitochondrial protective effect. Mechanistically informative, but strictly preclinical.
- **PMID 34497823** (*Front Nutr*, 2021; Kirin-funded/co-authored): 20-month-old mice fed β-lactolin for 3 months had reduced microglial activation, cytokines (TNF-α, MIP-1α, MCP-1), cytochrome c, hippocampal atrophy, and improved object recognition.
- **PMID 35319792** (*FASEB J*, Apr 2022; Kirin): Aβ-treated HT22 cells and hiPSC-derived AD neurons showed increased mitofusin-2, respiration, ATP, and preserved mitochondrial morphology.

#### 4. Broader Contextual Reviews (2026, not added to `new_pmids`)
- **PMID 43177552** (*Foods*, Nov 26, 2026): Whey bioactive peptide review emphasizing limited human evidence linking hydrolysate effects to individual sequences and limited human bioavailability data for delivery systems.
- **PMID 41822303** (*Front Aging*, 2026): Dairy-intake meta-analysis in older adults (≥60 y; 5 RCTs n = 369, SMD = 0.45, 95% CI 0.30–0.60, driven by fermented/fortified dairy; observational OR = 0.95, 95% CI 0.89–1.02). Contextual only; does not isolate GTWY.

#### 5. Safety & Tier Rationale
No safety alerts, toxicity signals, or withdrawals appeared in PubMed or Europe PMC. Because all human RCTs remain single-sponsor (Kirin Holdings, patent holder), modest in size, and include a null inter-group MCI primary endpoint (**PMID 39560119**), neither upgrading to Tier 2 nor downgrading to Tier 4 is warranted. **Tier 3 is confirmed.**

```json
{
  "new_pmids": [
    "42785177",
    "34497823",
    "35319792"
  ]
}
```