<!-- task_key=evidence_refresh:otc:ala_enriched_diacylglycerol_oil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — ALA-Enriched Diacylglycerol Oil (OTC, Tier 3)

**Verdict:** `CONFIRMED` at **Tier 3**. The pre-fetched 2024–2026 PubMed bundle returned empty; direct live NCBI PubMed (`esearch`/`esummary`/`efetch`) searches across synonym terms (`ALA-DAG`, `alpha-linolenic acid-enriched diacylglycerol`, `diacylglycerol oil`, `1,3-diacylglycerol`, `3-MCPD`, `glycidyl`) identified adjacent 2024–2026 DAG-oil human and food-safety publications plus older exact-compound studies missing from `current_pmids`, none of which justify changing Tier 3.

#### 1. Comparison Against Current Evidence Base (`current_pmids`)
- **Existing exact-compound RCTs (2016–2026):** `27321122` (2016, n=184 recruited / 177 completed, 2.5 g/d × 12 wk, VFA/body weight/waist reduction), `28851088` (2017, n=114, 2.5 g/d × 12 wk, VFA/BMI/fasting TG reduction), `29246284` (2017, fat oxidation), `28202845` (2016, postprandial TG crossover), `27430386` (2016, postprandial fat oxidation), and `41495414` (Jan 2026, *Sci Rep*, n=60 adults aged 20–59, 2.5 g/d × 8 wk; improved cheek skin hydration, nasal allergic symptoms, and mite-specific IgE).
- **New exact-compound (`ALA-DAG`) RCTs since Jan 2026:** None found on PubMed.
- **Older exact-compound studies missing from `current_pmids`:** `28154349` (Ando et al., 2017, *J Oleo Sci*; double-blind crossover RCT, n=16, 2.5 g/d × 14 d, enhanced dietary fat oxidation vs TAG); plus preclinical safety studies `28959597` (2016, *Toxicol Rep*; negative OECD genotoxicity battery for >80% DAG / >50% ALA oil) and `30009862` (2018, *Regul Toxicol Pharmacol*; rat embryo-fetal toxicity NOAEL 4,715 mg/kg/d).

#### 2. Adjacent 2025–2026 General DAG-Oil Human Evidence
These trials evaluate general DAG oil (not specifically ALA-enriched) and therefore provide supportive context only:
- **PMID 43191293** (Shen et al., Dec 2026, *Food Funct*): Bayesian network meta-analysis of 33 RCTs (n=1,427; search through Nov 29, 2025) comparing fish, olive, linseed, and 1,3-DAG oils vs conventional oils in type 2 diabetes. All pooled 95% credible intervals included zero for FBG, HbA1c, TC, and LDL-C; only fish oil excluded zero for TG and HDL-C. Not prospectively registered; authors frame findings as exploratory/hypothesis-generating.
- **PMID 41328585** (Qin et al., Jan 2026, *Food Funct*; correction published as PMID 41498447): 8-week double-blind RCT (n=95 Chinese adults with overweight/obesity or central obesity) comparing DAG oil vs rapeseed TAG oil. DAG lowered week-8 serum TG (P=0.026), sdLDL-C (P=0.024), and hepatic steatosis attenuation (P=0.035) vs TAG, with VFA reduced vs baseline only in DAG (P<0.001). Reinforces modest cardiometabolic Tier 3 expectations.
- **Lower-tier / pending:** PMID 40196411 (2025, *Diabetes Metab Syndr Obes*, ChiCTR2000028888; single-arm uncontrolled 2-month trial, n=75 diabetes/prediabetes) and PMID 39806511 (Jan 2025, *Trials*, ChiCTR2400085336; RCT protocol only, n=176, metabolic syndrome with asymptomatic hyperuricemia; no results yet).

#### 3. Safety & Regulatory Watch
- No new human adverse-event alerts, recalls, or hepatotoxicity signals specific to ALA-DAG oil were identified. Existing 90-day rat toxicity (`29859764`) and genotoxicity (`22921352`, `28959597`) remain reassuring.
- **Process contaminants:** Because partial glycerides are precursors to 3-MCPD esters (3-MCPDE) and glycidyl esters (GEs) under high heat, **PMID 39232527** (Lv et al., Oct 2024, *Food Res Int*) noted temperature- and NaCl-dependent increases during heating/stir-frying of peanut DAG oil (while remaining within authors' reported safe limits). In the EU, Commission Regulation (EU) 2026/1825 (amending Regulation (EU) 2023/915; applicable 1 Jan 2027) further tightens 3-MCPD/3-MCPDE (750 to 500 µg/kg) and GE (500 to 250 µg/kg) limits in oils used for infant/baby foods and adds composite-food thresholds (>5% added fats/oils). Cold/low-heat culinary use and verified contaminant-controlled sourcing remain appropriate caveats.

#### 4. Tier Rationale
No landmark exact-compound human trial or meta-analysis moves efficacy beyond modest, short-term visceral-fat, postprandial-lipid, and exploratory skin/allergy endpoints, and no new toxicity signal warrants downgrading. Maintaining **Tier 3** (`CONFIRMED`) is warranted; monitor pending RCT ChiCTR2400085336 (PMID 39806511) for future cycles.

```json
{
  "new_pmids": [
    "43191293",
    "41328585",
    "39232527",
    "28154349"
  ]
}
```