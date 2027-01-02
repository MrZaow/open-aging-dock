<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Scope & Live Verification
Wave 9 expands the `otc` aging backlog under **amino-acid derivatives, bioactive peptides, mitochondrial cofactors, and organic acids** with **12 genuinely novel candidates** excluded from core staples (e.g., creatine, plain CoQ10, L-glutamine, R-ALA) and from the 40-item existing sample (including Glyteine, L-anserine, L-BAIBA, and ETAS).

Every primary and secondary PMID was verified live via NCBI E-utilities (`esummary.fcgi` and `efetch.fcgi` XML). Six erroneous or swapped PMIDs returned by initial web search were caught and discarded before final selection.

### Portfolio Breakdown (12 Candidates)

**1. Bioactive Peptides (6)**
- **Beta-Lactolin (GTWY Tetrapeptide)** — `PMID 35166303` (*J Nutr Health Aging* 2022). Pooled analysis of 3 RCTs in healthy adults found significant cued-recall improvement (`g = 0.33`, 95% CI: 0.10–0.55); total memory score trended higher (`g = 0.17`, non-significant).
- **Casein Tripeptide Met-Lys-Pro (MKP)** — `PMID 39275290` (*Nutrients* 2024). 12-week RCT (n = 121) showed 100 µg/day MKP lowered both SBP and DBP in adults with high-normal/elevated BP. Companion 24-week cognitive RCT (`PMID 32546992`, n = 268, 200 µg/day) missed primary ADAS-cog total score but improved orientation (`P = 0.022`).
- **Alpha-S1-Casein Hydrolysate (Alpha-Casozepine)** — `PMID 17136040` (*Eur J Clin Nutr* 2007). 30-day crossover RCT (n = 63 women, 150 mg/day) lowered stress-related symptom scores across digestive, cardiovascular, intellectual, emotional, and social domains. *Caveat:* partially industry-supported.
- **Sardine Valyl-Tyrosine (Val-Tyr)** — `PMID 10962520` (*J Hum Hypertens* 2000). 4-week RCT (n = 29, 6 mg/day) reduced SBP by 9.3 mmHg and DBP by 5.2 mmHg (`P < 0.001`), lowering plasma Ang II and aldosterone; intact human oral absorption confirmed separately (`PMID 11906484`).
- **Egg-Protein Hydrolysate (NWT-03)** — `PMID 37419971` (*Eur J Clin Nutr* 2023; NCT02561663). 27-day crossover RCT (n = 76, 5 g/day) reduced fasting pulse pressure by 2 mmHg (`P = 0.043`) and acute post-intervention CAIxHR75 (`−1.3%`-pt) and DBP (`−2 mmHg`), though resting PWV was unchanged. Same cohort improved executive impulse control (`PMID 36373820`, `P < 0.001`).
- **Vicia faba Peptide Hydrolysate (PeptiStrong)** — `PMID 36839344` (*Nutrients* 2023; NCT05159375). 14-day RCT (n = 30 men, 2.4 g/day) improved 72 h post-DOMS strength recovery (`p = 0.027`), reduced fatigue (`p = 0.041`), and suppressed plasma myostatin (`p = 0.006`).

**2. Amino-Acid Derivatives (2)**
- **L-Homoarginine** — `PMID 27434056` (*Br J Clin Pharmacol* 2016). 4-week crossover RCT (n = 20, 125 mg/day) safely raised plasma L-homoarginine 4-fold (single dose) and 7-fold (4 weeks). *Caveat:* short-term PWV, AIx, and FMD were unchanged in young volunteers.
- **5-Aminolevulinic Acid Phosphate** — `PMID 32994490` (*Sci Rep* 2020; UMIN000031528). 8-week RCT (n = 70, 20–64 y) reduced overall fatigue VAS (`p = 0.040`), work-related fatigue VAS (`p = 0.020`), and POMS2-A Anger-Hostility (`p = 0.045`).

**3. Mitochondrial Cofactors & Organic Acids (4)**
- **D-Glyceric Acid** — `PMID 35822033` (*Front Aging* 2021). 25-day double-blind placebo-controlled trial in healthy 50–60 y adults (n = 27) lowered plasma lactate and systemic inflammation, modulated Day-4 immune-cell mitochondrial mRNA, and upregulated NADH/NAD+. *Caveat:* small single-center cohort.
- **Propionic Acid** — `PMID 32160527` (*Cell* 2020). Human proof-of-concept oral supplementation in MS increased functional Treg cells, reduced Th1/Th17 cells, and normalized Treg mitochondrial function and morphology. *Caveat:* non-randomized proof-of-concept cohort with post-hoc 3-year clinical outcomes.
- **CoQ10 Phytosome (Ubiqsome)** — `PMID 31475897` (*Curr Drug Deliv* 2019). Single- and 2-week repeated-dose PK studies in healthy adults demonstrated 3-fold higher AUC than standard CoQ10 capsules (+41% and +116% plasma CoQ10 at 1 and 2 capsules/day) without ECG or lab abnormalities.
- **Bis-Hexanoyl-(R)-1,3-Butanediol** — `PMID 34208742` (*Nutrients* 2021; NCT04707989). 28-day RCT (n = 59, 12.5–25 g/day) showed rapid blood ketone elevation with tolerability and safety labs comparable to placebo; acute crossover PK (`PMID 35512774`, n = 8) confirmed 0.8–1.7 mM plasma r-BHB.

