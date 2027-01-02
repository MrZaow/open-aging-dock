<!-- task_key=evidence_refresh:otc:self_emulsifying_omega_3_ethyl_ester_aquacelle:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Self-Emulsifying Omega-3 Ethyl Ester (AquaCelle®)

**Verdict: CONFIRMED (Tier 3 retained)**

A targeted NCBI PubMed watch (2024-01-01 through Jan 2027) covering `AquaCelle`, self-emulsifying/SEDDS/SMEDDS omega-3 formulations, `MND-2119`, omega-3 ethyl ester RCTs, and atrial fibrillation (AF) meta-analyses found **no new adult human RCT specifically evaluating AquaCelle® omega-3 ethyl esters** and **no new safety alert** warranting a tier or core-verdict revision.

#### 1. Comparison Against Current Baseline
- **Pre-fetched evidence already indexed:** `PMID 38752112` (Jun 2024, *Food Sci Biotechnol*; n=65, PhytoMarineCelle SEDDS vs standard EE: 3.1- and 3.2-fold AUC gains at 500 mg and 1,000 mg, p<0.05; 1.6-fold NS at 300 mg) is already in `current_pmids`, complementing the foundational AquaCelle® PK trial (`PMID 31637467`, Sep 2020, *Eur J Nutr*; single 680 mg oil dose under low-fat conditions: 3.7-fold Cmax and 7.1-fold AUC0–24h vs unformulated EE).
- **Clinical/class safety baseline already current:** Self-emulsifying EPA-EE (`MND-2119`: `PMID 35871058`, `36202740`, `36205347`), CVD meta-analysis (`PMID 36103100`), LiverTox (`PMID 31644217`), and the large 2026 AF meta-analysis (`PMID 42517224`, Aug 2026, *Circ Arrhythm Electrophysiol*; 35 RCTs, n=114,592; AF risk OR 1.43 [95% CI 1.14–1.79], absolute risk difference 0.8% only in high-CVD-risk patients on >1,500 mg/d EPA/DHA) already capture the efficacy/risk balance accurately.

#### 2. Newly Screened PubMed Evidence (2024–2026)
**Added to `new_pmids` (verified via NCBI PubMed `esummary`/`efetch`):**
- **PMID 40263835** (May 2025, *Food Res Int*, Abdelhafez et al.) — Review examining oral bioavailability formulation design for omega-3 PUFAs (including self-emulsifying systems, micro-/nano-emulsions, and next-generation lipid carriers); reinforces the formulation rationale without altering clinical tiering.
- **PMID 38184150** (Mar 2024, *Int J Cardiol*) — OMEGA-REMODEL long-term follow-up RCT (n=358 post-AMI, 6 months of 4 g/d omega-3 acid EE vs placebo, median 6.6-year follow-up): intention-to-treat MACE was neutral (36.1% vs 34.8%; HR 1.014, 95% CI 0.716–1.436, p=0.938), though responders achieving a red blood cell omega-3 index increase ≥5% (n=43) showed lower annualized MACE (2.9% vs 7.1%, p=0.001).
- **PMID 43030344** (Nov 2026, *Nutrients*, Kotliar et al.) — Exploratory pilot DB-RCT (n=100, 12 weeks, 2 g/d omega-3 EE vs placebo in treated hypertension/dyslipidemia) reporting nominal reductions in NLR (-0.43, p=0.005), ferritin (-47.32 ng/mL, p=0.003), daytime SBP (-6.52 mmHg, p=0.002), nighttime DBP (-5.55 mmHg, p=0.013), central SBP (-6.71 mmHg, p=0.019), and ePWV (-0.77 m/s, p<0.001). Authors note multiplicity, limited sample size, and incomplete outcome availability preclude confirmatory interpretation.

**Screened but excluded from `new_pmids` (for registry signal hygiene):**
- **PMID 39770120** (Dec 2024, *Molecules*, Pardo de Donlebún et al.) — Only new PubMed hit explicitly citing AquaCelle®; an *in vitro* digestion comparison for preterm infant DHA/ARA delivery (enzymatic glycerolysis product outperformed the AquaCelle®/human milk emulsion in micellar phase >80%). Non-adult, *in vitro* only.
- **PMID 42144851** (Jun 2026, *Pharmacol Res Perspect*, Shayan et al.) — Meta-analysis of 25 RCTs (n=25,578) showing neutral MACE and AF/POAF outcomes with moderate-dose EPA+DHA; search window ended Dec 2021 and is superseded for AF risk by `PMID 42517224`.
- **PMID 38830807** (Sep 2024, *Lipids*) — 12-week multicenter RCT (n=239) confirming TG, TC, non-HDL-C, VLDL-C, and Apo C-III lowering with omega-3 PUFA ethyl ester capsules in severe hypertriglyceridemia (class-consistent with `MND-2119` data).

#### 3. Safety & Regulatory Check
No new FDA or EFSA class-wide alert reversing OTC omega-3 ethyl ester status was identified. Regulatory alignment remains unchanged: EMA/PRAC and UK MHRA highlight dose-dependent AF risk (highest at 4 g/d) on **prescription** omega-3-acid ethyl ester drugs in patients with CVD or risk factors, while EFSA's standing scientific opinion considers supplemental EPA+DHA intakes up to 5 g/d without safety concerns for adults.

#### 4. Conclusion
Tier 3 remains appropriate: human PK superiority of AquaCelle® and related SEDDS omega-3 EE formulations is reproducible, but no dedicated hard-endpoint aging or CVD RCT on AquaCelle® has emerged, and high-dose (>1,500 mg/d) AF risk in high-CVD-risk adults remains properly represented.

```json
{
  "new_pmids": [
    "40263835",
    "38184150",
    "43030344"
  ]
}
```