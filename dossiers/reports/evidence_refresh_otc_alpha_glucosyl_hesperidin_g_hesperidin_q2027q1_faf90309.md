<!-- task_key=evidence_refresh:otc:alpha_glucosyl_hesperidin_g_hesperidin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live verification via NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`) and a regulatory web check covering 2024–2026 confirm that **Tier 3 remains accurate** for Alpha-Glucosyl Hesperidin (G-Hesperidin, OTC). No newly published human monotherapy randomized controlled trials (RCTs), meta-analyses, or safety alerts outside the already-indexed literature justify revising the tier or core verdict.

### 1. Verification of Already-Indexed Key Evidence (`current_pmids`)
All 8 PMIDs in `current_pmids` resolved live on PubMed, and the 3 pivotal 2024–2026 records are already captured:
- **PMID 42463117 (2026 Sep, *Clin Transl Gastroenterol*)**: Multicenter, open-label RCT evaluating G-Hes (500 or 1,000 mg/day for 24 weeks) added to maintenance therapy in 71 patients with primary biliary cholangitis (PBC). Primary endpoint GGT decreased 6.2% at week 24 (6.4% in abnormal-baseline subgroup) only at 1,000 mg/day. Secondary endpoints showed decreased bilirubin and increased alkaline phosphatase (only at 500 mg/day), no significant transaminase changes, non-significant +4.8% HO-1 increase, and no G-Hes-related adverse events. Supportive adjunct signal, limited by open-label design and lack of placebo control.
- **PMID 42270667 (2026 Jun, *Sci Rep*)**: Double-blind, placebo-controlled crossover RCT (n = 30 healthy adults, 300 mg/day monoglucosyl hesperidin) measuring thoracic duct diameter via high-frequency ultrasonography. Null in the full cohort; only the subgroup without an exercise habit showed significant/trending increases in thoracic duct diameter variation metrics (max change/rate p < 0.01; min rate p < 0.01, min change p = 0.06).
- **PMID 39119058 (2024 Aug, *EFSA J*)**: EFSA NDA Panel Novel Food safety opinion (Regulation (EU) 2015/2283). Established a 90-day NOAEL of ~1,000 mg/kg bw/day (uncertainty factor 200 -> 5 mg/kg bw/day margin of exposure benchmark), no genotoxicity concerns, and noted human intervention studies up to 3 g/day for 12 weeks showed no clinically relevant hematological or clinical chemistry changes. Supports proposed adult intake up to 364 mg/day.
- Older indexed references (`34606551`, `34561541`, `26786000`, `16521708`, and OATP1B1/1B3/2B1 interaction study `32661908`) also remain live and unchanged.

### 2. Newly Identified 2024–2026 PubMed Records (Not in `current_pmids`)
Four verified records are added to `new_pmids` for bibliographic completeness; none alter the oral longevity/healthspan evidence tier:
- **PMID 41001334 (2025 Aug, *Cureus*)**: Pre-fetched open-label, uncontrolled real-world cosmetic study of a multi-ingredient topical gel (*ThriveCo Scar Fader Gel with Scarcede™*: copper tripeptide-1, L-carnitine L-tartrate, alpha-glucosyl hesperidin, sodium hyaluronate) in females with acne scars. Reported scar-appearance reduction (−7.17% day 21, −26.57% day 45) with no adverse effects, but cannot isolate G-hesperidin or inform oral supplementation.
- **PMID 37531034 (2024 Feb, *Drug Deliv Transl Res*)**: Pre-fetched in vitro and mouse ocular topical evaluation showing high ocular tolerance up to 30 mg/mL and enhanced corneal permeation/healing with bisdemethoxycurcumin. Formulation/preclinical evidence only.
- **PMID 39940240 (2025 Jan, *Nutrients*)**: Preclinical STZ-induced diabetic nephropathy mouse study (4 weeks G-Hes) showing downregulation of 511 injury/fibrosis/immune genes and glomerular complement C3 without changing blood glucose. Exploratory preclinical finding.
- **PMID 41766616 (2026 Mar, *Biosci Biotechnol Biochem*)**: Published erratum (`Correction to: Effects of α-Glucosylhesperidin on the Peripheral Body Temperature and Autonomic Nervous System`, correcting the 2010 article). No abstract is posted on PubMed, and the corrected 2010 paper is not in `current_pmids`; noted strictly as a bibliographic watch item.
- Other 2024–2026 hits were off-scope (e.g., preclinical feline calicivirus study **PMID 41156791**, plant/food chemistry, or broad reviews) and were not added to `new_pmids`.

### 3. Regulatory & Safety Watch
- **EU Authorization**: Following EFSA's 2024 opinion (**PMID 39119058**), the European Commission adopted *Commission Implementing Regulation (EU) 2025/167* (January 30, 2025), formally authorizing glucosyl hesperidin as a novel food.
- **US FDA / Safety Alerts**: No FDA or EFSA safety alerts, bans, or recalls were identified for 2024–2026 (prior US GRAS status referenced under GRN No. 901). Existing pharmacokinetic caution regarding citrus flavanone inhibition of OATP1B1/1B3/2B1 (**PMID 32661908**) remains appropriate.

### 4. Watch Trigger for Future Re-tiering
Upgrading beyond Tier 3 would require adequately powered, double-blind, placebo-controlled monotherapy RCTs demonstrating clinically meaningful cardiometabolic, hepatic, or vascular outcomes (or a compound-specific meta-analysis).

```json
{
  "new_pmids": [
    "41001334",
    "37531034",
    "39940240",
    "41766616"
  ]
}
```