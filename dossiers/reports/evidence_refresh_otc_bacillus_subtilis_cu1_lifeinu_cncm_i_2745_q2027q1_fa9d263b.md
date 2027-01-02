<!-- task_key=evidence_refresh:otc:bacillus_subtilis_cu1_lifeinu_cncm_i_2745:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed & Registry Refresh (Q1 2027)

**Verdict: CONFIRMED (Tier 3 retained)**

Targeted NCBI PubMed (`esearch`/`esummary`/`efetch`) and ClinicalTrials.gov checks for *Bacillus subtilis* CU1 (also searched as `CNCM I-2745`, `LifeinU`, `BSCU1`, and `CU-1`) identified **no new human RCTs, meta-analyses, or CU1-specific regulatory restrictions/recalls** published after PMID 39151920 (August 2024).

#### 1. Comparison Against Existing Tier 3 Evidence
- **Core human aging/immune evidence (unchanged):**
  - PMID 26640504 (2015, *Immun Ageing*) remains the sole elderly RCT with clinical infection endpoints (n=100, ages 60–74, 2×10⁹ spores/day intermittently over 4 months): primary CID symptom-days endpoint was null (5.1 vs 6.6 days, P=0.2015); a predefined n=44 subset showed higher fecal/salivary sIgA and a post-hoc reduction in respiratory infections.
  - PMID 27825987 (Feb 2017, *Regul Toxicol Pharmacol*) documents genomic/in vitro safety and clinical tolerability across liver/kidney markers, CBC, hemodynamics, and vital signs in healthy elderly subjects.
  - PMID 39151920 (Aug 2024, *Benef Microbes*, 15:659–678; NCT05403398; already tracked) evaluated 88 adults/older adults given 2×10⁹ CFU/day for 4 weeks: fecal sIgA did not change significantly, whereas peripheral myeloid cells, monocyte CD69, type I interferon/phagocytosis gene clusters, ex vivo LPS-stimulated cytokines, and monocyte phagocytosis increased, and basal serum cytokines (IL-10, TNF-α, MIP-1α, IL-8) decreased in the elderly subgroup.
  - Supporting tracked citations remain intact (PMIDs 34200435, 34557395, 21315976, 9431982).
- **Regulatory watch:** PMID 41583337 (Jan 2026, *EFSA J* 24:e9823; already tracked) remains the most recent PubMed-indexed EFSA QPS list update (covering Oct 2022–Sep 2025 notifications, with streamlined strain-level qualifications and revised antimicrobial-resistance guidance). No newer EFSA QPS update or CU1-specific FDA/EFSA alert was found.
- **ClinicalTrials.gov:** NCT05403398 (completed Oct 2022; published as PMID 39151920) is the only registered trial specifying CU1/CNCM I-2745/BSCU1. NCT07377942 (Bioagile Therapeutics, n=46, ages 18–50) evaluates a generic *B. subtilis*-based product without naming CU1 and was excluded.

#### 2. Newly Verified PMIDs Added (`new_pmids`)
- **PMID 41344762** (Apr 2026, *Food Microbiol*, 135:104970) — **Strain-specific, preclinical:** Levan exopolysaccharide (β-(2,6)-linked Fruf) produced by *B. subtilis* CU1 inhibited human norovirus GII.4 replication in a **zebrafish** model via high-avidity binding (not observed with *B. subtilis* R0179 or *L. plantarum* 299V, nor against GII.2/GII.17), with yield validation in fermented carrot juice. Mechanistically notable, but non-human evidence does not alter Tier 3 clinical status.
- **PMID 41018695** (Sep 2025, *Open Forum Infect Dis*, 12:ofaf574) — **Species-level safety context (not CU1):** Retrospective single-center study (Japan, 2016–2023) found 69/70 *B. subtilis* blood-culture isolates were *B. subtilis* var. *natto*; 25/70 (36%) met criteria for true bacteremia (median age 79 y), with 28% requiring urgent intervention and 16% 30-day mortality.
- **PMID 41612523** (Jan 2026, *Emerg Infect Dis*, 32:28–33) — **Species-level safety context (not CU1):** Among 5,034 children receiving probiotics after cardiac surgery (China, 2019–2024), 6 developed probiotic-associated bacteremia (*B. subtilis*, *B. licheniformis*, *L. rhamnosus*) in the setting of complex congenital heart disease and central venous catheters (3 without direct exposure, suggesting cross-contamination/line transmission); all cleared with antibiotics (1 death from underlying cardiac disease).

#### 3. Clinical & Tier Rationale
Tier 3 accurately reflects modest, primarily biomarker/immunomodulatory human evidence for *B. subtilis* CU1 without replicated clinical-endpoint RCTs or meta-analyses. The two new species-level bacteremia papers are non-CU1 strains but reinforce the existing immunocompromised/central-line precaution already anchored by PMID 9431982.

```json
{
  "new_pmids": [
    "41344762",
    "41018695",
    "41612523"
  ]
}
```