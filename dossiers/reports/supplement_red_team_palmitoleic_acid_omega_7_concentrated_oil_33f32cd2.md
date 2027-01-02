<!-- task_key=supplement_red_team:palmitoleic_acid_omega_7_concentrated_oil | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Independent Red-Team Audit — `palmitoleic_acid_omega_7_concentrated_oil` (Proposed Tier 4)

### 1. Verdict: `APPROVE` (Tier 4 Confirmed)
The staged entry is appropriately calibrated at **Tier 4**. It avoids overhyped efficacy claims, foregrounds the null headline RCT (Bridges 2025) and null crossover trial (Sasagawa 2021), explicitly notes that trial doses are not recommendations, and uses valid PubMed citations. No disqualifying factual errors or safety misrepresentations were found. Four targeted editorial updates (detailed below) are recommended before or during the next atlas pass.

### 2. Live NCBI PubMed Verification (`esummary.fcgi` + `efetch.fcgi`)
All 5 staged PMIDs were verified live as valid PubMed records with accurate core summaries:
- **PMID `40456315`** — Bridges MD et al., *Am J Clin Nutr* (2025 Nov), `Randomized Controlled Trial`. 123 adults, hs-CRP ≥ 2 mg/L, 500 or 1000 mg/d marine-source POA vs placebo for 12 wk (`NCT03625427`). No change in hs-CRP, secondary (IL-6, TNF-α, glucose, insulin, HbA1c, LDL-C), or exploratory endpoints (TC, HDL-C, TG, leptin, ghrelin, PYY, adiponectin). **Confirmed.**
- **PMID `34444963`** — Sasagawa M et al., *Nutrients* (2021 Aug 16), `Randomized Controlled Trial`. 56 randomized, 6 dropouts, 50 completers; 688 mg/d palmiteolate vs MCT placebo, 3 wk crossover. Null on hs-CRP, TNF-α, IL-6, and QoL (significant placebo effect in subjective outcomes). Service-contract funded by **Barlean's Organic Oils, LLC**. **Confirmed.**
- **PMID `37292315`** — Koh YG et al., *Heliyon* (2023 Jun), PubMed `pubtype=['Journal Article']` (not indexed as RCT, though abstract describes randomized, double-blind, placebo-controlled design). 90 healthy participants (adult women objective), 500 mg/d POA vs corn oil, 12 wk. Improved hydration and TEWL; null on elasticity, surface roughness, eye wrinkle volume, wrinkle severity, and participant-assessed improvement. **Confirmed.**
- **PMID `32140719`** — Huang NK et al., *J Nutr* (2020 Jun 1), `Randomized Controlled Trial` (`NCT02311790`). 13 metabolically healthy adults, crossover dose-escalation (unmodified sea buckthorn oil 380/760/1520 mg 16:1n-7c/d; 16:1n-7t-augmented 120/240/480 mg/d; 3 wk/dose, 4-wk washout). PLFA 16:1n-7t +26.6% (`P=0.0343`); unmodified oil `P-trend=0.0199`. No lipid/glycemic effects (underpowered); no adverse effects or carryover. **Confirmed.**
- **PMID `28185444`** — Bueno-Hernández N et al., *Minerva Gastroenterol Dietol* (2017 Sep), `Randomized Controlled Trial`. 20 patients with active ulcerative colitis, 720 mg/d *cis*-POA co-adjuvant for 8 wk. Reported lower total protein (`P=0.02`), hs-CRP (`P=0.04`), ESR (`P<0.05`), colonic `IL6` (`P=0.005`), higher `HNF4γ` (`P=0.05`) and borderline/non-significant `HNF4α` (`P=0.07`). **Confirmed.**

### 3. Critical Evidence Challenges & Missing Context
- **Major omission — Retracted Bernstein et al. 2014 hs-CRP trial (`PMID 34144766`)**: Commercial omega-7 claims frequently cite a 2014 *J Clin Lipidol* RCT (Bernstein et al., *J Clin Lipidol* 2014;8(6):612–617; `doi:10.1016/j.jacl.2014.08.001`, linked as `PMID 25499944` in the retraction record) claiming large hs-CRP reductions. That paper was **officially retracted in 2021** (Retraction Notice verified live: **`PMID 34144766`**, *J Clin Lipidol* 2021 May-Jun;15(3):522). Including this strongly reinforces the Tier 4 verdict and inoculates readers against stale marketing claims.
- **Outcome reporting & nuance gaps**:
  - `28185444` states in Methods that the Mayo Clinic clinical score was assessed, yet omits it from the Results abstract.
  - `40456315` reports baseline hs-CRP geometric means of `0.57 (0.17)`, `0.54 (0.20)`, and `0.53 (0.23)` alongside a ≥2 mg/L inclusion threshold (consistent with log10-transformed values, though units are omitted in the abstract).
  - `34444963` explicitly cautions that future trials must verify *cis*- vs *trans*-palmitoleate isomers.
  - Whole sea buckthorn oil/berry matrices contain polyphenols, tocopherols, carotenoids, and other fatty acids and should not be conflated with purified *cis*-palmitoleic acid.

### 4. Safety, EFSA/NIH Limits & LiverTox Audit
- **EFSA / NIH ODS Upper Limits**: Neither EFSA nor NIH ODS establishes a formal Tolerable Upper Intake Level (UL), RDA, or DRI for palmitoleic acid (omega-7). Under EU Novel Food framing, traditional sea buckthorn berries/leaves/flowers (and seed oil in food supplements) differ from novel isolated/high-purity omega-7 concentrates, which may require Novel Food status checks.
- **LiverTox**: No dedicated standalone LiverTox monograph or documented idiosyncratic DILI signal exists for palmitoleic acid or sea buckthorn oil. Long-term hepatic safety (>12 wk) of concentrated oils remains unestablished; endogenous hepatic 16:1n-7 synthesis via SCD-1 also correlates with hepatic lipogenesis/liver fat as a biomarker.
- **Drug Interactions**: Clinical DDI data are absent. Theoretical caution with anticoagulants/antiplatelets (e.g., warfarin) and CYP-cleared drugs is reasonable—particularly for unrefined sea buckthorn preparations (variable vitamin K, preclinical antiplatelet signals).

### 5. Non-Blocking Copy-Edit Recommendations
1. **Add retracted trial note (`PMID 34144766`)** to `human_evidence_fr`/`_en` to address the retracted 2014 positive hs-CRP claim.
2. **Tighten `pk_liver_fr`**: change *"ont augmenté de façon liée à la dose"* to match `40456315`'s abstract (*"Significant changes were measured in select plasma and RBC fatty acids ... related to POA dosage"*, mirroring the more accurate English *"changed"*).
3. **Update `safety_fr`/`_en`**: replace *"not verified in this audit"* with the verified status (no EFSA/NIH UL established; no standalone LiverTox monograph; long-term >12-wk safety unestablished).
4. **Flag `28185444` Mayo score omission** and **`34444963` Barlean's Organic Oils sponsorship / cis-trans caveat** where space permits.