<!-- task_key=evidence_refresh:otc:serrapeptase_serratiopeptidase:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 4)

A live PubMed search (`2024/01/01–2027/12/31`, 46 total hits), all-years aging/CVD/meta-analysis queries, and a ClinicalTrials.gov v2 check identified no new systematic reviews or meta-analyses since the 2020 Cochrane breast engorgement update (PMID `32944940`) and the 2018 dental extraction meta-analysis (PMID `29618875`), and **zero human trials assessing longevity, healthspan, mortality, atherosclerosis, cardiovascular events, or neurodegeneration**. Existing amyloid-related PubMed literature from 2024–2026 remains strictly preclinical/review-level (e.g., in vitro/in silico Aβ1-42 degradation, PMID `35694981`).

### Key 2024–2026 Human Studies (Not in `current_pmids`)

- **Orthopedic trauma — observational, positive (PMID `42751310`, Hanif MM et al., Jul 2026, *J Med Life* 19(7):531-537):** Prospective multicenter real-world study (850 enrolled; 408 adjunctive oral serrapeptase `DANZ-N 30 mg` vs 405 conventional care completed, 15 days). Faster VAS pain decline (mean difference 1.4 points at day 15, *P* < 0.001) and faster resolution of inflammatory signs (*P* < 0.001); adverse events were mild and comparable with no serious events. Non-randomized, unblinded, physician-discretion allocation carries high confounding bias.
- **Grade II ankle sprain — non-randomized comparative, mixed (PMID `39324023`, Stamati A et al., Sep 2024, *J Clin Orthop Trauma* 56:102523):** Single-center prospective comparative study (n=76, ages 18–53; serrapeptase 5 mg, two tablets three times daily [30 mg/day], n=38 vs paracetamol 500 mg three times daily, n=38, for 10 days). Greater ankle edema reduction at days 3 and 10, but no significant difference in pain control.
- **Post-liposuction fibrosis in lipedema — cohort, null (PMID `41642311`, Bruno A et al., May 2026, *Aesthetic Plast Surg* 50(9):3275-3286):** Retrospective observational cohort (n=50 women; serrapeptase 60,000 IU/day × 4 weeks, n=25 vs standard care, n=25). No difference in quantitative ultrasound elastography tissue stiffness at 4 weeks (14.8±3.1 vs 15.2±3.0 kPa; *p* = 0.62) or 3 months (13.7±2.9 vs 14.0±3.2 kPa; *p* = 0.78), nor in ultrasound fibrosis, VAS pain, or induration (all *p* > 0.05). No adverse events reported.
- **Third molar surgery — double-blind RCT, active comparator superior (PMID `43143719`, Jadwani S et al., Dec 2026, *J Maxillofac Oral Surg* 25(6):1959-1965):** Three-arm RCT (n=60, n=20/arm). Trypsin/bromelain/rutoside + diclofenac 50 mg outperformed both serratiopeptidase 15 mg + diclofenac 50 mg and diclofenac 50 mg alone for pain (*p* < 0.01) and day 5/7 swelling, with no day-7 trismus difference.
- **Additional 2026 RCTs (not added to `new_pmids` due to 4-PMID cap):** Babu N et al. (Dec 31, 2026, *J Korean Assoc Oral Maxillofac Surg* 52(6):324-331; PMID `43255096`, n=92, double-blind RCT) found flavonoids + diclofenac superior to serratiopeptidase + diclofenac for third-molar swelling (no pain/trismus difference). Yaliwal RG et al. (Aug 2026, *Cureus* 18(8):e114503; PMID `42733390`, n=400, assessor-blinded RCT post-cesarean) favored on-demand acetaminophen over scheduled diclofenac + serratiopeptidase for 48 h pain (2.1±0.9 vs 3.0±1.2; *p* < 0.001), oral doses (4.2±1.5 vs 5.8±2.0; *p* < 0.001), and gastric irritation (3% vs 10%; *p* = 0.007, confounded by diclofenac).

### Safety, Bioavailability & Trial Pipeline

- **Regulatory safety (already cited):** EFSA NDA Novel Food opinion (Nov 2026, *EFSA J* 24(11):e10425; PMID `43116263`) concluded non-enteric-coated serratiopeptidase (*S. marcescens* NPSC) up to 30 mg/day (69,000–90,000 U/day) is safe for ages >10 (excluding pregnant/lactating women; 90-day rat NOAEL 1,000 mg/kg bw/day, adult MOE 2,375), while confirming rapid acid degradation and complete simulated GI breakdown into peptides and amino acids—reinforcing oral bioavailability skepticism for non-enteric products.
- **Safety alerts / pipeline:** PubMed safety queries (`2022–2026`) yielded no new eosinophilic pneumonia, coagulopathy, or major bleeding alerts. ClinicalTrials.gov v2 lists 8 studies total; all 2025–2026 completions are dental/oral-surgery trials (e.g., NCT07785596, NCT07543146, NCT07269171, NCT07304882, NCT07146997). Note: web search was unavailable (HTTP 429) during this run, so non-PubMed agency bulletins were not separately checked.

### Conclusion

New acute-care evidence is mixed and methodologically weak (positive non-randomized/observational edema data offset by null antifibrotic cohort results and weaker 2026 active-comparator RCTs), with no systemic geroprotection data. Tier 4 remains accurate; append `42751310`, `39324023`, `41642311`, and `43143719`.

```json
{
  "new_pmids": [
    "42751310",
    "39324023",
    "41642311",
    "43143719"
  ]
}
```