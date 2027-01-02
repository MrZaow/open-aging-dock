<!-- task_key=evidence_refresh:otc:resistant_potato_starch_rs2:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed checks (2024–2027) confirm that **Tier 3** remains well-calibrated for **Resistant Potato Starch (RS2)**. All four human records in the pre-fetched 2024–2026 feed (`43030167`, `41149639`, `39605008`, `39452917`) are already indexed in `current_pmids`, alongside foundational trials `37049425` (2023) and `33119948` (2021). The fifth pre-fetched record (`39047153`, *Arch Anim Nutr*, 2024) is a weaned-pig study and is excluded from human clinical evidence.

### Audit of Existing Tracked Evidence (`current_pmids`)
- **Prebiotic replication (`43030167`, *Nutrients*, Oct 2026; NCT06949631):** 4-week RCT of 3.5 g/d Solnul vs placebo (n=35 vs n=35; co-author employed by MSP Starch Products Inc.). Missed its primary endpoint (*Akkermansia* vs placebo, p=0.49; vs run-in p=0.046), while reproducing key secondary outcomes: *Bifidobacterium* increase (p=0.049) and more normal stools (Bristol Types 3–4, p=0.0077). No GSRS worsening or serious adverse events.
- **Earlier baseline (`37049425`, *Nutrients*, Mar 2023):** 4-week RCT (3.5 g and 7 g/d Solnul; MSP-affiliated) showing higher *Bifidobacterium* and *Akkermansia* and fewer abnormal stools.
- **Post hoc secondary analyses of NCT05242913 (`39605008`, `39452917`, `41149639`):** Single underlying 4-week cohort (3.5 g/d) showing microbiota–symptom correlations without mean ABS score change (`39605008`), lower circulating FFAs and conjugated secondary bile acids (`39452917`, q<0.05), and higher serum all-trans retinol and α-tocopherol (`41149639`, n=24 vs 24).
- **Acute metabolic pilot (`33119948`, *J Hum Nutr Diet*, 2021):** 24-h cross-over (~18 g RS from chilled potatoes, n=19); Matsuda insulin sensitivity was null, with modest lowering of postprandial FFAs (p=0.039) and fasting glucose (p=0.043).

### Newly Verified PubMed Additions (`new_pmids`)
1. **`42689141` (*Front Nutr*, 2026; NCT05653648):** Independent 30-day RPS trial in post-bariatric surgery adults (n=30; 24 g/d × 15 d then 48 g/d × 15 d; no commercial COI). Tolerable (77% met intake goal; modest gas p=0.004, rumbling p=0.047). Enriched *Bifidobacterium* (p<0.001) and *B. faecale/adolescentis* (p=0.006), but fecal SCFAs were unchanged and alpha diversity declined.
2. **`41149640` (*Metabolites*, Oct 2025):** Companion exploratory post hoc metabolomics paper (MSP-affiliated) from the 3.5 g/d × 4-wk RPS trial reporting increased serum choline (correlated with *Akkermansia*) and selected sphingomyelins, lower TMA, and unchanged TMAO.
3. **`41080169` (*Front Nutr*, 2025; CRD420251014654):** Systematic review/meta-analysis of 23 RCTs (19 pooled) of general RS (heterogeneous types, not potato-isolated) in adults with MetS-related risks: reduced hip circumference (MD −1.83 cm), total cholesterol (MD −0.20 mmol/L), and LDL-C (MD −0.11 mmol/L), and raised SOD (SMD 0.29), typically favoring ≥30 g/d over >8 weeks. High heterogeneity for insulin, HOMA-IR, waist, and TNF-α.
4. **`39444299` (*Ren Fail*, Dec 2024):** Meta-analysis of 10 RS RCTs in CKD (n=355): lowered indoxyl sulfate (SMD −0.37, p=0.03) and BUN (SMD −0.30, p=0.03); IL-6, p-CS, TNF-α, albumin, and phosphorus were null. Authors note further RS2-specific trials are needed.

### Additional Context & Exclusions
- Verified class/mechanistic context (not added to `new_pmids`): `42496113` (*Microbiol Spectr*, Sep 2026; RS2 enriches *Ruminococcus bromii* and *Blautia glucerasea* reversibly), `42489745` (*Eur J Nutr*, Jul 2026; Hi-maize 260 maize RS2 alters bile acids), `42765172` (*Food Funct*, Oct 2026; mixed/null human obesity findings), and pre-2024 HCT feasibility `37857710` (*Nat Med*, 2023; n=10).
- Excluded non-RS2/animal items: `39389507` (mouse PRS3), `39064763` (potato resistant dextrin), `39047153` (weaned pigs).

### Safety & Tier Rationale
No PubMed-indexed retractions, expressions of concern, hepatotoxicity reports, or serious adverse events were found (note: live web search was quota-limited, so non-PubMed FDA/EFSA bulletins were not separately queried). High-dose tolerability reflects mild GI fermentation (`42689141`). Because low-dose potato RS2 evidence remains short, mostly industry-linked, and reliant on surrogate or null primary endpoints—while independent prebiotic activity and safety remain supportive—**Tier 3** is confirmed without revision.

```json
{
  "new_pmids": [
    "42689141",
    "41149640",
    "41080169",
    "39444299"
  ]
}
```