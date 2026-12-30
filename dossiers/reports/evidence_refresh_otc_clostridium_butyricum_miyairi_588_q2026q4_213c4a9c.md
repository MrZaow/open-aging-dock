<!-- task_key=evidence_refresh:otc:clostridium_butyricum_miyairi_588:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Search Verification
PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) was queried on 2026-12-30 for `Clostridium butyricum MIYAIRI 588` / `CBM588` publications from 2024–2026 (33 records total), alongside targeted checks for 2023–2026 RCTs, systematic reviews, meta-analyses, and FDA/EFSA safety actions. No new double-blind Phase 2/3 RCT, no meta-analysis, and no FDA or EFSA safety alert or recall were identified beyond the evidence already indexed in `current_pmids`.

### Existing Anchor Evidence Remains Valid (Tier 3)
The indexed bibliography already captures the strongest randomized CBM588 human evidence: the 2025 colorectal adenoma recurrence crossover RCT (PMID 41425719, n=398; first-year ITT differences non-significant at p=0.10 and p=0.26, significant only in PP), the 2025 open-label Phase 4 perioperative colorectal cancer RCT (PMID 40633539), the two *Nat Med* randomized Phase 1 metastatic renal cell carcinoma immunotherapy trials (PMIDs 38942995 and 35228755), and the 2024 *Emerg Infect Dis* WGS bacteremia study (PMID 38413242, 5/6,576 positive blood cultures = 0.08%, 4 linked to MIYA-BM). None of the newly published records alter this overall Tier 3 evidence grade (promising adjunctive GI/oncology/perioperative signals, still lacking definitive Phase 2/3 blinded RCT confirmation).

### Notable Newly Verified 2024–2026 Publications
- **Genomic strain-level safety (PMID 43032982, 2026 Nov, *Foodborne Pathog Dis*):** Whole-archive screening of 407 confirmed *C. butyricum* genomes (from 770 NCBI taxid 1492 records deduplicated to 411, 4 mislabeled excluded) detected `bont/E` neurotoxin clusters in 12/407 genomes (2.95%, E4/E5 lineages). Crucially, both EU-authorized probiotic strains (CBM588 and TO-A) were `bont`-cluster-free, carrying only `catP` in a conserved chromosomal locus without adjacent mobile elements.
- **Serious adverse event case reports (PMID 41971771, 2026 Apr, *DEN Open*; PMID 39097326, 2024 Aug, *BMJ Case Rep*):** PMID 41971771 describes severe *C. butyricum* bacteremia with sepsis and multiorgan failure (recovered after intensive care/antibiotics) following EUS-guided drainage for walled-off pancreatic necrosis after stent dislodgement, consistent with oral CBM588 use (strain identity not WGS-confirmed in abstract). PMID 39097326 reports fatal bacteremia and non-occlusive mesenteric ischemia post-severe COVID-19, SNP-confirmed identical to CBM588 fine granules. Both reinforce existing caution (PMID 38413242) in critically ill or hospitalized patients with compromised mucosal barriers or invasive GI drainage.
- **Adolescent *H. pylori* eradication cohort (PMID 42604572, 2026 Jul-Aug, *Helicobacter*):** Prospective Kyoto screen-and-treat cohort (2015–2023; 50,031 targeted). Eradication improved from 76.5% (PAC, 2015) to >93.8% (PAM, 2016 onward), exceeding 96.0% after adding CBM588 in 2017, with no serious adverse events. Non-randomized sequential design limits causal attribution.
- **Perioperative thoracic surgery cohort (PMID 41072599, 2026 Feb, *Ann Thorac Surg*):** Single-center retrospective cohort (n=529; 71 perioperative CBM588 vs 458 historical control). After inverse probability weighting, CBM588 was associated with lower organ/space SSI (OR 0.08, 95% CI 0.01–0.64, p=0.017) and total postoperative infections (unadjusted 4.2% vs 9.8%; IPW OR 0.26, 95% CI 0.07–0.95, p=0.042).
- **Other exploratory human studies:** Non-significant CDI adjunct cohort (PMID 42346016, n=53; cure 69.2% vs 51.9%, p=0.196); single-arm IBS-D study (PMID 40431311, n=205, 8 wk with low-fiber diet, no SAEs); retrospective SUDD comparison vs cyclic rifaximin (PMID 41108431, n=56 completed 12 mo; symptom relief 77.4% vs 44%, p=0.02; flares 19.4% vs 20%, p=0.7); retrospective urothelial carcinoma ICI cohort (PMID 40765260, n=44); small pilot colorectal surgery RCT (PMID 39639791, n=15, combined with *B. longum* ES1); and MIYABRO Phase II NSCLC protocol only (PMID 42870820).

### Verdict Rationale
Verdict is **CONFIRMED** at Tier 3. Newly published 2025–2026 evidence is observational, retrospective, single-arm, or case-level and reinforces both the existing clinical promise and known mucosal-barrier bacteremia precautions. No regulatory safety alert exists; EU Novel Food authorization remains intact for CBM588 and was expanded to strain TO-A in 2025. Four highest-value new PMIDs are added for living-evidence monitoring.

```json
{
  "new_pmids": [
    "43032982",
    "41971771",
    "42604572",
    "41072599"
  ]
}
```