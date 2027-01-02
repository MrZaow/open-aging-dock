<!-- task_key=evidence_refresh:otc:jaboticaba_peel_extract_plinia_jaboticaba:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 — CONFIRMED

No newly published randomized controlled trial of standardized jaboticaba **peel extract**, human meta-analysis, or safety alert indexed in NCBI PubMed through December 2026 warrants changing the current **Tier 3** classification.

### Pre-Fetched Watch Item Check
- **PMID 42290511** (*Br J Nutr*, 2026 May 26 — already in `current_pmids`): **Study protocol only**, no clinical outcome data published. Planned randomized crossover trial (n=30 CKD patients on hemodialysis; 3.3 g/d jaboticaba peel extract delivering 650 mg/d phenolics as 4 capsules/day vs corn starch placebo, 2 months per arm, 2-month washout).

### Newly Verified PubMed Records Added (`new_pmids`)
Four relevant jaboticaba studies outside `current_pmids` were verified live via NCBI PubMed `esummary.fcgi` / `efetch.fcgi`:

1. **PMID 40770134** (*Eur J Nutr*, 2025 Aug 6) — Randomized placebo-controlled parallel trial (n=24 trained adults; ReBEC RBR-9fjqvng). Consumption of 250 mL/day **jaboticaba berry juice** (~1,300 mg total polyphenols) for 7 days attenuated eccentric exercise-induced muscle damage: increased plasma GSH (p=0.001), reduced DOMS (p<0.041), and accelerated recovery of MVCisok (p=0.004), functional muscle quality (p=0.002), and morphological muscle quality (p=0.006).
2. **PMID 38888158** (*Food Funct*, 2024 Jul 1) — Randomized, double-blind, placebo-controlled parallel trial (n=24 healthy adults). Six days of 250 mL/day **jaboticaba berry juice** (~1,300 mg total polyphenols) preserved blood GSH (p<0.001, ES=0.76), brachial FMD (p=0.005, ES=0.48), StO2 reperfusion slope (p=0.018, ES=0.42) at 24 h, and blood flow (p=0.012, ES=0.42) at 48 h after eccentric exercise. *(Same research group and identical juice dose/matrix as 40770134; whole-berry juice, not isolated peel extract, so supportive/indirect for this entry.)*
3. **PMID 41553359** (*Food Funct*, 2026 Feb 9) — PRISMA systematic review (PROSPERO CRD42024599910) of 21 *in vivo* high-fat-diet animal studies using whole-fruit or peel powder/extracts. Reports reduced inflammation/oxidative stress and improved glycemia, lipids, adiposity, hepatic steatosis, and gut barrier markers in rodents, but explicitly concludes further research is needed to confirm safety, efficacy, and bioavailability in humans.
4. **PMID 42961368** (*Food Funct*, 2026 Nov 30) — *Ex vivo* human fecal fermentation study (recent 90-day watch window) of anthocyanin-rich jabuticaba peel extract across BMI categories. After 48 h, 48.39–52.77% of cyanidin-3-glucoside was metabolized with no clear PCA separation by BMI and higher early-phase SCFAs versus controls; exploratory mechanistic data only.

*(Additional non-added context: PMID 40742030, Crit Rev Food Sci Nutr 2026, is a multi-berry in vivo animal gut-health systematic review; PMID 43137576, Chem Biodivers Dec 2026, evaluates agricultural phytotoxicity of pruning leaves/branches in tomato seeds and is unrelated to oral human safety.)*

### Alignment with Existing Evidence & Safety
- Existing human peel-extract trials remain small and biomarker-focused: **38493538** (n=49 MetS, 15 g/d × 5 wk; lower glucose AUC p=0.025 and IL-6 p=0.045, null on BP/lipids/CRP/TNF-α/insulin sensitivity), **41215004** (n=19 healthy crossover, 7 g/d × 4 wk; 30–40% lower IL-6, −9% postprandial oxidative species, ~10% appetite improvement, null on glucose/insulin), **41375968** (n=27 HD pilot, 3.3 g/d × 3 wk; attenuated IL-1β/IL-17E rise), plus bioavailability/urolithin kinetics trials **41794475** (n=59) and **42023516** (n=23).
- No human meta-analyses exist in PubMed.
- No human hepatotoxicity, nephrotoxicity, adverse-event case reports, or regulatory safety actions were found in PubMed (existing preclinical safety citations **32360045** and **34875975** remain unchanged: benign 28-day oral peel extract toxicology, vs isolated seed pedunculagin cytotoxicity/genotoxicity *in vitro* in human lymphocytes). *Note: external web search was unavailable due to a tool HTTP 429 quota error, so EFSA/FDA screening relied on PubMed indexing.*

### Conclusion
Evidence remains promising but preliminary and heterogenous across small trials and food matrices (peel powder vs whole-berry juice vs peel/seed powder). **Tier 3 is confirmed.**

```json
{
  "new_pmids": [
    "40770134",
    "38888158",
    "41553359",
    "42961368"
  ]
}
```