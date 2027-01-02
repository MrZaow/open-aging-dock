<!-- task_key=evidence_refresh:otc:ashitaba_angelica_keiskei_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed surveillance (2024–2027, 29 total *Angelica keiskei*/ashitaba records and 15 filtered chalcone records) and regulatory/registry checks confirm that **Tier 3 remains appropriate**. No new human RCTs, systematic reviews, meta-analyses, or adverse safety alerts have been published since the already-indexed evidence base.

### Human Clinical Evidence (Unchanged)
Across all publication years, PubMed indexes **exactly 3 RCTs** on *Angelica keiskei*—all three are already in `current_pmids`:
- **PMID 38557440** (*Int J Food Sci Nutr*, Jun 2024): 12-week double-blind RCT in 42 overweight adults (BMI 25 to <30) using 16 mg/day encapsulated ashitaba chalcone (10.1 mg 4-hydroxyderricin + 5.9 mg xanthoangelol) vs placebo; reduced CT visceral fat area at week 12 (*p* < 0.05) and waist circumference at weeks 8 and 12 (*p* < 0.05, *p* < 0.01).
- **PMID 31283957** (*J Ethnopharmacol*, Oct 2019) and **PMID 25531033** (*J Med Food*, Feb 2015): earlier metabolomics/liver-marker RCTs.
- No active or newly completed human trials beyond NCT00721643 (the older polyphenol absorption study matching **PMID 25324936**) were found on ClinicalTrials.gov.

### Safety & Regulatory Watch
- **EFSA Novel Food opinion (already indexed, PMID 38469361, Mar 2024)** assessed ashitaba sap (1%–2.25% chalcones, <0.01% furanocoumarins; 30% sap powder / 70% cyclodextrins): no genotoxicity concern, safe dose 0.5 mg/kg bw/day of the marketed product—corresponding in adults (excluding pregnant and lactating women) to 35 mg/day of the marketed product and up to **137 mg/day of the novel food**, substantially below the applicant's 780 mg/day proposal. Commission Implementing Regulation (EU) 2024/2061 codified this EU authorization cap.
- **Human safety review (new, PMID 38357325, *Heliyon*, Jan 2024)** synthesized 55 articles and reported only mild or no adverse events in human metabolic/liver studies, though sample sizes remain small and long-term dosing data are sparse.
- **Literature integrity note:** **PMID 41123081** (*Cell Biochem Funct*, Oct 2025) retracted a 2019 xanthoangelol hepatocellular carcinoma *in vitro* autophagy paper due to duplicated figures. It is not in `current_pmids` and does not affect the clinical/safety dossier, but reinforces caution around preclinical oncology claims.
- No FDA bans, hepatotoxicity case clusters, or EFSA safety withdrawals were identified. (US GRN 001012 remains a standard GRAS docket review context rather than an active ban.)

### Notable New Preclinical Evidence (2024–2027)
Four verified PMIDs are recommended for `new_pmids` to capture the strongest recent translational and review context without altering Tier 3:
- **PMID 38357325** (*Heliyon*, Jan 2024): narrative review of *A. keiskei* pharmacology, human efficacy, and safety.
- **PMID 38390941** (*Redox Rep*, Dec 2024): *A. keiskei* water extract in 48-week-old mice (30 days) lowered glucose, improved muscle strength/gait, raised serum GSH/SOD, and reduced cardiac pigmentation.
- **PMID 38176315** (*Redox Biol*, Feb 2024): isolated 4,4'-dimethoxychalcone (DMC) acted as a candidate senolytic via FECH inhibition and ferritinophagy in old mice, reducing hepatic SASP markers (IL-6, IL-1β, CXCL-10, MMP12) and improving motor coordination.
- **PMID 43193043** (*Food Res Int*, Jan 2027 issue): DMC (oral gavage or IP) attenuated age-related muscle atrophy and fibrosis in naturally aged mice alongside gut microbiota and NF-κB pathway shifts.

Additional verified mouse/mechanistic studies (not added to cap `new_pmids` at 4) include **PMID 38267744** (LKB1/AMPK GLUT4 uptake, Mar 2024), **PMID 39924833** (4-HD GLP-1 secretion in mice, Mar 2025), **PMID 41620006** (DMC in 5×FAD Alzheimer's mice, Feb 2026), and **PMID 42892144** (xanthoangelol-enriched extract in MASLD mice, Dec 2026). None test standardized *A. keiskei* extracts for human longevity endpoints; Tier 3 remains accurate.

```json
{
  "new_pmids": [
    "38357325",
    "38390941",
    "38176315",
    "43193043"
  ]
}
```