<!-- task_key=evidence_refresh:otc:evening_primrose_oil:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

The 90-day PubMed watch (`2024–2026`) and regulatory safety scan confirm **Tier 3** for **Evening Primrose Oil (GLA)** (`evening_primrose_oil`, OTC). No newly published trial establishes robust, replicated longevity, healthspan, or hard clinical endpoint benefits, and no new FDA, EFSA, or MHRA safety alerts were identified.

### Baseline Evidence Anchor (Current PMIDs)
- **Mixed / modest symptomatic signals:** Painful diabetic neuropathy short-term 3-arm DB-RCT (`40418820`, 2025; n=24/21/21, 4 wk: VAS 5.96 → 4.63 with 1,000 mg q12h; ANCOVA p<0.001 for VAS and NTSS-6; q12h vs q24h VAS MD −0.52, p=0.044; MPQ MD −9.56, p<0.001); menopausal symptoms SR/MA (`41883983`, 2025; 6 RCTs, n=450: hot flash frequency MD −2.13/day NS, intensity −0.19 NS, duration reduced, moderate-to-low GRADE certainty); rheumatoid arthritis Cochrane GLA subset (`21328257`, 2011; 7 studies: pain MD −32.83/100, disability MD −15.75%, non-significant AE excess 20% vs 3%).
- **Null / heterogeneous domains:** Mastalgia SR/MA (`34200727`, 2021; 13 RCTs, n=1,752: no advantage vs placebo or active comparators); inflammatory disease SR (`38360611`, 2024: highly heterogeneous, no strong recommendations); oral eczema Cochrane review (`23633319`, 2013).
- **Known safety profile:** Historical seizure/epilepsy claim re-examined as spurious (`17764919`, 2007); antiretroviral level elevation documented, requiring monitoring (`27655839`, 2017).

### Newly Verified Human Evidence (Added to `new_pmids`)
- **PMID `39829189`** (*J Menopausal Med*, Dec 2024 — Thevi & De): SR/MA on EPO for menopause hot flashes. Severity decreased vs placebo with <6 months of use, but frequency and duration showed no significant difference vs placebo; hot flashes were more severe at 8 weeks vs black cohosh (NS at 4 weeks). Mild nausea and headache occurred. Authors conclude evidence is insufficient for firm conclusions—reinforcing `41883983`.
- **PMID `40255948`** (*Avicenna J Phytomed*, Sep–Oct 2024 — Mohammadlo et al.): DB-PC RCT in adolescent girls with PCOS (n=76 completed; 38 EPO 1,000 mg/day vs 38 placebo, 12 wk). Reported improved menstrual cycle regulation (p=0.04), lower insulin, testosterone, and FAI (p<0.05), and higher SHBG (p=0.01); immature follicle count was unchanged (p=0.8). Single-center, modest size; exploratory only.
- **PMID `42588106`** (*Nutrients*, Aug 2026 — Fronk et al.): Intervention- and outcome-stratified SR (14 reports, 10 prospective trials) covering DHA, EPA+DHA, EPA+DHA+GLA, and EPA+DHA ± vitamin D during breast cancer chemotherapy. No serious supplementation-related AEs reported, with GRADE certainty rated low for safety and very low for efficacy; independent efficacy remains unproven.
- **PMID `43092936`** (*Nutrients*, Nov 2026 — Pokimica et al., `NCT06214598`): 16-week 3-arm RCT (81 postmenopausal breast cancer survivors on aromatase inhibitors randomized, 69 completed) comparing anti-inflammatory diet, fish oil + EPO, and placebo. *FADS* variants (`rs174537`, `rs174576`) modulated plasma n-3 (EPA/DPA) response, while **n-6 PUFAs showed no genotype-dependent response**; EPO was co-administered with fish oil, so no isolated EPO effect can be attributed.

### Additional Screened Items (Not Added to `new_pmids`)
- **Human, outside primary oral aging scope:** `38377980` (2024 DB-PC RCT, n=96, vaginal EPO 1,000 mg/day for term cervical ripening: Bishop score 5.83 vs 5.19, p=0.002; lower oxytocin/amniotomy rates; cesarean NS, p=0.677) and `42205316` (2026 single-blind topical/phonophoresis pilot, n=20/39 feet, 2 wk; no between-group differences except monofilament).
- **Preclinical / non-clinical (excluded from tier weighting):** `42338003` (rat CCl4 liver injury), `40057740` (Kuala Lumpur survey), `39893921` (in vitro avicularin kinetics), `39856999` (in vitro/in ovo preservative assay).

### Regulatory & Safety Check (2024–2026)
No FDA, EFSA, or MHRA safety alerts, bans, or recalls were found for EPO or GLA. Existing cautions remain appropriate: mild GI upset/headache, theoretical bleeding interaction with anticoagulants, and monitoring with antiretrovirals (`27655839`).

```json
{
  "new_pmids": [
    "39829189",
    "40255948",
    "42588106",
    "43092936"
  ]
}
```