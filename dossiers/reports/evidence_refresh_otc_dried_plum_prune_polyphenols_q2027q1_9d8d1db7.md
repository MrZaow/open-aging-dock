<!-- task_key=evidence_refresh:otc:dried_plum_prune_polyphenols:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (90-Day Watch — `dried_plum_prune_polyphenols`, Tier 3)

Live NCBI PubMed queries (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`, 2024–2027) and regulatory searches were run after the pre-fetch returned HTTP 429. Existing citations (`35798020`, `38349471`, `21736808`, `34714130`, `42123941`, `38490532`) were audited alongside new human clinical publications.

### Key Newly Verified Studies (`new_pmids`)
- **PMID 42958323** (*Nutr J*, 2026 Aug 1; Ataei Kachouei et al., PROSPERO CRD420250655812) — Systematic review (7 RCTs) and random-effects meta-analysis (6 RCTs, n = 558). Prune intake had **no significant effect on BMD** across skeletal sites (WMD = 0.001 g/cm²; 95% CI: -0.005 to 0.007; I² = 0.0%) and no effect on BALP, IGF-1, or P1NP, but **significantly lowered TRAP-5b** (WMD = -0.365 U/L; 95% CI: -0.636 to -0.095; I² = 65.1%). Authors note that the resorption-marker reduction did not translate into measurable pooled BMD gain.
- **PMID 42356242** (*Nutrients*, 2026 Jun 9; Ormsbee et al.) — One-year RCT in older men with or susceptible to osteopenia (n = 59, aged 55–80 y) receiving 0, 50, or 100 g/d prunes plus 450 mg elemental calcium and 800 IU vitamin D3 in all arms. **No significant total or lumbar spine BMD or CRP benefit** beyond calcium + vitamin D3. Secondary markers (smaller OPG decline in both prune arms; smaller TRAP-5b increase at 100 g/d vs control) were explicitly exploratory.
- **PMID 37984741** (*J Nutr*, 2024 May; Damani et al., NCT02822378) — Secondary immune/inflammatory analysis of The Prune Study (n = 235 recruited, n = 183 completed). Unchanged hs-CRP, TAC, 8-isoprostane, and plasma cytokines, but **reduced LPS-stimulated PBMC TNF-α** at 50 g/d (-4.4% ± 43.0% vs 24.3% ± 70.7%, P < 0.01), **reduced IL-1β, IL-6, and IL-8** at 100 g/d (all P < 0.05), and **lower circulating activated monocytes** at 100 g/d (-1.8% ± 4.0% vs 0.1% ± 2.9%, P < 0.01).
- **PMID 38706560** (*Front Nutr*, 2024; Simpson et al.) — Post-hoc microbiome analysis of the 12-month postmenopausal RCT comparing hip-BMD responders (n = 20, ≥+1%) vs non-responders (n = 32, ≤-1%). Responders had lower IL-1β and TNF-α, higher alpha diversity (Shannon, Faith PD; P < 0.05), distinct beta diversity (unweighted UniFrac; P < 0.04), and higher *Oscillospiraceae* and *Lachnospiraceae* abundance (P < 0.05).

### Additional Verified Context (2024–2025)
- **Lipids:** Meta-analysis of plum products (PMID **38726435**, *Food Sci Nutr* 2024) reported lower LDL (WMD = -12.50 mg/dL; 95% CI: -22.06 to -2.94; p = 0.010; very low to moderate certainty) with nonsignificant overall TG, TC, and HDL.
- **Young women on oral contraceptives:** 12-mo RCT (n = 90, NCT04785131; PMID **39310666**, *Curr Dev Nutr* 2024) showed no between-group DXA BMD differences, though distal tibia trabecular density declined only in the OC-only arm (P = 0.016).
- **Bowel / GI motility (whole-food matrix):** BDA 2025 chronic constipation guidelines include two prune recommendations (PMID **41081513**, *J Hum Nutr Diet* 2025), and an open-label RCT (n = 118 completed; PMID **41382254**, *Ann Coloproctol* 2025) reported lower 3-week LARS (27.3% vs 74.6%) and major LARS (18.2% vs 61.9%, P < 0.001) after 2 weeks of daily prunes post-rectal cancer surgery.

### Safety & Regulatory Watch
No new FDA or EFSA emergency safety alerts, recalls, or clinical toxicity case reports involving dried plums/prunes were identified in 2024–2026. The EU-authorized health claim for normal bowel function (100 g/d) remains intact, and dietary acrylamide in dried fruits remains under routine EFSA contaminant monitoring rather than an acute alert. High-dose GI intolerance/dropout (41% at 100 g/d in PMID 35798020) and whole-food matrix confounding (sorbitol, fiber, vitamin K, potassium vs isolated polyphenols) remain key limitations.

### Verdict Rationale: `CONFIRMED` (Tier 3)
Neither upgrade nor downgrade is warranted. Postmenopausal trial preservation of hip/cortical bone (35798020, 38349471), TRAP-5b reduction (42958323), and attenuated PBMC cytokine secretion (37984741) prevent downgrade, while null pooled BMD in 42958323, borderline high-heterogeneity lumbar spine data in 42123941 (I² = 98%), and null male BMD beyond Ca+D3 in 42356242 firmly preclude upgrading to Tier 2.

```json
{
  "new_pmids": [
    "42958323",
    "42356242",
    "37984741",
    "38706560"
  ]
}
```