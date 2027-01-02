<!-- task_key=evidence_refresh:otc:bifidobacterium_bifidum_bgn4_and_b_longum_bori:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3, OTC)

Live PubMed screening and regulatory safety review through January 2, 2027 confirm that **Tier 3** remains appropriate for *Bifidobacterium bifidum* BGN4 and *B. longum* BORI. No new human randomized controlled trials (RCTs), meta-analyses, systematic reviews, or clinical safety alerts were published beyond the already indexed evidence base.

### Search Scope
- Live NCBI PubMed `esearch`/`esummary`/`efetch` queries covering `BGN4`, `BORI`, `Bifidobacterium`, `BIFIDO[Affiliation]` (2024–2027), and safety keywords (`bacteremia`, `sepsis`, `adverse event`, `case report`, `recall`).
- Targeted regulatory/safety web search for FDA GRAS notices, EFSA references, and 2024–2026 adverse-event alerts.

### Review of Current Human Evidence (`current_pmids`)
- **Older-adult cognitive/gut-brain RCT**: The core dual-strain multicenter RCT (PMID `32300799`, 2021; `N = 63` healthy adults ≥65 years, 12 weeks) reported improvements in mental flexibility, stress scores, serum BDNF, and gut microbiota profile; its secondary metabolomics analysis (PMID `37150125`, 2023) found a 1.91-fold increase in indole-3-propionic acid positively correlated with serum BDNF (`r = 0.28`, `P < 0.05`). Independent replication in larger, multi-region cohorts is still lacking.
- **2026 single-strain RCT (already indexed)**: PMID `42116047` (May 2026, *Nutrition & Metabolism*, `KCT0010817`) tested single-strain *B. bifidum* BGN4 (`9 × 10⁹` CFU/day, 8 weeks, `N = 60` enrolled, 58 completers with excess adiposity). The **primary outcome (`hs-CRP`)**, BMI, and body fat percentage were **null**. Secondary between-group reductions were reported for serum zonulin (`-1.61 ± 2.69 ng/mL`), TNF-α (`-0.17 ± 0.26 pg/mL`), and fasting insulin (`-3.52 ± 10.25 μIU/mL`), with no adverse effects. This mixed single-strain result does not justify upgrading the dual-strain Tier 3 rating.
- **Other indexed clinical/safety records**: Hemodialysis inflammation pilot (`34974660`, 2022; `N = 22`), safety dossier (`29747442`, 2018), infant rotavirus (`28813007`, 2017), IBS (`20431731`, 2009), and eczema primary prevention (`19840300`, 2010).
- **Excluded screening hits**: Recent BIFIDO-affiliated papers tested other strains—e.g., PMID `40512445` (Mar 2026 halitosis RCT) used *L. gasseri* HHuMIN D + *L. paracasei* OK, and PMID `40871454` (Aug 2025) used *L. plantarum* LRCC5264 + *B. longum* RAPO.

### Newly Verified Preclinical Additions (`new_pmids`)
Four verified mechanistic/preclinical papers not in `current_pmids` are flagged for bibliography completeness (none alter the human tier):
- **`43064882`** (Nov 2026, *Daru*): BGN4-derived intestinal metabolite 6-hydroxynicotinic acid alleviated liver injury, oxidative stress, and hepatocyte ferroptosis in high-fat-diet MAFLD mice and in vitro via the Nrf2/SREBP1/CYP2E1 axis.
- **`42183993`** (Sep 2026, *Probiotics Antimicrob Proteins*): *B. bifidum* BGN4 enhanced NK cell cytotoxicity, macrophage activation, and immune recovery in cyclophosphamide-induced immunosuppressed mice.
- **`37723650`** (Jan 2024, *J Investig Med*): *B. bifidum* BGN4 fractions reduced palmitic acid-induced hepatocyte ferroptosis in LO2 cells by inhibiting SREBP1 nuclear translocation and CYP2E1 transcription.
- **`38020091`** (2023, *Front Med*): Combined *B. bifidum* BGN4 and *B. longum* BORI attenuated intestinal and renal inflammation and fibrosis in aged mice undergoing AKI-to-CKD ischemia-reperfusion (without improving intestinal leakage).

### Safety & Regulatory Status
- **No new safety signals**: No PubMed case reports or regulatory alerts link BGN4 or BORI to bacteremia, sepsis, or serious adverse events during 2024–Jan 2027.
- **Regulatory baseline unchanged**: FDA GRAS "no questions" notices remain **GRN 813** (*B. longum* BORI, June 21, 2019) and **GRN 814** (*B. bifidum* BGN4, June 25, 2019). Per PMID `29747442`, both strains lack hemolytic, mucin-degrading, ammonia, and histamine/tyramine/cadaverine activity; BGN4 gentamicin resistance above the EFSA cut-off and BORI chromosomal `tet(W)` tetracycline resistance were non-transferable in conjugation assays.

### Rationale
Human evidence remains limited to small trials with no independent replication or meta-analysis, and the newest 2026 single-strain RCT (`42116047`) missed its primary endpoint (`hs-CRP`). Retain **Tier 3** until larger, independently replicated human RCTs with prespecified primary aging or clinical endpoints emerge.

```json
{
  "new_pmids": [
    "43064882",
    "42183993",
    "37723650",
    "38020091"
  ]
}
```