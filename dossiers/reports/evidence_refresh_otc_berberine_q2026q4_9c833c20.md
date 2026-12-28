<!-- task_key=evidence_refresh:otc:berberine:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 2)

Berberine (OTC) remains appropriately classified at **Tier 2** (moderate human clinical evidence for cardiometabolic surrogate biomarkers, without hard longevity/mortality outcomes, plus clinically meaningful pharmacokinetic interaction liabilities and pending EU regulatory scrutiny).

### 1. Audit of Pre-Fetched PubMed Batch (Late 2026)
None of the 8 pre-fetched records represent human RCTs, meta-analyses, or clinical safety alerts:
- Preclinical/formulation/non-human or herbal-mixture studies: `43239104` (foliar *Botrytis cinerea* control), `43222144` (lamb gut microbiota), `43216696` (SMEDDS soft-capsule optimization), `43204064` (rat arthritis nanoemulgel), `43197146` (herbal prescription breast cancer model), and `43186861` (protopine in experimental pancreatitis).
- Reviews/bibliometrics without new RCT endpoints: `43208209` (*Shigella* bibliometrics) and `43207265` (radiation-induced intestinal injury herbal review).

### 2. Newly Verified Human Evidence (2024–2026, PubMed E-utilities)
Because `current_pmids` was empty, four landmark human records were verified live via NCBI PubMed `esummary.fcgi` / `efetch.fcgi`:

- **PMID `41543854` (BRAVO Trial, *JAMA Netw Open*, Jan 2026; NCT05647915):** Multicenter double-blind RCT (11 hospitals, China; n=337 diabetes-free adults with obesity and MASLD; mean age 41.8 y, 65.6% male; oral berberine 1 g/d vs placebo for 6 months; adherence 90.3% vs 90.7%). **Null primary endpoints:** no significant reduction in VAT area (+1.4%; 97.5% CI, −2.4% to 5.2%) or CT liver fat content (+0.9%; 97.5% CI, −0.4% to 2.1%). **Significant secondary reductions:** LDL-C (−7.72 mg/dL; 95% CI, −13.13 to −1.93), ApoB (−3.42 mg/dL; 95% CI, −6.33 to −0.51), and hs-CRP (−0.072 mg/dL; 95% CI, −0.140 to −0.004). Adverse event incidence was similar between arms.
- **PMID `40740996` (*Front Pharmacol*, 2025; CRD42024588614):** Systematic review and meta-analysis of randomized placebo-controlled trials in metabolic syndrome. Significant reductions in TG (WMD −0.367 mmol/L; p<0.001), FPG (WMD −0.515 mmol/L; p=0.002), waist circumference (WMD −3.270 cm; p<0.001), LDL-C (−0.495 mmol/L), TC (−0.451 mmol/L), BMI (−0.435 kg/m²), and 2hOGTT (−1.606 mmol/L); null on HDL-C, SBP, and DBP. Effects on HDL-C/LDL-C were stronger in trials ≤90 days. Safety did not differ significantly from placebo.
- **PMID `38429794` (*J Transl Med*, Mar 2024; CRD42023462338):** Meta-analysis of 10 RCTs (n=811 NAFLD patients). Significant reductions in ALT (SMD −0.72), AST (SMD −0.79), GGT (SMD −0.62), TG (SMD −0.59), TC (SMD −0.74), LDL-C (SMD −0.53), HOMA-IR (SMD −1.56), and BMI (SMD −0.58); HDL-C non-significant (p=0.11). Favorable safety profile with only mild GI adverse events.
- **PMID `38016844` (*Clin Ther*, Feb 2024):** Umbrella meta-analysis of RCT meta-analyses in metabolic disorders. Confirmed reductions in FBG (ESWMD −0.77; ESSMD −0.65), HbA1c (ESWMD −0.57), HOMA-IR (ESWMD −1.04; ESSMD −0.71), insulin (ESWMD −1.00; ESSMD −0.63), IL-6 (ESSMD −1.23), TNF-α (ESSMD −1.04), and CRP (ESWMD −0.62; ESSMD −1.70).

### 3. Safety & Regulatory Watch (Trigger for 2027 Re-evaluation)
- **EFSA Draft Opinion (`EFSA-Q-2022-00803`, endorsed Jan 29, 2026):** Evaluated plant preparations containing berberine under Article 8(2) of Regulation (EC) No 1925/2006. Public consultation closed July 10, 2026; **final opinion not yet adopted** (expected early 2027). Preliminary draft concluded no safe daily intake level could be established, flagging *in vitro* genotoxicity signals and *in vivo* data gaps. No final EU Annex III ban is enacted yet, so Tier 2 is held pending final adoption.
- **US FDA / Clinical DDI Context:** FDA issued warning letters into 2026 against unlawful disease-treatment claims on OTC berberine supplements (remains legal as a dietary supplement). Clinical trials show good short-to-medium-term tolerability (mild GI effects, no direct hepatotoxicity signal), but potent CYP3A4/CYP2D6/CYP2C9 and P-gp interaction potential requires caution with statins, immunosuppressants, and anticoagulants.

### 4. Recommendation
Retain **Tier 2** and attach `new_pmids` (`41543854`, `40740996`, `38429794`, `38016844`). Queue a targeted reassessment upon publication of EFSA's final `EFSA-Q-2022-00803` opinion in 2027.

```json
{
  "new_pmids": [
    "41543854",
    "40740996",
    "38429794",
    "38016844"
  ]
}
```