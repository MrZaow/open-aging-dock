<!-- task_key=evidence_refresh:otc:rice_bran_tripeptide_leu_arg_ala:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Rice Bran Tripeptide (Leu-Arg-Ala)
**Date checked:** 2027-01-02 | **Scope:** OTC | **Current Tier:** 3 | **Verdict:** **CONFIRMED**

#### Search Coverage
Because the pre-fetched PubMed payload failed with HTTP 429, live verification was run directly against **NCBI PubMed** (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`), **Europe PMC** (including 2024–2026 forward citations of PMIDs `30925824` and `30609899`), **OpenAlex**, and **ClinicalTrials.gov API v2**. Targeted web search was rate-limited, so non-indexed regulatory agency pages (e.g., standalone FDA/EFSA bulletins) were not separately browsed.

#### 1. LRA-Specific Clinical & Mechanistic Literature (2024–2026)
- **Zero new LRA human RCTs or replication trials:** PubMed queries for `"Leu-Arg-Ala"[Title/Abstract]` (2019–2027) returned only the two already-indexed foundational papers (`30925824`, `30609899`) plus an unrelated oat bran study (`37297512`).
- **Lead-group output:** Author tracking for `Shobako N` (2020–2027; 10 indexed papers) shows no follow-up human RCT on LRA; later work shifted to other nutrition/public-health topics and a separate mouse-cognition peptide (*rice-memolin*, `36807368`, 2023).
- **Trial registries:** ClinicalTrials.gov v2 returned no registered interventional studies testing `Leu-Arg-Ala` or LRA-standardized rice bran peptide.
- **Unchanged core human evidence:** The sole LRA-specific RCT remains **PMID `30925824`** (Ogawa et al., *Nutrients* 2019): double-blind, placebo-controlled, 100 adults recruited (87 completed) with high-normal BP or grade 1 hypertension, taking processed rice bran tablets standardized to 43 μg LRA/day for 12 weeks. SBP at 12 weeks was lower vs placebo with a borderline threshold (`p = 0.0497`), and no serious adverse events were observed. Lack of independent replication and the non-isolated supplement matrix justify keeping **Tier 3**.

#### 2. Relevant Indirect Context (Verified Live on PubMed)
- **Whole rice bran meta-analysis — PMID `41009614`** (Tantayakhom et al., *Int J Mol Sci* 2025; cites `30925824`): 26 RCTs (n = 1,255) in metabolic syndrome reported pooled reductions in SBP (WMD −3.336 mmHg, `p = 0.0006`), DBP (WMD −3.145 mmHg, `p = 0.015`), HbA1c (−0.199%, `p = 0.003`), total cholesterol (−13.594 mg/dL), and LDL-C (−14.580 mg/dL), plus HDL-C (+3.074 mg/dL). Because trials used heterogeneous whole rice bran rather than LRA-standardized peptides, this does not upgrade LRA itself. By contrast, an 8-week open-label RCT of 15 g/day brown rice bran powder (n = 50; **PMID `39775811`**, *Food Funct* 2025) improved metabolic/lipid markers without significant blood pressure change.
- **Peptide mechanism & translation reviews:** **PMID `41540837`** (*Cell Biochem Funct* 2026; cites `30925824` and `30609899`) discusses eNOS upregulation and renin inhibition while highlighting limited in vivo validation. **PMID `41829173`** (Adebayo et al., *Foods* 2026; cites `30925824`) and **PMID `42738998`** (Czernicka et al., *Nutrients* 2026; cites `30925824`) underscore bioavailability hurdles and the persistent gap between peptide discovery and replicated human clinical substantiation.

#### 3. Safety & Quality Context
No new human clinical safety alerts for LRA were identified in PubMed. Standing matrix-level precautions remain relevant: **PMID `40467237`** (Ma et al., *Food Res Int* 2025) examined mineral and arsenic bioaccessibility across milled rice, brown rice, and rice bran, reinforcing the heavy-metal monitoring caution already noted via **PMID `30211953`**. Separately, a cellular study (**PMID `41217217`**, *J Agric Food Chem* 2025) reported that digestion products of *oxidized* rice bran protein increased oxidative/inflammatory signaling in vitro, underscoring raw-material storage/oxidation control rather than establishing clinical harm.

#### Verdict Rationale
Core human efficacy claims, limitations, safety caveats, and Tier 3 classification remain fully accurate. Only indirect matrix-level updates and secondary reviews appeared in 2024–2026; no tier upgrade or core-copy revision is warranted.

```json
{
  "new_pmids": [
    "41009614",
    "41540837",
    "41829173",
    "40467237"
  ]
}
```