<!-- task_key=supplement_red_team:sodium_pyruvate | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Independent Red-Team Review — `sodium_pyruvate` (Proposed Tier 4)

**Verdict: `APPROVE` (Tier 4 appropriate; apply minor safety & salt-disambiguation patches before publication)**

### 1. Live PMID Verification (NCBI E-utilities `esummary`/`efetch`)
All **5/5 staged PMIDs** exist on PubMed and match the staged claims:
- **PMID 24188231** (Onakpoya et al., 2014, *Crit Rev Food Sci Nutr*) — Verified. 9 RCTs identified, 6 included, all methodologically weak; fixed-effect MD `-0.72 kg` (95% CI `-1.24` to `-0.20`), small magnitude/uncertain clinical relevance. Adverse events: gas, bloating, diarrhea, increased LDL cholesterol. Safety evidence limited.
- **PMID 15797672** (Koh-Banerjee et al., 2005, *Nutrition*) — Verified. Double-blind RCT, 23 untrained females, `5 g` **calcium pyruvate** twice daily for 30 days + supervised exercise. Univariate ANOVA weight/fat differences disappeared under MANOVA (`P = 0.16`); no performance effect; signal that pyruvate may negate exercise benefits on HDL.
- **PMID 25701336** (Olek et al., 2015, *Nutrition*) — Verified. 3 studies (`n = 48` total), single `0.1 g/kg` dose (comparing sodium vs calcium pyruvate) 60 min pre-test. Mild blood alkalization (stronger in males and with sodium salt), lower 3-h post-ingestion plasma glycerol vs placebo (suggests suppressed lipolysis/delayed appearance), no effect on resting energy expenditure, higher carbohydrate oxidation with sodium pyruvate.
- **PMID 10362452** (Stone et al., 1999, *Int J Sport Nutr*) — Verified. 42 American football players, 5-week in-season trial (note: PubMed abstract contains a `"50 week"` typo vs the title's 5 weeks). **Calcium pyruvate** alone (`n = 11`) was ineffective vs placebo.
- **PMID 41461224** (Shukla et al., 2026 May-Jun, *Ophthalmol Glaucoma*) — Verified. Phase III 21-month multicenter trial design/protocol only: `3 g/day` nicotinamide + `1 g/day` **calcium pyruvate** vs placebo in open-angle glaucoma.

### 2. Anti-Hype & Missing Human Evidence Check
- **Aging / longevity endpoints:** None found. Web and PubMed searches confirm no human clinical trials testing sodium pyruvate specifically for aging, longevity, or cellular senescence (mechanistic NAD+/redox discussions remain preclinical/theoretical).
- **Relevant omitted oral RCT (verified live):** **PMID 35249338** (Yang et al., 2022 Feb, *Ann Palliat Med*; ChiCTR2100053936) — double-blind crossover RCT in 14 male college soccer players, 1 week oral **sodium pyruvate** vs maltodextrin placebo. Reported higher repeated-sprint mean PPO (`P = 0.031`) and MPO (`P = 0.033`), higher blood pH/HCO3-/base excess, and higher ATP-PCr resynthesis. Tiny, acute sports-performance trial; does not elevate aging evidence above Tier 4.
- **Related glaucoma Phase 2 RCT (verified live):** **PMID 34792559** (De Moraes et al., 2022, *JAMA Ophthalmol*; NCT03797469) — `n = 42` randomized / `32` analyzed, median `2.2` months, ascending nicotinamide (`1,000–3,000 mg/day`) + pyruvate (`1,500–3,000 mg/day`; salt form unspecified in abstract), short-term localized visual field improvement, no SAEs. Cannot isolate pyruvate's effect from nicotinamide.
- **Properly excluded non-oral/preclinical records:** **PMID 35960504** (2022, 20 mM sodium pyruvate nasal spray N115 for allergic rhinitis) and in vitro ferroptosis work (**PMID 37605161**) are non-oral/preclinical and rightly omitted from oral aging claims.

### 3. Safety, EFSA/NIH Limits & LiverTox Verification
The staged entry honestly marked EFSA/NIH limits and LiverTox as `"not verified here"` (no fabricated thresholds). Red-team verification finds:
- **Pyruvate UL:** Neither **EFSA** nor **NIH ODS** has established a formal Tolerable Upper Intake Level (UL) for pyruvate.
- **EFSA 2009 scope mismatch:** EFSA ANS Panel (*EFSA Journal* 2009; 7(6):1088) concluded up to `3.4 g/day` pyruvate from **calcium pyruvate and magnesium pyruvate** (not sodium pyruvate) is not of safety concern.
- **Sodium load warning (important gap to add):** Sodium pyruvate (C3H3NaO3, MW `110.04 g/mol`) is **~20.9% elemental sodium** (`~209 mg Na` per gram). A `7 g` dose (`0.1 g/kg` for a 70 kg adult, per PMID 25701336) delivers **`~1,462 mg Na`** — **73%** of EFSA's `2,000 mg/day` safe and adequate adult sodium intake and **64%** of the 2019 NASEM `2,300 mg/day` sodium CDRR. A `10 g` dose delivers **`~2,089 mg Na`** (104% of EFSA / 91% of CDRR), a material cardiovascular/renal/hypertension risk when stacked with dietary salt.
- **LiverTox:** No standalone *LiverTox* DILI monograph exists for pyruvate, sodium pyruvate, or calcium pyruvate.
- **Quality/impurities:** Poorly synthesized pyruvate can contain *parapyruvate* (potential mitochondrial alpha-ketoglutarate dehydrogenase inhibitor); food-/supplement-grade purity matters.

### 4. Recommended Copy Patches (Non-blocking for Tier 4)
1. Replace `"EFSA/NIH limits and LiverTox entry: not verified"` in `safety_*` with the verified status above and add the `~209 mg Na/g` stoichiometry warning.
2. Specify **calcium pyruvate** in `human_evidence_*` for PMID 10362452 and PMID 41461224; refine PMID 25701336 glycerol wording (`lower 3-h glycerol`).
3. Optionally add PMID 35249338 (only oral sodium pyruvate athletic RCT) and PMID 34792559 (completed Phase 2 glaucoma combination RCT) for completeness; keep Tier 4 unchanged.