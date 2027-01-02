<!-- task_key=supplement_red_team:n_n_dimethylglycine_oral_dmg | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (Rewrite Required — Retain Tier 4)

The **Tier 4** rating itself is justified (and arguably *better* supported than the staged entry realizes). However, the staged entry **cannot be published as written** because its pre-fetch hit PubMed HTTP 429 (`pubmed_rcts_error`), causing false literature-absence statements, omitted human trials and large cardiovascular cohorts, and draft placeholder wording (`"mémoire, non vérifié"`).

---

### 1. Verification of All 5 Staged PMIDs (NCBI `esummary` + `efetch`)
All 5 staged PMIDs resolve and are valid:
- **PMID 11305684** (Kern et al., *J Child Neurol*, 2001): Valid. Double-blind RCT, 37 autistic/PDD children, 4 weeks. Behavioral scores improved in both arms with no significant DMG vs placebo difference; neurologic exams (n=33) unchanged. Dose not reported in abstract.
- **PMID 10425581** (Bolman & Richmond, *J Autism Dev Disord*, 1999): Valid. Crossover pilot, 8 autistic males, two 1-month periods (3.5 mo total), low-dose DMG. No significant differences on 3 scales; abstract cites low dose and small sample as major weaknesses.
- **PMID 34823458** (Dhanjal et al., *Curr Med Chem*, 2022): Valid, but an uncritical narrative review ("Millennium Nutrient", "perceived as relatively safe"). Appropriately not relied upon for efficacy; flag its promotional framing.
- **PMID 42361720** (Zhang et al., *Pathol Res Pract*, Oct 2026): Valid. CHD case-control, prospective STEMI cohort (high serum DMG associated with higher MACE), ApoEKO mice on HFD given DMG via gavage (exacerbated atherosclerosis, lipid peroxidation, macrophage ferroptosis via NRF2 I559 binding and GPX4/xCT suppression), and THP-1 cells. Staged entry rightly notes association + animal model ≠ proven human causality.
- **PMID 40992652** (Ergin et al., *Vet J*, Dec 2025): Valid. 30 Turkish Arab horses (IV or oral 1,500 mg BID × 3 d vs saline). Lactate stabilized and TOS/TAS declined, **but OSI did not differ significantly**. Correctly marked non-transferable to humans.

*(Staged pre-fetch `pubmed_pk_safety` items `41915416`, `41734847`, `35566078`, `33622389`, `32012733`, and `31100288` are off-topic formulations/biomarkers/rodents and were rightly excluded.)*

---

### 2. Major Factual Errors & Omissions Identified
1. **False "only 2 RCTs" / "no endurance trial" claims**: The staged entry claims Kern 2001 and Bolman 1999 are the only two placebo-controlled RCTs found and that no human endurance trial exists. Live PubMed searches found **5 omitted human studies**:
   - **PMID 2463912** (*Epilepsia*, 1989): Randomized, placebo-controlled trial, 19 institutionalized epilepsy patients (300 mg/d × 14 d, then 600 mg/d × 14 d). No seizure reduction vs placebo or baseline; no toxicity noted.
   - **PMID 7162387** (*Med Sci Sports Exerc*, 1982): Double-blind controlled trial, 16 male track athletes, 300 mg/d pangamic acid (calcium gluconate + N,N-DMG) vs placebo × 3 wk. No significant differences in Bruce treadmill time, max/recovery HR, glucose, or post-test lactate (P > 0.05). *(Note: combined formulation, not pure DMG.)*
   - **PMID 2439775** (Bishop et al., *J Sports Med Phys Fitness*, 1987): Runners study indexed on PubMed (abstract unavailable via API; note existence without inventing outcomes).
   - **PMID 12520257** (Liet et al., *J Pediatr*, 2003): Double-blind randomized crossover RCT, 5 children with SLSJ cytochrome-c oxidase deficiency (3 d DMG vs placebo). No significant effect on VO2, lactate, pyruvate, bicarbonate, or pH. *(Abstract prints blood DMG `617 + 203 mmol/L` vs `0–2 mmol/L`—likely a unit typo for µmol/L.)*
   - **PMID 6163829** (Graber et al., *J Infect Dis*, 1981): Double-blind trial, n=20 volunteers. Oral DMG yielded a 4-fold higher pneumococcal vaccine antibody response (P < 0.01) and higher LIF to streptokinase-streptodornase (P < 0.001). Old, tiny, unreplicated surrogate outcome—does **not** warrant upgrading above Tier 4, yet must be disclosed for balance.
   *(Exclude **PMID 40820949**, 2025 topical DMG-Na + caffeine hair-loss RCT, from oral claims.)*

2. **Omitted Large Human CV/Mortality Cohorts**: Safety relies solely on 2026 data (`42361720`), omitting two landmark prospective cohorts (likely overlapping SAP populations):
   - **PMID 23723367** (Svingen et al., *ATVB*, 2013): n=4,150 SAP, median 4.6 y, 343 AMI; Q4 vs Q1 plasma DMG HR **1.95** (95% CI 1.42–2.68, P < 0.001) for AMI.
   - **PMID 24671904** (Svingen et al., *Eur J Prev Cardiol*, 2015): SAP (n=4,156, 4.7 y) and AMI (n=3,733, 7.0 y). Linearly elevated all-cause mortality (Q4 vs Q1 HR **1.72** [1.21–2.46] SAP; **1.76** [1.42–2.18] AMI) and CV mortality (HR **1.94** [1.21–3.11] SAP; **1.97** [1.50–2.59] AMI).
   *Nuance*: Observational plasma DMG biomarkers do not prove oral supplement causality, but with `42361720` they justify explicit cardiovascular caution.

3. **Draft Placeholders, PK/Liver & Regulatory Limits**:
   - Remove `"(mémoire, non vérifié)"` from `pk_liver_fr`/`en`. Cite **PMID 12534635** (Schwahn et al., *Br J Clin Pharmacol*, 2003; oral betaine forms/accumulates DMG in healthy men) and **PMID 10994627** (*Scand J Gastroenterol*, 2000; serum DMG elevated in Child B/C cirrhosis, correlated with Child-Pugh/creatinine). Note blood DMG rises after oral dosing (`2463912`, `12520257`), though dedicated oral bioavailability/first-pass curves are lacking.
   - **EFSA**: No human UL and no authorized EU human health claims. Standalone synthetic DMG may face Novel Food (Reg. 2015/2283) scrutiny if lacking pre-1997 consumption history. EFSA FEEDAP only authorizes Na-DMG as a zootechnical feed additive for chickens for fattening (not human supplement endorsement; notes DMAE impurity control).
   - **NIH / LiverTox**: No standalone human NIH UL and no dedicated LiverTox monograph (`NBK547852`) located; human hepatotoxicity and drug interactions remain uncharacterized.

### Required Revisions for Resubmission (Keep Tier 4)
Replace false absence claims with the verified human trials above, add Svingen 2013/2015 cohorts, replace the `"mémoire, non vérifié"` and `"non vérifiées"` placeholders with the verified EFSA/LiverTox/PK notes, note `40992652` OSI was null, and explicitly flag `34823458`'s narrative-review bias.