<!-- task_key=evidence_refresh:otc:heat_killed_lactococcus_lactis_plasma_jcm_5805:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Scope & Existing Baseline
A live NCBI PubMed refresh (2024–2026) was run for *Lactococcus lactis* subsp. *lactis* JCM 5805 (`LC-Plasma`, `IMMUSE`), alongside a check for regulatory or post-marketing safety signals. The existing atlas baseline (Tier 2, 8 PMIDs) already incorporates the two landmark 2025 clinical publications:
- **PMID 41280892** (*Front Immunol* 2025; UMIN000054706): IPD meta-analysis of 8 RCTs (7 IPD + 1 report; 3 Kirin-employed co-authors) showing maintained pDC activation (n=619; CD86 SMD 0.37 [0.17, 0.57], HLA-DR SMD 0.47 [0.21, 0.73]) and modest reductions in cumulative cold-like symptom days per 28 days (n=555; cough MD −0.69 [−1.24, −0.14], feverishness MD −0.26 [−0.52, −0.0038]).
- **PMID 41138036** (*Infect Dis Ther* Dec 2025; PLATEAU, jRCTs071210097): multicenter double-blind RCT in 100 mild COVID-19 patients; primary 8-symptom total score was null, while secondary endpoints showed earlier day-4 viral load reduction (p<0.001), day-8 pDC increase (p=0.0498), and day-13 smell/taste recovery (p=0.030). Mild AEs (diarrhea, cough-variant asthma, urticaria) occurred in 3 (5.9%) LC-Plasma participants.

### Newly Published Evidence Added (`new_pmids`, 4 Verified)
1. **PMID 42188850** (*Trop Med Infect Dis* 2026 May 5; 11(5); PMC13211751; UMIN000053690) — **New human RCT**: Double-blind, placebo-controlled parallel-group trial in healthy Vietnamese medical students in clinical training (ages 20–30; n=110 randomized, 52 LC-Plasma vs 49 Control analyzed after pre-observation exclusions), 4 weeks at >1.0 × 10^11 heat-killed cells/day (50 mg) vs maltodextrin placebo. Daily WURSS-21 symptom intensity and total score showed **no significant between-group differences** (underpowered for severity). Chi-square person-day analyses favored LC-Plasma for cumulative fever-positive days (10 positive / 1,446 negative vs 20 / 1,263; OR 0.442 [0.208–0.941], p=0.029) and feeling-tired days (99 / 1,357 vs 144 / 1,228; OR 0.648 [0.507–0.828], p=0.001). Caveats: Kirin-funded with Kirin co-author, delayed trial registration (Feb 2024 after Nov 2023 recruitment start), potential non-independence in person-day chi-square testing, PBMC *MxA* mRNA only trended higher (p=0.095 in Results, vs stronger wording in abstract), and ex vivo DENV RNA suppression had wide variance (15.9 ± 38.6 vs 16.6 ± 33.0 × 10^5 copies, p=0.013).
2. **PMID 42964843** (*iScience* 2026 Nov 20; 29(11):118033) — **Mechanistic**: Identifies BDCA2-dependent phagocytosis and glycan recognition as key determinants enabling strain-specific LC-Plasma uptake and TLR9-dependent IFN-α induction in primary human pDCs and CAL-1 cells (all authors Kirin employees; patent applications filed).
3. **PMID 41373723** (*Int J Mol Sci* 2025 Nov 28; 26(23)) — **Ex vivo antiviral**: LC-Plasma-stimulated healthy human PBMC supernatants dose-dependently inhibited SARS-CoV-2 (Huh-7) and H1N1 (A549) replication via IFN-α and ISGs notably *MxA* (Kirin-funded, Kirin co-author).
4. **PMID 41156721** (*Microorganisms* 2025 Sep 26; 13(10)) — **Independent comparative postbiotic study (no COI declared)**: Among 5 commercial heat-killed postbiotics, only LC-Plasma was actively phagocytosed by pDCs and induced measurable IFN-α (73.8 ± 2.5 pg/mL) at the recommended daily dose.

### Additional Records Reviewed (Not Added to Cap)
- **PMID 39597693** (*Microorganisms* Nov 2024; Kirin-funded): Ex vivo PBMC antiviral effects vs DENV/CHIKV/ZIKV.
- **PMID 39490382** (*Clin Immunol* Dec 2024; 269:110382): Corrigendum to 2013 Sugimura et al. paper (not a retraction).
- **PMID 38976543** (*Am J Ther* Jul–Aug 2024): Case-report letter on verruca plana juvenilis.

### Safety & Tier Justification
No FDA, EFSA, or post-marketing safety alerts or recalls were identified for JCM 5805 in 2024–2026. The 2026 Vietnamese RCT supports the existing signal for modest URI symptom-day reduction while mirroring PLATEAU's null primary severity score and heavy industry sponsorship. Without independent large-scale Phase 3 trials or human aging/lifespan endpoints, **Tier 2 is confirmed**.

```json
{
  "new_pmids": [
    "42188850",
    "42964843",
    "41373723",
    "41156721"
  ]
}
```