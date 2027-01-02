<!-- task_key=evidence_refresh:otc:spearmint_polyphenol_extract_neumentix:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh — Spearmint Polyphenol Extract (Neumentix)

**Verdict: `CONFIRMED` (Tier 3 retained)**

A targeted search across NCBI PubMed (up to January 2027), ClinicalTrials.gov API v2, and FDA/EFSA safety sources identified **no new standalone 2024–2026 human cognitive RCTs**, **no ingredient-specific meta-analysis**, and **no new regulatory safety or hepatotoxicity alerts** for Neumentix (proprietary aqueous *Mentha spicata* extract standardized to rosmarinic acid and polyphenols).

#### 1. Baseline Evidence (Existing `current_pmids`)
- **Older adults with AAMI (`29314866`, 2018):** 90-day RCT (`N=90`, 900 vs 600 mg/d vs placebo) showed modest improvements at 900 mg/d in working memory quality (+15%, p=0.0469), spatial working memory accuracy (+9%, p=0.0456), and ability to fall asleep (p=0.0046).
- **Healthy active adults (`30541572`, 2018; `30802720`, 2019; `NCT02518165`):** Two reports from the same 90-day RCT (`N=142`, 900 mg/d PSE vs placebo) reported improvements in stationary reactive-agility hits (overall p=0.019; Day 90 p=0.002), reaction time (p=0.036), and sustained attention (Day 30 p=0.001; Day 90 p=0.007), with no significant effects on mood, sleep, or quality of life.
- **Safety & PK (`28286189`, `25527048`, `30466000`):** Preclinical toxicology and human tolerability data at typical doses remain favorable; CYP450/UGT interaction potential of rosmarinic acid warrants standard caution with polypharmacy.

#### 2. Newly Verified Records (`new_pmids`)
- **`40467024` (Hu et al., *Brain Res* 2025;1863:149752 — Preclinical):** Long-term oral Neumentix (2.65 g/kg/d; 0.41 g/kg/d rosmarinic acid, ages 4–18 mo) in APP23 Alzheimer's transgenic mice improved survival and reduced amyloid-β accumulation by promoting microglial phagocytosis. Mechanistically interesting, but high-dose animal data cannot elevate human Tier 3 status.
- **`41519619` (Di Minno et al., *Nutr Metab Cardiovasc Dis* 2026;36:104470 — Multi-ingredient RCT):** 90-day double-blind RCT (`n=114`) of *Mentha spicata* leaf extract combined with *Amaranthus caudatus* seed flour, naringin/hesperidin, and B vitamins in borderline hypercholesterolemia. The higher-dose arm lowered LDL-C (~−31.5 mg/dL, −22%) and total cholesterol (~−19.5 mg/dL, −9%) and raised HDL-C. Non-standalone and cardiometabolic rather than cognitive.
- **`30566730` (Ostfeld et al., *J Spec Oper Med* 2018;18:92–96 — Small human RCT):** 17-day pilot (`n=10` tactical operators, 900 mg/d PSE, 24 h sleep deprivation). Objective performance and target-identification differences vs placebo were inconclusive (p=0.64), though subjective energy/alertness/focus tended higher.
- **`33809544` (Tubbs et al., *Int J Environ Res Public Health* 2021;18(6):3044 — Blend RCT, `NCT03567343`):** 30-day RCT (`n=89` completers) of a water-extracted spearmint + green tea polyphenol blend in subclinical sleep disturbance; improved diary sleep quality (p=0.008) and insomnia severity (p=0.044) with noted gains in vigilant attention and working memory, though confounded by green tea polyphenols.

#### 3. Additional Context & Clinical Registry Watch
- **Class context:** A 96-week RCT of rosmarinic-acid-rich *Melissa officinalis* extract (500 mg/d RA, `n=323` SCD/MCI older adults, `36502333`, 2023) found no significant primary cognitive benefit vs placebo, reinforcing conservative expectations for isolated rosmarinic-acid botanicals.
- **Other verified preclinical/analytical literature:** Mouse stroke/BBB models (`32439352`, `32416676`, 2020), mouse L-theanine + Neumentix sleep study (`33966405`, 2021), and dry spearmint phenolic characterization (`27527127`, 2016).
- **Registry status:** `NCT05548595` (completed 2022, `n=22` teenagers) has no posted results; `NCT07284693` (Mansoura Univ., est. `n=108`, not yet recruiting) plans to test phenolic complex k110-42 / Neumentix in children with Down syndrome.
- **Safety watch:** No FDA/EFSA safety alerts, recalls, or human hepatotoxicity reports linked to Neumentix were identified through 2026.

#### 4. Rationale for Retaining Tier 3
Positive human cognitive findings still rest primarily on two manufacturer-sponsored 90-day trials (`29314866`, `30541572`/`30802720`) without independent large-scale replication or meta-analytic confirmation. Retaining Tier 3 with the four verified PMIDs appended accurately reflects the current state of evidence.

```json
{
  "new_pmids": [
    "40467024",
    "30566730",
    "33809544",
    "41519619"
  ]
}
```