### Screened Out
Magnesium acetyl-taurinate (no peer-reviewed human RCT indexed on PubMed), S-allyl-L-cysteine (human trials use aged garlic matrix rather than isolated compound), alpha-HICA (null pragmatic RCT, `PMID 30588860`), and L-alanyl-L-glutamine/homotaurine (deferred to prioritize higher-novelty candidates).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Beta-Lactolin (GTWY Tetrapeptide)",
      "pmid": "35166303",
      "rationale": "Whey-derived Gly-Thr-Trp-Tyr tetrapeptide; an integrated analysis of 3 RCTs in healthy adults showed significantly higher cued-recall scores versus placebo (g = 0.33, 95% CI: 0.10-0.55), while total memory score trended higher without"
    },
    {
      "name": "Casein Tripeptide Met-Lys-Pro (MKP)",
      "pmid": "39275290",
      "rationale": "ACE-inhibitory casein-derived tripeptide; in a 12-week double-blind RCT of 121 adults with high-normal or elevated blood pressure, 100 ug/day MKP significantly reduced both SBP and DBP versus placebo with no adverse events."
    },
    {
      "name": "Alpha-S1-Casein Hydrolysate (Alpha-Casozepine)",
      "pmid": "17136040",
      "rationale": "Bioactive tryptic casein hydrolysate; a 30-day double-blind crossover RCT in 63 women reported significant reductions in digestive, cardiovascular, intellectual, emotional, and social stress-related symptom scores at 150 mg/day versus"
    },
    {
      "name": "Sardine Valyl-Tyrosine (Val-Tyr)",
      "pmid": "10962520",
      "rationale": "Marine ACE-inhibitory dipeptide; in a 4-week double-blind RCT of 29 adults with high-normal or mild hypertension, 6 mg/day lowered SBP by 9.3 mmHg and DBP by 5.2 mmHg (P < 0.001) while reducing plasma angiotensin II and aldosterone without"
    },
    {
      "name": "Egg-Protein Hydrolysate (NWT-03)",
      "pmid": "37419971",
      "rationale": "Bioactive egg-protein hydrolysate; a 27-day crossover RCT in 76 adults with metabolic syndrome (5 g/day) modestly reduced fasting pulse pressure by 2 mmHg (P = 0.043) and improved acute post-intervention CAIxHR75 and DBP, though resting"
    },
    {
      "name": "Vicia faba Peptide Hydrolysate (PeptiStrong)",
      "pmid": "36839344",
      "rationale": "AI-identified fava bean peptide hydrolysate (NPN_1); in a 14-day double-blind RCT of 30 healthy men, 2.4 g/day improved 72 h post-DOMS strength recovery (p = 0.027), lowered muscle fatigue (p = 0.041), and suppressed plasma myostatin (p ="
    },
    {
      "name": "L-Homoarginine",
      "pmid": "27434056",
      "rationale": "Endogenous arginine homolog inversely associated with cardiovascular risk; a 4-week crossover RCT in 20 healthy volunteers showed 125 mg/day safely raised plasma L-homoarginine 4-fold after one dose and 7-fold after 4 weeks, without acute"
    },
    {
      "name": "5-Aminolevulinic Acid Phosphate",
      "pmid": "32994490",
      "rationale": "Non-proteinogenic amino acid and mitochondrial heme precursor; an 8-week double-blind RCT in 70 adults with chronic physical fatigue significantly reduced overall fatigue VAS (p = 0.040), work-related fatigue VAS (p = 0.020), and POMS2-A"
    },
    {
      "name": "D-Glyceric Acid",
      "pmid": "35822033",
      "rationale": "Endogenous organic acid intermediate; a 25-day double-blind placebo-controlled trial in 27 healthy 50-60-year-old adults showed oral D-glyceric acid lowered plasma lactate and systemic inflammation, modulated mitochondrial mRNA expression"
    },
    {
      "name": "Propionic Acid",
      "pmid": "32160527",
      "rationale": "Short-chain organic acid; in a human proof-of-concept supplementation study in multiple sclerosis, oral propionic acid increased functional regulatory T cells, decreased Th1/Th17 cells, and normalized Treg mitochondrial function and"
    },
    {
      "name": "CoQ10 Phytosome (Ubiqsome)",
      "pmid": "31475897",
      "rationale": "Distinct food-grade phospholipid-complexed form of the mitochondrial cofactor CoQ10; single- and 2-week repeated-dose pharmacokinetic studies in healthy volunteers showed 3-fold greater oral AUC than standard CoQ10 capsules (+41% and +116%"
    },
    {
      "name": "Bis-Hexanoyl-(R)-1,3-Butanediol",
      "pmid": "34208742",
      "rationale": "Novel ketogenic C6 organic-acid diester; a 28-day double-blind RCT in 59 healthy adults showed 12.5-25 g/day elevated blood ketones 1 h post-dose with systemic and gastrointestinal tolerability and safety labs comparable to placebo."
    }
  ]
}
```