<!-- task_key=evidence_refresh:otc:moro_blood_orange_extract_citrus_sinensis:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day Living-Evidence Review — Moro Blood Orange Extract (*Citrus sinensis*)

**Verdict: CONFIRMED (Tier 3 retained)**  
Targeted NCBI PubMed searches (2024–Jan 2027, verified via `esummary.fcgi` and `efetch.fcgi`) identified no new randomized controlled trials (RCTs) of standardized Moro blood orange extract for weight management, body composition, or longevity beyond the existing bibliography. The primary quantitative synthesis remains the already-indexed 2026 meta-analysis (**PMID 40956687**, Campos CM et al., *Nutr Health* 2026 Mar).

### Existing Evidence Anchor (Already Indexed)
- **Weight & Body Composition — PMID 40956687 (2026, Meta-Analysis):** Pooled 3 RCTs (n = 252) showing modest reductions vs placebo in body weight (MD -2.08 kg; 95% CI -3.50 to -0.67; I² = 0%; p < 0.01) and fat mass (MD -1.53 kg; 95% CI -2.92 to -0.15; I² = 0%; p = 0.03), no significant change in lean mass, and heterogeneous waist circumference estimates (I² = 99%; p = 0.05; note unit typo "kg" printed in abstract). Earlier trials in `current_pmids` (**35276783**, **25588369**, **32510144**, **29498348**) show mixed cardiometabolic biomarker outcomes, including null LDL-C/glycaemic effects vs standard orange juice (**29498348**).
- **PK, Safety & DDI Context:** Existing entries cover cyanidin-3-glucoside ¹³C-tracer metabolism (**23604435**), a single anthocyanidin-associated acute liver failure case report (**37183065**), and orange-juice OATP2B1 inhibition reducing aliskiren exposure (**21204914**).

### Newly Verified Human Publications (Added to `new_pmids`)
1. **PMID 40091580 — Giuntini EB et al., *Br J Nutr* (2025 Apr 14; RCT, crossover):** Evaluated 200 mL of 'Moro' and 'Pera' orange juices alone or co-consumed with white bread or a cheese/butter sandwich over 120 min in healthy adults. Neither juice elevated postprandial glucose or insulin responses beyond the meal. Whole-juice neutral glycaemic data; does not alter Tier 3 grading for standardized extracts.
2. **PMID 42706579 — Östman V et al., *J Med Case Rep* (2026 Sep 7; Case Report — Safety/DDI Watchpoint):** A 33-year-old kidney transplant recipient experienced a sixfold rise in tacrolimus trough levels (~4.5 µg/L to 30 µg/L) with biopsy-confirmed eosinophilic infiltration after consuming ~1 L blood orange juice followed the same evening by 250 mL clinically supervised grapefruit juice. Causality is explicitly unconfirmed due to grapefruit juice co-ingestion (known intestinal CYP3A4 inhibitor) and high whole-juice volume rather than a standardized supplement, so this does not warrant a tier downgrade. Still, it reinforces caution for narrow-therapeutic-index drugs metabolized via CYP3A4/CYP3A5 or P-gp (complementing **21204914**).
3. **PMID 37469434 — Corrêa TAF et al., *Front Microbiol* (2023; Human Intervention, n = 12):** Single-group 4-week study of 500 mL/day Moro orange juice in overweight women (BMI 25.0–29.9 kg/m², aged 18–37) reporting increased fecal SCFAs (propionic and isobutyric acids), improved blood pressure and VCAM-1, lower fasting glucose/insulin/HOMA-IR in insulin-resistant participants, and gut microbiota OTU associations (Bacteroidetes / *Prevotella 9*). Small, uncontrolled whole-juice study; supportive mechanistic context only.

### Non-Clinical Context (Excluded from `new_pmids`)
- **PMID 40565191** (Gomes Schmitt E et al., *Int J Mol Sci* 2025 Jun 15): Obese female rat study (7.15 mg/kg extract ± orlistat) reporting improved lipids, cytokines, and antioxidant enzymes.
- **PMID 41353821** (de Marco TF et al., *Food Chem* 2026 Jan 15): In vitro alginate/chitosan microencapsulation increasing simulated-digestion hesperidin bioaccessibility (2.96 to 26.2%; p < 0.001).

### Rationale for Retaining Tier 3
No new large-scale RCT, replicated hard-endpoint longevity trial, or confirmed regulatory hepatotoxicity alert was identified in PubMed for 2024–2026. The 2026 meta-analysis (**40956687**) already anchors Tier 3 modest body-composition efficacy, and the new human safety signal (**42706579**) is heavily confounded and preliminary. Monitoring should continue for larger independent Moro extract RCTs and CYP3A4/P-gp interaction studies.

```json
{
  "new_pmids": [
    "40091580",
    "42706579",
    "37469434"
  ]
}
```