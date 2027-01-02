<!-- task_key=evidence_refresh:otc:clostridium_butyricum_cbm_588:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch Summary (`clostridium_butyricum_cbm_588`, OTC)

**Verdict: `CONFIRMED` at Tier 3.** Because the pre-fetched PubMed payload failed with HTTP 429, a live NCBI PubMed audit (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024–2026 was executed alongside a targeted regulatory web check (EU/EFSA/FDA safety alerts). No newly published phase 2/3 efficacy RCTs, high-certainty meta-analyses, or regulatory withdrawals warrant changing Tier 3 or the core verdict.

#### Comparison Against Existing Evidence (`current_pmids`)
The atlas entry already captures the landmark randomized phase 1 oncology trials in mRCC (`35228755`, `38942995`), the 2025 colorectal adenoma crossover RCT (`41425719`, n=398; ITT non-significant, PP significant), the 2025 phase 4 open-label perioperative CRC surgery RCT (`40633539`), *H. pylori* flora data (`16437727`), preclinical safety (`26437792`), and clinical bacteremia reports (`38413242`, `41971771`). Across 34 CBM 588 / MIYAIRI 588 PubMed records from 2024–2026, only 5 matched RCT/meta-analysis/phase 2–3 filters (`38942995`, `41425719`, and `40633539` already indexed; plus `39639791` [pilot RCT, n=15] and `42870820` [protocol only]).

#### Four Newly Verified Priority PMIDs Added (`new_pmids`)
- **PMID `43237618` (Dec 2026, *Oncologist*):** Systematic review and meta-analysis of 5 retrospective studies (n=446) evaluating probiotics in cancer patients receiving immune checkpoint inhibitors (ICIs) plus gastric acid suppressants (PPIs/P-CABs). Probiotic use correlated with longer PFS (HR 0.66; 95% CI 0.51–0.84; P=0.0009), but not OS (HR 0.65; 95% CI 0.28–1.53; P=0.33). Subgroups favored *C. butyricum*-containing probiotics, yet leave-one-out sensitivity removed significance after omitting any one of three studies, and certainty was very low (high ROBINS-E risk of bias).
- **PMID `43032982` (Nov 2026, *Foodborne Pathog Dis*):** Whole-archive genomic screen of 407 confirmed *C. butyricum* genomes (from 770 NCBI records, 411 deduplicated). While 12 genomes (2.95%) carried *bont/E* botulinum neurotoxin cassettes (E4/E5 lineages), both EU-authorized probiotic strains (MIYAIRI 588/CBM 588 and TO-A) were cluster-free and carried only chromosomal `catP` without adjacent mobile elements—reinforcing strain-level safety assessment.
- **PMID `41072599` (Feb 2026, *Ann Thorac Surg*):** Single-center retrospective cohort (n=529; 71 CBM 588 vs 458 control) using inverse probability weighting (IPW) after thoracoscopic lung resection. Perioperative CBM 588 was associated with lower organ/space SSI (OR 0.08; 95% CI 0.01–0.64; P=0.017) and all postoperative infections (4.2% vs 9.8% unadjusted; IPW OR 0.26; 95% CI 0.07–0.95; P=0.042), without differences in 30-/90-day mortality or IPW-adjusted stay.
- **PMID `39097326` (Aug 2024, *BMJ Case Rep*):** Fatal *C. butyricum* bacteremia and non-occlusive mesenteric ischemia in a man in his 70s after severe COVID-19 (ICU, dexamethasone + tocilizumab) taking MIYAIRI 588 fine granules for one month; SNP analysis confirmed identical isolates from blood and probiotic.

#### Additional Verified Context (Lower Tier / Protocol Only)
- `42870820` (Sep 2026, *Transl Lung Cancer Res*): MIYABRO single-arm phase II NSCLC protocol (n=20, pending results).
- `42346016` (Jun 2026, *BioTech*): Retrospective non-severe CDI cohort (n=53); MNZ+CBM 588 cure 69.2% vs 51.9% (p=0.196).
- `41993168` (2026, *Front Immunol*): Translational ICI study (n=38); increased Vδ2+CD69+ γδ T-cell activation (p=0.0041).
- `41108431` (Oct 2025, *Int J Colorectal Dis*): Retrospective SUDD study vs rifaximin (n=56 completers; relief 77.4% vs 44%, p=0.02; flares p=0.7).
- `40765260` (Aug 2025, *Cancer Rep*): Retrospective urothelial cancer + pembrolizumab cohort (n=44; 11 CBM 588).
- `40431311` (May 2025, *Microorganisms*): Open-label single-arm IBS-D study (n=205, 8 weeks + low-fiber diet); no serious adverse events.
- `39639791` (Mar 2025, *Minerva Gastroenterol*): Pilot abdominal surgery RCT (n=15).

#### Regulatory & Safety Assessment
No new safety withdrawal or restriction affects EU Novel Food-authorized CBM 588 (2014/907/EU). A separate strain (*C. butyricum* TO-A) received EU Novel Food authorization under Commission Implementing Regulation (EU) 2025/2233. Existing precautions against use in critically ill, severely immunocompromised, or hospitalized high-risk patients remain appropriate and supported by `39097326` alongside `38413242` and `41971771`. Tier 3 remains accurate pending phase 2/3 RCT readouts.

```json
{
  "new_pmids": [
    "43237618",
    "43032982",
    "41072599",
    "39097326"
  ]
}
```