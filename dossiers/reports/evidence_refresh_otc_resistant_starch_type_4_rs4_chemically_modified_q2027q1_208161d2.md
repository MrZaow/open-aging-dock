<!-- task_key=evidence_refresh:otc:resistant_starch_type_4_rs4_chemically_modified:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (`q2027q1`) — Resistant Starch Type 4 (RS4)

**Verdict: `CONFIRMED` at Tier 3** (no tier or core-claim revision warranted; 3 newly verified peer-reviewed human PMIDs added to watchlist, excluding duplicate preprint `41332831`).

#### 1. Deduplication of Pre-Fetched Evidence
- **`41332831`** (*medRxiv*, 2025 Nov 21, `10.1101/2025.11.20.25340625`, NCT02322112): This pre-fetched record is the **preprint** of **`43112835`** (*Cell Host Microbe*, 2026 Dec 9, `10.1016/j.chom.2026.11.007`, NCT02322112), which is **already in `current_pmids`**. Both report the same 6-week parallel-arm RCT (Armet et al., n = 195 adults with excess body weight) comparing acacia gum, RS4, and microcrystalline cellulose (MCC). `41332831` is therefore **not** added to `new_pmids`. Notably, the peer-reviewed version confirmed that RS4-induced microbiota/SCFA shifts did not associate with physiological outcomes and **no fiber improved cardiometabolic markers**; gut inflammation, barrier function, and satiety improved across all arms (fermentation-independent), with baseline microbial pathways/fecal bile acids predicting individualized CRP responses to RS4.

#### 2. Newly Verified Peer-Reviewed Human RS4 Studies (`new_pmids`)
- **`42496113`** (*Microbiol Spectr*, 2026 Sep, `10.1128/spectrum.00763-26`, NCT05743790): Shotgun metagenomics secondary analysis of a randomized crossover clinical trial (RS2, RS4, digestible starch). RS4 induced distinct yet **reversible** microbiome shifts—enriching *Parabacteroides distasonis* and an uncharacterized Lachnospiraceae bacterium—alongside strain-level *Bifidobacterium adolescentis* differences and higher complex-carbohydrate utilization gene abundance (vs. *Ruminococcus bromii* and *Blautia glucerasea* with RS2). Reinforces ecological specificity without establishing clinical cardiometabolic or aging endpoints.
- **`38913541`** (*Gut Microbes*, 2024, `10.1080/19490976.2024.2367301`): 7-week human crossover study (76 healthy adults enrolled; 59 completers; 10 d each of RS2, RS4, and digestible starch with 5-d washouts). Habitual dietary fiber intake, treatment order, alpha diversity, and baseline ASVs—not *AMY1* copy number or salivary amylase activity—predicted microbiota and SCFA responses. Notably, fecal SCFAs increased most during digestible starch, highlighting high interindividual variability and limited predictability of RS4 effects.
- **`37475127`** (*Int J Food Sci Nutr*, 2023 Sep, `10.1080/09637486.2023.2236809`): Double-blind randomized crossover trial (n = 15 healthy adults; 3-day pre-feeding of cross-linked phosphorylated RS4 wheat starch, Fibersym®). **Primary endpoint null**: 0–2 h glucose iAUC was not significantly reduced (106 ± 16 vs. 124 ± 16 mmol×min/L, p = 0.087). Secondary endpoints improved: 0–90 min glucose iAUC (72 ± 9 vs. 87 ± 9, p = 0.022), peak glucose (6.05 ± 0.36 vs. 6.57 ± 0.31 mmol/L, p = 0.017), and 0–2 h insulin iAUC (189 ± 21 vs. 246 ± 24 nmol×h/L, p = 0.020).

*(Excluded from `new_pmids`: `39410179`, Foods 2024 Oct, a formulation/sensory panel of RS4 orange cookies evaluated by IBS patients [GI 63 vs. 95] without clinical efficacy endpoints.)*

#### 3. Safety & Regulatory Check (2024–2026)
- **No new human oral safety alerts** were identified on PubMed for food-grade RS4 / modified starches (E 1412, E 1413, E 1442). The 2017 EFSA re-evaluation (**`32625282`**, *EFSA J*, `10.2903/j.efsa.2017.4911`) remains the controlling European assessment (no safety concern; no numerical ADI required).
- **`41761848`** (*Int J Toxicol*, 2026 Feb, `10.1177/10915818261425590`) covers **cosmetic** (non-oral) starch phosphates and concluded safe as used.
- *Preclinical watch item (rodent only, non-clinical)*: **`40207550`** (*Food Funct*, 2025 May, `10.1039/d4fo04697h`) reported higher *Citrobacter rodentium* fecal excretion (at 10%) and increased colonic hyperplasia/damage (at 5–10%) in mice fed a Total Western Diet with phosphorylated cross-linked potato RS4 (Versafibe 1490™) prior to bacterial colitis challenge. This does not alter human safety grading but merits tracking in GI-infection/IBD contexts.

#### 4. Tier Rationale
Relative to the baseline meta-analysis (**`37051127`**, 2023; 36 RCTs, n = 982, concluding further RS4 research is needed), no new human meta-analysis or Phase 3 cardiometabolic/healthy-aging trial alters RS4's standing. With null cardiometabolic deltas in the largest recent RCT (`43112835`), reversible/individualized microbiome effects (`42496113`, `38913541`), mixed acute glycemic data (`37475127`), and unchanged human safety status, **Tier 3 remains accurate (`CONFIRMED`)**.

```json
{
  "new_pmids": [
    "42496113",
    "38913541",
    "37475127"
  ]
}
```