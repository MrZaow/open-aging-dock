<!-- task_key=evidence_refresh:otc:fermented_milk_lactotripeptides_ipp_vpp:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Decision: CONFIRMED (Tier 3)

Live NCBI PubMed checks (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` XML) plus targeted web/regulatory searches through January 2027 confirm that **Tier 3 remains accurate** for Fermented-Milk Lactotripeptides (IPP/VPP). No newly published 2024–2026 human RCTs, meta-analyses, or FDA/EFSA safety alerts were identified that would warrant revising the tier or core verdict.

### Existing Anchor Evidence (`current_pmids`, verified via `esummary.fcgi`)
The current reference set already spans the core pre-2016 evidence base supporting a cautious Tier 3 classification:
- **Meta-analyses:** casein-derived lactotripeptides and SBP/DBP (`25608938`, 2015, *Nutrients*), European subgroup RCT meta-analysis (`23382495`, 2013, *Am J Hypertens*), and Japanese subgroup SBP meta-analysis (`26536628`, 2015, *PLoS One*).
- **Clinical heterogeneity & bioavailability:** null double-blind human BP RCT (`18086944`, 2008, *Hypertension*), metabolic-syndrome fermented milk + plant sterol esters RCT (`26168857`, 2015, *Br J Nutr*), long-term hypertensive study (`22617279`, 2012, *Eur J Clin Nutr*), intact absorption (`17374660`, 2007, *J Nutr*), and macronutrient co-ingestion bioavailability (`26098114`, 2015, *PLoS One*).

### 2024–2027 Watch Window Findings (`recent_2024_2027`, n=15 records)
No human RCTs or meta-analyses of IPP/VPP appeared in the 2024–2027 PubMed slice. The most relevant indexed items are review, mechanistic, or preclinical studies:
- **`42872573` (2026 Nov 16, *Food Funct*):** Critical review in the current 90-day watch window framing interindividual variability ("peptide metabotypes" and responder phenotypes) across human digestion, pharmacokinetics, and clinical interventions including antihypertensive lactotripeptides. Directly consistent with heterogeneous human RCT outcomes.
- **`37904282` (2024 Jan, *FEBS Lett*):** X-ray crystallography and kinetic study showing IPP and VPP preferentially inhibit the N-domain (nACE) over the C-domain (cACE) of human sACE via altered polar interactions distal to the catalytic zinc ion. Mechanistic only (not clinical efficacy).
- **`39008241` (2024 Aug, *J Physiol Biochem*):** Preclinical rat renovascular hypertension (2K1C) model testing PVN microinjection and IV IPP on sympathetic activity and BP; non-human.
- **`43134775` (2026 Dec, *Imeta*):** Preclinical mouse DSS-colitis model using VPP (*Dubosiella newyorkensis*/AHR ferroptosis pathway); non-human and outside cardiometabolic/BP scope.

### Notable Post-2015 Human RCTs Outside `current_pmids`
A supplemental 2016–2023 PubMed scan (`n=18` records) identified smaller human trials absent from `current_pmids` that remain directionally consistent with Tier 3:
- **`37735182` (2023 Sep 21, *Sci Rep*):** 8-week 4-arm RCT (`n=78`, age 63 ± 8 y) of LTP tablets ± physical activity on fatigue status; reported no significant interactions or main effects on fatigue/mood scales.
- **`33693081` (2019 Oct 2, *Circ Rep*):** Double-blind, placebo-controlled crossover RCT (`n=26`, Japanese prehypertension, 8 weeks/period); 7-day tele-monitored home SBP and DBP were significantly lower at the end of the LTP period versus placebo (`P < 0.05`).
- **`26683986` (2016 Apr, *Metab Syndr Relat Disord*):** Crossover RCT (`n=40`, metabolic syndrome, 10.2 mg/day casein LTPs, 4 weeks/period, 4-week washout); reported reductions in SBP (`-3.4 ± 4.4 mmHg`, `P = 0.041`), DBP (`-3.1 ± 3.2 mmHg`, `P = 0.049`), and PWV (`-0.7 ± 0.3 m/sec`, `P = 0.001`).
- Smaller cerebrovascular/cognitive trials (`30624594`, 2019, *Am J Clin Nutr*; `29703414`, 2018, *Nutr Res*) also remain preliminary and do not justify tier elevation.

### Safety & Regulatory Watch
Web/regulatory searches found **no FDA or EFSA safety alerts, bans, or product recalls** targeting IPP/VPP lactotripeptides through 2027. Prior negative EFSA opinions addressed insufficient health-claim substantiation for blood-pressure maintenance rather than safety. Note that a secondary broader PubMed query (`2020–2027`, count=8) returned HTTP 429 rate-limiting on E-utilities; core 2016–2027 searches completed cleanly.

### Action
Maintain **Tier 3** and optionally append the 4 flagged verified PMIDs (`42872573`, `37904282`, `37735182`, `33693081`) to keep mechanistic, null-endpoint, home-BP crossover, and responder-variability literature current.

```json
{
  "new_pmids": [
    "42872573",
    "37904282",
    "37735182",
    "33693081"
  ]
}
```