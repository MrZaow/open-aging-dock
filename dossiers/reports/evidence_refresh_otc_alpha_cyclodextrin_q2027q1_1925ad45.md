<!-- task_key=evidence_refresh:otc:alpha_cyclodextrin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Review — Alpha-Cyclodextrin (`alpha_cyclodextrin`, OTC, Tier 3)

**Verdict: `CONFIRMED` (Tier 3 retained)**

#### 1. Assessment of Current Evidence Base
- **Cardiometabolic / cholesterol & fat-binding claims remain weak or null.** The largest RCT (`33201232`, *JAMA Netw Open* 2020; n=401 adults with prediabetes and overweight/obesity, 6 months, ACTRN12614001302640) showed no total cholesterol difference vs placebo (−1.5 mg/dL; 95% CI, −6.6 to 3.5; P=.51), with mild adverse events including constipation (16 vs 4; P=.006) and cough (8 vs 1; P=.02). A Mayo Clinic crossover tracer trial (`30107536`, *J Nutr* 2018; n=8, 2 g/meal, NCT03002168) found no increase in fecal dietary lipid or total fecal fat losses.
- **Postprandial glycemia shows regulatory divergence.** Alongside earlier meal-tolerance trials (`16373993`, `31936085`), a 2022 meta-analysis (`36349072`, *Cureus*) reported reduced postprandial glycemic excursions without increased insulin, while noting both the EU authorized postprandial glycemic claim and the April 25, 2022 FDA decision declining dietary-fiber listing due to insufficient evidence strength.
- **Endurance performance is promising but preliminary.** The 2025 parallel-group RCT already in the tracker (`39764495`, *Biosci Microbiota Food Health*; n=81 healthy non-athlete men aged 20–49, 1 g/day × 9 weeks) improved 10 km cycling time trial (1,073.2 ± 116.7 s vs 1,126.4 ± 133.6 s; p=0.016), post-exercise fatigue VAS (p=0.043), and exercise heart-rate rise (p=0.016). However, it lacks independent multi-center replication, female participants, and aging endpoints.

#### 2. Review of Pre-Fetched 2026 PubMed Batch
- Seven of eight pre-fetched 2026 articles (`43049412`, `42962841`, `42739397`, `42677156`, `42511193`, `42502902`, `41967445`) are food-technology, enzyme-engineering, polymer, or drug-delivery studies irrelevant to oral OTC supplementation.
- **`42887153`** (*Biomed Pharmacother*, Nov 2026) examined native and modified cyclodextrins *in vitro* in human renal proximal tubule cells, showing rapid membrane disruption by α-CD at elevated direct concentrations (whereas Meβ-CD perturbed endosomal phosphoinositide lipid trafficking). Because oral α-CD shows only ~1% intact intestinal absorption in rats with rapid renal clearance and colonic fermentation to SCFAs (`15265616`, *Regul Toxicol Pharmacol* 2004), this mechanistic finding does not trigger a clinical safety alert for oral dietary-fiber doses, though it reinforces caution regarding systemic/non-oral excipient exposure.

#### 3. Targeted PubMed (2024–2027) & Regulatory Checks
- **No new 2024–2027 standalone human RCTs or meta-analyses** were identified beyond `39764495` (excluded `39520658`, *Adv Ther* 2025, which evaluated stabilized sulforaphane SFX-01 where α-CD serves as an excipient).
- **No new FDA or EFSA safety alerts or bans** were identified; GRAS/food-additive status and EFSA safety conclusions remain unchanged.
- **Four verified PMIDs added to `new_pmids`:**
  - `36696509` (*Sci Adv* 2023, Morita et al., UMIN000033748): foundational human+mouse endurance study linking *Bacteroides uniformis* and α-CD supplementation (direct precursor to `39764495`, previously missing from `current_pmids`).
  - `39142205` (*Food Chem* Dec 2024): preclinical GLP-1 study (GLUTag cells +170%, rat colon perfusion +20%, lower OGTT glucose peak in lean mice; reduced food intake vs cellulose in obese mice without OGTT differences). Hypothesis-generating only.
  - `39332775` (*J Nutr* Dec 2024): Letter by Jen & Artiss commenting on the fecal-fat crossover trial (`30107536`); no abstract indexed, no new trial data.
  - `42887153` (*Biomed Pharmacother* Nov 2026): *in vitro* renal tubular cytotoxicity mechanism at elevated direct concentrations.

#### 4. Conclusion
Current clinical evidence still supports **Tier 3** (emerging/mixed human signals: modest postprandial glycemic and single-group male endurance data, null long-term lipid and fecal-fat RCTs, favorable oral GI-limited safety profile). Re-evaluate only if an independent, mixed-sex RCT replicates the endurance/microbiome benefit or tests human GLP-1/cardiometabolic endpoints.

```json
{
  "new_pmids": [
    "36696509",
    "39142205",
    "39332775",
    "42887153"
  ]
}
```