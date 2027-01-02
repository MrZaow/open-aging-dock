<!-- task_key=evidence_refresh:otc:propionic_acid_oral_propionate:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed review (2024–2027) and triage of the pre-fetched 2026–2027 watch list found **no new phase 3 RCT, cardiovascular outcomes trial, longevity/healthspan trial, or regulatory withdrawal** sufficient to move **Propionic Acid (Oral Propionate)** above or below **Tier 3**.

### Baseline Evidence Anchor (Already Indexed)
- **PMID 42402345** (*Brain*, 2026 Jul 6): The MADAI single-centre, double-blind, placebo-controlled phase 2b RCT (`n = 101`, 2:1 randomization, oral PA **500 mg twice daily × 90 days** in clinically stable MS) already anchors Tier 3. Serum NfL fell **-17.9%** in the PA arm (9.77 to 8.02 pg/mL; `P = 0.000025`), with an adjusted between-group difference of **0.91 pg/mL** (95% CI 0.02–1.79; `P = 0.045`), a trend toward improved motor fatigue, and **no study-medication-related serious adverse events**.
- Baseline metabolic/lipid context remains intact: LDL/atherosclerosis RCT (**34597388**), MS Treg immunomodulation (**32160527**), colonic delivery (**25500202**), and the key metabolic caution on glucagon/FABP4-mediated insulin resistance (**31019023**).

### Key Newly Verified Human & Safety Literature (Not in `current_pmids`)
1. **Cardiovascular / Blood Pressure — Exploratory Only (`40838363`, *J Hypertens*, 2025 Nov 1)**
   - Prospective, **uncontrolled**, exploratory observational study (`n = 58` without preexisting ASCVD; 500 mg BID × 3 months).
   - Mild reductions in peripheral SBP (-2.4 mmHg, `P = 0.0181`, d=0.17), peripheral DBP (-2.5 mmHg, `P = 0.0155`, d=0.27), and central DBP (-2.4 mmHg, `P = 0.0198`, d=0.26); Treg frequency rose (`P = 0.0036`). No changes in PWV, FMD, or cytokines. Supportive, non-randomized signal — does not justify upgrading to Tier 2.
2. **Metabolic Safety Signal — Cohort Association (`41501013`, *Nat Commun*, 2026 Jan 7)**
   - French NutriNet-Santé prospective cohort (`n = 108,723`, 2009–2023, 1,131 T2D cases; NCT03335644): **calcium propionate** was among 12 widely used food preservatives (surviving multiple-test correction) associated with higher incident type 2 diabetes.
   - This echoes the existing gluconeogenic/insulin-action caution from **31019023** (and a 2026 mechanistic letter, **43236128**, *Imeta*, describing PCCA K39 lysine propionylation boosting hepatic gluconeogenesis). However, a critical narrative review (**42588144**, *Nutrients*, 2026 Aug 4) notes overlapping NutriNet-Santé participants, residual confounding from ultra-processed food matrices, and lack of causal human trials — so it warrants monitoring rather than a downgrade to Tier 4.
3. **Acute GI Safety Boundary — Food Contamination Outbreak (`41859828`, *Euro Surveill*, 2026 Mar)**
   - Finnish school outbreak (Aug 2023; 721 symptomatic individuals; tortilla aOR = 3.3, 95% CI 1.4–7.4) traced to **calcium propionate (E 282) >24,000 mg/kg** in three tortilla samples — >12× the EU regulatory maximum limit of **2,000 mg/kg**. Confirms dose-dependent acute GI intolerance at gross contamination levels rather than toxicity at 500 mg BID OTC dosing.
4. **Mechanistic / CNS Context (`43249171`, *iScience*, 2027 Jan 18)**
   - Review framing propionate's context-dependent duality in the nervous system (immune regulation/mitochondrial support vs toxicity), aligning with the current Tier 3 balanced verdict. (Also noted: SCFA/TLR p38 MAPK anti-inflammatory mechanism, **42430494**, *Sci Adv*, 2026 Jul 10.)

### Triage of Remaining Pre-Fetched & Non-Core Items
- **43262507** (*PLoS One*, 2026): High-dose *C. elegans* reproductive suppression (0.05–0.1 g/10 mL); NOS3 network docking linked BA/SN rather than PA directly; requires mammalian validation.
- **42578019** (*Inflamm Intest Dis*, 2026): Open-label rectal CBD + sodium propionate enema pilot (different route and combination product).
- **Excluded noise**: **43253760**, **43129512**, **43128386** (indole-3-propionic acid / indole metabolites), **43247187** (TCM liver fibrosis decoction), **43121490** (weaned piglet synbiotic), and **43103688** (PA-induced autism-like rat model).

### Conclusion
Maintain **Tier 3**. Next milestone to watch: larger multicenter phase 3 MS trials extending **42402345**, and randomized metabolic trials clarifying fasting insulin/glucagon/glucose effects vs chronic dietary E282 exposure.

```json
{
  "new_pmids": [
    "41501013",
    "41859828",
    "40838363",
    "43249171"
  ]
}
```